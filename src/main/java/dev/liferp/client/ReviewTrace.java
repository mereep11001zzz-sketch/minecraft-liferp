package dev.liferp.client;

import dev.liferp.Futaiwa;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.Map;
import jdk.jfr.*;
import jdk.jfr.consumer.RecordingFile;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.HitResult;
import net.minecraft.world.phys.Vec3;

/** Opt-in CPU events. Presentation times are collected independently on the test machine. */
public final class ReviewTrace {
    public static final boolean ENABLED = Boolean.getBoolean("liferp.diagnose");
    public static final boolean NO_PREP = Boolean.getBoolean("liferp.noOutline");
    public static final boolean NO_LINES = Boolean.getBoolean("liferp.noLines");
    private static final String INPUT = System.getProperty("liferp.rayReplay");
    private static long frame;
    public static boolean renderPick;
    private record Ray(Vec3 from, Vec3 to, boolean fluids) {}
    private static Map<Ray, BlockHitResult> replay;

    public static boolean active() {
        if (!ENABLED) return false;
        var mc = Minecraft.getInstance();
        return mc.hasSingleplayerServer() && mc.player != null && mc.player.isCreative()
                && mc.level != null && mc.level.dimension().identifier().equals(Futaiwa.ID);
    }

    @Name("liferp.Stage") @StackTrace(false)
    public static final class Stage extends Event {
        public long frameId;
        public long nanoTime;
        public String operation;
        public int vertices, drawCalls;
    }

    public static Stage begin(String name) {
        var event = new Stage();
        event.frameId = frame;
        event.nanoTime = System.nanoTime();
        event.operation = name;
        event.begin();
        return event;
    }

    public static void startFrame() {
        frame++;
        renderPick = false;
    }

    public static void recordPose() {
        renderPick = false;
        if (active()) {
            var event = new Frame();
            var mc = Minecraft.getInstance();
            var camera = mc.gameRenderer.getMainCamera();
            var eye = camera.position();
            event.frameId = frame;
            event.nanoTime = System.nanoTime();
            event.worldTick = mc.level.getGameTime();
            event.x = eye.x; event.eyeY = eye.y; event.z = eye.z;
            event.yaw = camera.yRot(); event.pitch = camera.xRot();
            event.hit = mc.hitResult == null ? "none" : mc.hitResult.getType().name();
            event.commit();
        }
    }

    @Name("liferp.Frame") @StackTrace(false)
    public static final class Frame extends Event {
        public long frameId, nanoTime, worldTick;
        public double x, eyeY, z;
        public float yaw, pitch;
        public String hit;
    }

    @Name("liferp.GroundRay") @StackTrace(false)
    public static final class GroundRay extends Event {
        public long frameId;
        public double x,y,z,tx,ty,tz,hx,hy,hz;
        public long block;
        public int direction;
        public boolean miss,inside,border,fluids,replayed,renderPick;
    }

    private static Map<Ray, BlockHitResult> readRays(Path path) {
        var rays = new HashMap<Ray,BlockHitResult>();
        try (var recording = new RecordingFile(path)) {
            while (recording.hasMoreEvents()) {
                var e = recording.readEvent();
                if (!e.getEventType().getName().equals("liferp.GroundRay")) continue;
                var from = new Vec3(e.getDouble("x"), e.getDouble("y"), e.getDouble("z"));
                var to = new Vec3(e.getDouble("tx"), e.getDouble("ty"), e.getDouble("tz"));
                var hit = new Vec3(e.getDouble("hx"), e.getDouble("hy"), e.getDouble("hz"));
                var pos = BlockPos.of(e.getLong("block"));
                var dir = Direction.values()[e.getInt("direction")];
                var result = e.getBoolean("miss") ? BlockHitResult.miss(hit, dir, pos)
                        : new BlockHitResult(hit, dir, pos, e.getBoolean("inside"), e.getBoolean("border"));
                var prev = rays.put(new Ray(from, to, e.getBoolean("fluids")), result);
                if (prev != null && (!prev.getLocation().equals(hit) || !prev.getBlockPos().equals(pos)
                        || prev.getType() != result.getType() || prev.getDirection() != dir
                        || prev.isInside() != result.isInside() || prev.isWorldBorderHit() != result.isWorldBorderHit()))
                    throw new IllegalArgumentException("ambiguous ray in diagnostic recording");
            }
        } catch (IOException ex) { throw new UncheckedIOException(ex); }
        if (rays.isEmpty()) throw new IllegalArgumentException("no ground rays in diagnostic recording");
        return rays;
    }

    public static HitResult pick(Entity entity, double range, float partial, boolean fluids) {
        if (!active()) return entity.pick(range, partial, fluids);
        Vec3 from = entity.getEyePosition(partial);
        Vec3 to = from.add(entity.getViewVector(partial).scale(range));
        if (INPUT != null && replay == null) replay = readRays(Path.of(INPUT));
        var result = replay == null ? null : replay.get(new Ray(from,to,fluids));
        var event = new GroundRay();
        event.frameId = frame;
        event.renderPick = renderPick;
        event.replayed = result != null;
        event.begin();
        if (result == null) {
            var actual = entity.pick(range, partial, fluids);
            if (!(actual instanceof BlockHitResult block)) return actual;
            result = block;
        }
        event.end();
        event.x=from.x; event.y=from.y; event.z=from.z;
        event.tx=to.x; event.ty=to.y; event.tz=to.z;
        var hit=result.getLocation();
        event.hx=hit.x; event.hy=hit.y; event.hz=hit.z;
        event.block=result.getBlockPos().asLong();
        event.direction=result.getDirection().ordinal();
        event.inside=result.isInside(); event.border=result.isWorldBorderHit();
        event.miss=result.getType()==HitResult.Type.MISS; event.fluids=fluids;
        event.commit();
        return result;
    }
}
