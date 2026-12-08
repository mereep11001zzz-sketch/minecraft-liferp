package dev.liferp.mixin;

import dev.liferp.client.ReviewTrace;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.phys.HitResult;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

@Mixin(LocalPlayer.class)
abstract class ReviewPick {
    @Redirect(method="pick", at=@At(value="INVOKE",
            target="Lnet/minecraft/world/entity/Entity;pick(DFZ)Lnet/minecraft/world/phys/HitResult;"))
    private static HitResult liferp$groundRay(Entity entity, double distance, float partial, boolean fluids) {
        return ReviewTrace.pick(entity, distance, partial, fluids);
    }
}
