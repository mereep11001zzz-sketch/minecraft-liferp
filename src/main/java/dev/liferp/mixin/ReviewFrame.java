package dev.liferp.mixin;

import dev.liferp.client.ReviewTrace;
import net.minecraft.client.Minecraft;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(Minecraft.class)
abstract class ReviewFrame {
    @Inject(method="renderFrame(Z)V", at=@At("HEAD"))
    private void liferp$frame(CallbackInfo ci) {
        if (ReviewTrace.ENABLED) ReviewTrace.startFrame();
    }

    @Inject(method="renderFrame(Z)V", at=@At(value="INVOKE", target="Lnet/minecraft/client/Minecraft;pick(F)V"))
    private void liferp$beforePick(CallbackInfo ci) {
        if (ReviewTrace.ENABLED) ReviewTrace.renderPick = true;
    }

    @Inject(method="renderFrame(Z)V", at=@At(value="INVOKE", target="Lnet/minecraft/client/Minecraft;pick(F)V", shift=At.Shift.AFTER))
    private void liferp$afterPick(CallbackInfo ci) {
        if (ReviewTrace.ENABLED) ReviewTrace.recordPose();
    }

    @Inject(method="renderFrame(Z)V", at=@At(value="INVOKE", target="Lcom/mojang/blaze3d/systems/RenderSystem;flipFrame(Lcom/mojang/blaze3d/TracyFrameCapture;)V"))
    private void liferp$swap(CallbackInfo ci) {
        if (ReviewTrace.active()) ReviewTrace.begin("beforeSwap").commit();
    }
}
