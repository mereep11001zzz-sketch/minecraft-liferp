import java.util.Arrays;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.startup.Entrypoint;

/** Run FML's client-side transformations headlessly, without initializing Minecraft. */
public class VerifyReviewMixins extends Entrypoint {
    public static void main(String[] args) throws Exception {
        boolean diagnose = Boolean.getBoolean("liferp.diagnose");
        try (var fml = startup(args, true, Dist.CLIENT, true)) {
            var loader = fml.loader().getCurrentClassLoader();
            check(loader, "net.minecraft.world.entity.Entity", true, "completeStep");
            check(loader, "net.minecraft.client.Minecraft", diagnose, "frame", "beforePick", "afterPick", "swap");
            check(loader, "net.minecraft.client.player.LocalPlayer", diagnose, "groundRay");
            check(loader, "net.minecraft.client.renderer.LevelRenderer", diagnose,
                    "startPrep", "shape", "endPrep", "startDraw", "endDraw", "lines");
        }
    }

    private static void check(ClassLoader loader, String name, boolean expected, String... hooks) throws Exception {
        var cls = Class.forName(name, false, loader);
        if (cls.getClassLoader() != loader) throw new AssertionError("Unexpected loader for " + name);
        var methods = Arrays.stream(cls.getDeclaredMethods()).map(m -> m.getName()).toList();
        for (var hook : hooks) {
            boolean present = methods.stream().anyMatch(m -> m.endsWith("liferp$" + hook));
            if (present != expected) throw new AssertionError("Unexpected handler state: " + name + "/" + hook + " " + methods.stream().filter(m -> m.contains("liferp")).toList());
        }
        System.out.printf("%s: %d handlers %s%n", name, hooks.length, expected ? "present" : "absent");
    }
}
