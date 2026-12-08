package dev.liferp.diagnostics;

import java.util.HashSet;
import java.util.List;
import java.util.Set;
import org.objectweb.asm.tree.ClassNode;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.spongepowered.asm.mixin.MixinEnvironment;
import org.spongepowered.asm.mixin.extensibility.IMixinConfigPlugin;
import org.spongepowered.asm.mixin.extensibility.IMixinInfo;

/** The movement mixin belongs to its own required configuration. */
public final class ReviewMixinPlugin implements IMixinConfigPlugin {
    private static final Logger LOG = LoggerFactory.getLogger("liferp.diagnostics");
    private final boolean enabled = Boolean.getBoolean("liferp.diagnose");
    private static final List<String> CLIENT_HOOKS = List.of("ReviewFrame", "ReviewPick", "ReviewOutline");
    private final Set<String> pending = new HashSet<>(CLIENT_HOOKS);

    @Override public List<String> getMixins() {
        if (MixinEnvironment.getCurrentEnvironment().getSide() != MixinEnvironment.Side.CLIENT) return List.of();
        if (!enabled) {
            LOG.info("LifeRP diagnostics OFF");
            return List.of();
        }
        LOG.info("計測不能（必須フック適用待ち）: {}", CLIENT_HOOKS);
        return CLIENT_HOOKS;
    }

    @Override public synchronized void postApply(String target, ClassNode node, String mixin, IMixinInfo info) {
        // Mixin validates every required injection before calling postApply.
        if (pending.remove(info.getName()) && pending.isEmpty())
            LOG.info("LifeRP diagnostic hooks applied: ReviewFrame, ReviewPick, ReviewOutline");
    }
}
