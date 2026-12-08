package dev.liferp.client;

import com.mojang.blaze3d.buffers.GpuBuffer;
import com.mojang.blaze3d.buffers.GpuBufferSlice;
import com.mojang.blaze3d.pipeline.*;
import com.mojang.blaze3d.platform.CompareOp;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.textures.FilterMode;
import com.mojang.blaze3d.vertex.VertexFormat;
import com.mojang.blaze3d.vertex.VertexFormatElement;
import dev.liferp.Futaiwa;
import java.io.*;
import java.util.Objects;
import java.util.ArrayList;
import java.util.List;
import java.util.IdentityHashMap;
import java.nio.ByteOrder;
import java.nio.FloatBuffer;
import net.minecraft.client.renderer.culling.Frustum;
import net.minecraft.world.phys.AABB;
import java.util.OptionalInt;
import java.util.OptionalDouble;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.RenderPipelines;
import net.minecraft.resources.Identifier;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.RenderLevelStageEvent;
import org.joml.*;
import org.lwjgl.system.MemoryUtil;

@EventBusSubscriber(modid="liferp", value=Dist.CLIENT)
public final class BasinRenderer {
    private static VertexFormat format() {
        var layout = VertexFormat.builder();
        String[] names = {"P", "N", "U", "M", "T", "E", "oldNormal", "oldUV"};
        int[] widths = {3, 3, 2, 1, 3, 3, 3, 2};
        for (int i = 0; i < names.length; i++) {
            var field = VertexFormatElement.register(VertexFormatElement.findNextId(), 0,
                    VertexFormatElement.Type.FLOAT, false, widths[i]);
            layout.add(names[i], field);
        }
        return layout.build();
    }

    private static final VertexFormat FORMAT = format();
    private static final Identifier SHEET = Identifier.fromNamespaceAndPath("liferp", "textures/basin.png");
    private static final Identifier FINISH = Identifier.fromNamespaceAndPath("liferp", "textures/finish.png");
    private static final boolean USE_FINISH = !Boolean.getBoolean("liferp.originalSurface");
    private enum Probe { normal, cull, ground, foliage, shadow }
    private static final Probe PROBE = ReviewTrace.ENABLED
            ? Probe.valueOf(System.getProperty("liferp.visualProbe", "normal")) : Probe.normal;
    private static final int BATCH = 3 * 512;
    private static final IdentityHashMap<GpuBuffer, AABB[]> BOUNDS = new IdentityHashMap<>();
    private static final RenderPipeline LAND = pipeline("land"), WATER = pipeline("water"), SHADOW = pipeline("shadow");
    private static List<String> landParts() {
        var parts = new ArrayList<>(List.of("land", "wood"));
        String wood = System.getProperty("liferp.wood", "joined");
        if (!List.of("original", "joined", "widths").contains(wood))
            throw new IllegalArgumentException("liferp.wood requires original, joined or widths");
        parts.add("wood-" + wood);
        parts.addAll(List.of("herbs", "shrubs", "leaves"));
        String leaves = System.getProperty("liferp.leaves", "M");
        if (!List.of("A", "M", "H").contains(leaves))
            throw new IllegalArgumentException("liferp.leaves requires A, M or H");
        if (!leaves.equals("A")) parts.add("leaves-M");
        if (leaves.equals("H")) parts.add("leaves-H");
        parts.addAll(List.of("floor", "grass", "flowers"));
        return parts;
    }
    private static GpuBuffer[] land;
    private static GpuBuffer river;
    private static TextureTarget shadow;
    private static final Vector3f SUN = new Vector3f(-.63f, 1f, -.48f).normalize();
    private static final Vector3f CENTER = new Vector3f(56, 72, 64);
    private static final Matrix4f LIGHT = new Matrix4f().ortho(-96, 96, -91.5f, 91.5f, .1f, 300)
            .lookAt(new Vector3f(SUN).mul(128).add(CENTER), CENTER, new Vector3f(0,1,0));

    private static RenderPipeline pipeline(String name) {
        var builder = RenderPipeline.builder(RenderPipelines.MATRICES_PROJECTION_SNIPPET)
                .withLocation(Identifier.fromNamespaceAndPath("liferp", "pipeline/" + name)).withVertexShader(Identifier.fromNamespaceAndPath("liferp", "core/basin"))
                .withFragmentShader(Identifier.fromNamespaceAndPath("liferp", "core/" + name)).withVertexFormat(FORMAT, VertexFormat.Mode.TRIANGLES)
                .withDepthStencilState(DepthStencilState.DEFAULT).withCull(false);
        if (!name.equals("water")) builder.withSampler("Sheet");
        if (name.equals("land") && USE_FINISH) builder.withSampler("Finish").withShaderDefine("SITE_FINISH");
        if (name.equals("land") && PROBE != Probe.normal)
            builder.withShaderDefine("PROBE_" + PROBE.name().toUpperCase(java.util.Locale.ROOT));
        if (name.equals("shadow")) builder.withShaderDefine("SHADOW_PASS");
        else builder.withSampler("shadows");
        if (name.equals("water")) builder.withColorTargetState(new ColorTargetState(BlendFunction.TRANSLUCENT))
                .withDepthStencilState(new DepthStencilState(CompareOp.LESS_THAN_OR_EQUAL, false));
        return builder.build();
    }

    private static GpuBuffer upload(String name) {
        try (var input = Objects.requireNonNull(BasinRenderer.class.getResourceAsStream("/assets/liferp/basin/" + name))) {
            byte[] bytes = input.readAllBytes();
            var buffer = MemoryUtil.memAlloc(bytes.length);
            try {
                buffer.put(bytes).flip();
                var boxes = PROBE == Probe.cull ? bounds(buffer.order(ByteOrder.LITTLE_ENDIAN).asFloatBuffer()) : null;
                var gpu = RenderSystem.getDevice().createBuffer(() -> name, GpuBuffer.USAGE_VERTEX, buffer);
                if (boxes != null) BOUNDS.put(gpu, boxes);
                return gpu;
            } finally { MemoryUtil.memFree(buffer); }
        } catch (IOException e) { throw new UncheckedIOException(e); }
    }

    private static AABB[] bounds(FloatBuffer data) {
        int stride = FORMAT.getVertexSize() / Float.BYTES;
        int count = data.remaining() / stride;
        var boxes = new AABB[(count+BATCH-1)/BATCH];
        for (int start=0; start<count; start+=BATCH) {
            double x=Double.POSITIVE_INFINITY, y=x, z=x, a=-x, b=-x, c=-x;
            for (int i=start; i<java.lang.Math.min(count,start+BATCH); i++) {
                float px=data.get(i*stride), py=data.get(i*stride+1), pz=data.get(i*stride+2);
                x=java.lang.Math.min(x,px); a=java.lang.Math.max(a,px);
                y=java.lang.Math.min(y,py); b=java.lang.Math.max(b,py);
                z=java.lang.Math.min(z,pz); c=java.lang.Math.max(c,pz);
            }
            boxes[start/BATCH] = new AABB(x,y,z,a,b,c).inflate(.01);
        }
        return boxes;
    }

    @SubscribeEvent
    public static void draw(RenderLevelStageEvent.AfterOpaqueBlocks event) {
        var mc = Minecraft.getInstance();
        if (mc.level == null || !mc.level.dimension().identifier().equals(Futaiwa.ID)) return;
        var camera = event.getLevelRenderState().cameraRenderState;
        var transforms = RenderSystem.getDynamicUniforms().writeTransform(event.getModelViewMatrix(),
                new Vector4f(1f), camera.pos.toVector3f(), LIGHT);
        if (land == null) {
            var parts = landParts();
            land = new GpuBuffer[parts.size()];
            for (int i = 0; i < land.length; i++) land[i] = upload(parts.get(i) + ".mesh");
            river = upload("water.mesh");
            shadow = new TextureTarget("Futaiwa shadows", 2304, 2304, true);
            render(mc, shadow, SHADOW, transforms, null, land);
        }
        var frustum = PROBE == Probe.cull ? camera.cullFrustum : null;
        render(mc, mc.getMainRenderTarget(), LAND, transforms, frustum, land);
        render(mc, mc.getMainRenderTarget(), WATER, transforms, frustum, river);
    }

    private static void render(Minecraft mc, RenderTarget target, RenderPipeline pipeline, GpuBufferSlice transforms,
                               Frustum frustum, GpuBuffer... meshes) {
        // TextureManager may upload on first access or after a resource reload.
        var textures = mc.getTextureManager();
        var sheet = pipeline != WATER ? textures.getTexture(SHEET).getTextureView() : null;
        var finish = pipeline == LAND && USE_FINISH ? textures.getTexture(FINISH).getTextureView() : null;
        var shadowDepth = pipeline != SHADOW ? shadow.getDepthTextureView() : null;
        var nearest = RenderSystem.getSamplerCache().getClampToEdge(FilterMode.NEAREST);
        var trace = ReviewTrace.active() ? ReviewTrace.begin(pipeline == LAND ? "land" :
                (pipeline == WATER ? "water" : "buildShadow")) : null;
        var encoder = RenderSystem.getDevice().createCommandEncoder();
        try (var pass = encoder.createRenderPass(() -> "Futaiwa", target.getColorTextureView(), OptionalInt.empty(),
                target.getDepthTextureView(), pipeline == SHADOW ? OptionalDouble.of(1) : OptionalDouble.empty())) {
            pass.setPipeline(pipeline);
            RenderSystem.bindDefaultUniforms(pass);
            pass.setUniform("DynamicTransforms", transforms);
            if (pipeline != WATER) {
                pass.bindTexture("Sheet", sheet, nearest);
            }
            if (pipeline == LAND && USE_FINISH)
                pass.bindTexture("Finish", finish, nearest);
            if (pipeline != SHADOW) pass.bindTexture("shadows", shadowDepth, nearest);
            for (var mesh : meshes) {
                pass.setVertexBuffer(0, mesh);
                int count = java.lang.Math.toIntExact(mesh.size() / FORMAT.getVertexSize());
                if (frustum == null) {
                    pass.draw(0, count);
                    if (trace != null) { trace.vertices += count; trace.drawCalls++; }
                }
                else {
                    // Preserve triangle order and coalesce contiguous visible ranges.
                    int first = -1;
                    var boxes = BOUNDS.get(mesh);
                    for (int i=0; i<=boxes.length; i++) {
                        if (i<boxes.length && frustum.isVisible(boxes[i])) {
                            if (first<0) first=i*BATCH;
                        } else if (first>=0) {
                            int length = java.lang.Math.min(i*BATCH,count)-first;
                            pass.draw(first, length);
                            if (trace != null) { trace.vertices += length; trace.drawCalls++; }
                            first=-1;
                        }
                    }
                }
            }
        }
        if (trace != null) trace.commit();
    }
}
