package dev.liferp.mixin;

import dev.liferp.Futaiwa;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.phys.Vec3;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(Entity.class)
abstract class BasinStep {
    // Vanilla accepts the first improvement, even if it clips the rest of a normal stride
    // at the next subcolumn. Try the usual up / horizontal / down clearance test.
    @Inject(method="collide", at=@At("RETURN"), cancellable=true)
    private void liferp$completeStep(Vec3 desired, CallbackInfoReturnable<Vec3> result) {
        Entity self = (Entity)(Object)this;
        Vec3 original = result.getReturnValue();
        if (!(self instanceof Player) || !self.level().dimension().identifier().equals(Futaiwa.ID)
                || self.isSpectator() || ((Player)self).getAbilities().flying || desired.y > 0
                || desired.horizontalDistanceSqr() < 1e-10
                || !(self.onGround() || desired.y < 0 && original.y > desired.y)) return;
        var box = self.getBoundingBox();
        var world = self.level();
        double step = self.maxUpStep();
        if (step <= 0) return;
        var others = world.getEntityCollisions(self, box.expandTowards(desired.x, step, desired.z)
                .expandTowards(0, desired.y - step, 0));
        if (desired.horizontalDistanceSqr() <= original.horizontalDistanceSqr() + 1e-10) {
            // Y is normally clipped before X/Z. On a descending triangle that can leave the
            // footprint in mid-air for a tick. Only follow a surface inside one real step.
            if (self.onGround() && desired.y < 0 && original.y <= 0) {
                double reach = step + original.y;
                if (reach > 0) {
                    var probe = Entity.collideBoundingBox(self, new Vec3(0,-reach,0),
                            box.move(original), world, others);
                    if (probe.y < -1e-7 && probe.y > -reach + 1e-7)
                        result.setReturnValue(original.add(0, probe.y, 0));
                }
            }
            return;
        }
        var up = Entity.collideBoundingBox(self, new Vec3(0,step,0), box, world, others);
        var across = Entity.collideBoundingBox(self, new Vec3(desired.x,0,desired.z), box.move(up), world, others);
        if (across.horizontalDistanceSqr() <= original.horizontalDistanceSqr() + 1e-10) return;
        var down = Entity.collideBoundingBox(self, new Vec3(0, desired.y-up.y, 0),
                box.move(up).move(across), world, others);
        result.setReturnValue(across.add(0, up.y+down.y, 0));
    }
}
