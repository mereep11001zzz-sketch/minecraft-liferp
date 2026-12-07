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
    private static final Identifier OAK = Identifier.withDefaultNamespace("textures/block/oak_log.png");
    private static final Identifier SHEET = Identifier.fromNamespaceAndPath("liferp", "textures/basin.png");
    private static final RenderPipeline LAND = pipeline("land"), WATER = pipeline("water"), SHADOW = pipeline("shadow");
    private static GpuBuffer land, river;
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
        if (!name.equals("water")) builder.withSampler("Sheet").withSampler("Oak");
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
                return RenderSystem.getDevice().createBuffer(() -> name, GpuBuffer.USAGE_VERTEX, buffer);
            } finally { MemoryUtil.memFree(buffer); }
        } catch (IOException e) { throw new UncheckedIOException(e); }
    }

    @SubscribeEvent
    public static void draw(RenderLevelStageEvent.AfterOpaqueBlocks event) {
        var mc = Minecraft.getInstance();
        if (mc.level == null || !mc.level.dimension().identifier().equals(Futaiwa.ID)) return;
        var camera = event.getLevelRenderState().cameraRenderState;
        var transforms = RenderSystem.getDynamicUniforms().writeTransform(event.getModelViewMatrix(),
                new Vector4f(1f), camera.pos.toVector3f(), LIGHT);
        if (land == null) {
            land = upload("land.mesh");
            river = upload("water.mesh");
            shadow = new TextureTarget("Futaiwa shadows", 2304, 2304, true);
            render(mc, shadow, SHADOW, land, transforms);
        }
        render(mc, mc.getMainRenderTarget(), LAND, land, transforms);
        render(mc, mc.getMainRenderTarget(), WATER, river, transforms);
    }

    private static void render(Minecraft mc, RenderTarget target, RenderPipeline pipeline, GpuBuffer mesh, GpuBufferSlice transforms) {
        var sheet = mc.getTextureManager().getTexture(SHEET).getTextureView();
        var oak = mc.getTextureManager().getTexture(OAK).getTextureView();
        var encoder = RenderSystem.getDevice().createCommandEncoder();
        try (var pass = encoder.createRenderPass(() -> "Futaiwa", target.getColorTextureView(), OptionalInt.empty(),
                target.getDepthTextureView(), pipeline == SHADOW ? OptionalDouble.of(1) : OptionalDouble.empty())) {
            pass.setPipeline(pipeline);
            RenderSystem.bindDefaultUniforms(pass);
            pass.setUniform("DynamicTransforms", transforms);
            var sampler = RenderSystem.getSamplerCache();
            if (pipeline != WATER) {
                pass.bindTexture("Sheet", sheet, sampler.getClampToEdge(FilterMode.NEAREST));
                pass.bindTexture("Oak", oak, sampler.getRepeat(FilterMode.NEAREST));
            }
            if (pipeline != SHADOW) pass.bindTexture("shadows", shadow.getDepthTextureView(), sampler.getClampToEdge(FilterMode.NEAREST));
            pass.setVertexBuffer(0, mesh);
            pass.draw(0, java.lang.Math.toIntExact(mesh.size() / FORMAT.getVertexSize()));
        }
    }
}
