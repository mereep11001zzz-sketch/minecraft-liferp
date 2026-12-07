package dev.liferp;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.ClientTickEvent;

@EventBusSubscriber(modid="liferp", value=Dist.CLIENT)
public final class WalkTrace {
    private static BufferedWriter writer;
    private static final boolean EXPORT_FRAME = Boolean.getBoolean("liferp.traceFrames");

    @SubscribeEvent
    public static void tick(ClientTickEvent.Post event) throws IOException {
        if (!Boolean.getBoolean("liferp.trace")) return;
        var mc = Minecraft.getInstance();
        var p = mc.player;
        if (p == null || mc.level == null || !mc.level.dimension().identifier().equals(Futaiwa.ID)) {
            if (writer != null) { writer.close(); writer = null; }
            return;
        }
        if (writer == null) {
            Path folder = mc.gameDirectory.toPath().resolve("futaiwa-traces");
            Files.createDirectories(folder);
            writer = Files.newBufferedWriter(folder.resolve("walk-" + System.currentTimeMillis() + ".csv"));
            writer.write("utc_ms,tick,x,feet_y,z,eye_y,camera_y,yaw,pitch,on_ground,forward,back,left,right,jump,sneak,sprint,auto_jump,water_y,screen\n");
        }
        var key = p.input.keyPresses;
        var cam = mc.gameRenderer.getMainCamera();
        writer.write(String.format(Locale.ROOT,
                "%d,%d,%.6f,%.6f,%.6f,%.6f,%.6f,%.4f,%.4f,%b,%b,%b,%b,%b,%b,%b,%b,%b,%.5f,%s%n",
                System.currentTimeMillis(), mc.level.getGameTime(), p.getX(), p.getY(), p.getZ(),
                p.getEyeY(), cam.position().y, p.getYRot(), p.getXRot(), p.onGround(),
                key.forward(), key.backward(), key.left(), key.right(), key.jump(), key.shift(),
                p.isSprinting(), mc.options.autoJump().get(), Basin.water(p.getX(),p.getZ()),
                mc.screen == null ? "world" : mc.screen.getClass().getSimpleName()));
        writer.flush();
        // Test-only GPU readback. A request consumes one rendered frame, without taking input
        // or changing the camera, player, world, or desktop. The tick names its trace sample.
        if (EXPORT_FRAME && p.tickCount % 10 == 0) {
            Path folder = mc.gameDirectory.toPath().resolve("futaiwa-traces");
            if (Files.deleteIfExists(folder.resolve("frame.request"))) {
                Path output = folder.resolve("frame-" + mc.level.getGameTime() + ".png");
                Screenshot.takeScreenshot(mc.getMainRenderTarget(), image -> {
                    try (image) {
                        image.writeToFile(output);
                    } catch (IOException ex) {
                        com.mojang.logging.LogUtils.getLogger().error("Could not save trial frame", ex);
                    }
                });
            }
        }
    }
}
