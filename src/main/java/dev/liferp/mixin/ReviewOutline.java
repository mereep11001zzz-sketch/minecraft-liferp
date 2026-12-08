package dev.liferp.mixin;

import dev.liferp.client.ReviewTrace;
import net.minecraft.client.Camera;
import net.minecraft.client.renderer.LevelRenderer;
import net.minecraft.client.renderer.state.level.LevelRenderState;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.core.BlockPos;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.*;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

@Mixin(LevelRenderer.class)
abstract class ReviewOutline {
    @Unique private ReviewTrace.Stage liferp$prep, liferp$draw;

    @Inject(method="extractBlockOutline", at=@At("HEAD"), cancellable=true)
    private void liferp$startPrep(Camera camera, LevelRenderState state, CallbackInfo ci) {
        if (!ReviewTrace.active()) return;
        if (ReviewTrace.NO_PREP) {
            state.blockOutlineRenderState = null;
            ci.cancel();
        } else liferp$prep = ReviewTrace.begin("prepareOutline");
    }

    @Redirect(method="extractBlockOutline", at=@At(value="INVOKE",
        target="Lnet/minecraft/world/level/block/state/BlockState;getShape(Lnet/minecraft/world/level/BlockGetter;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/phys/shapes/CollisionContext;)Lnet/minecraft/world/phys/shapes/VoxelShape;"))
    private VoxelShape liferp$shape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        if (!ReviewTrace.active()) return state.getShape(level, pos, context);
        var event = ReviewTrace.begin("getOutlineShape");
        try { return state.getShape(level, pos, context); }
        finally { event.commit(); }
    }

    @Inject(method="extractBlockOutline", at=@At("RETURN"))
    private void liferp$endPrep(CallbackInfo ci) {
        if (liferp$prep != null) { liferp$prep.commit(); liferp$prep = null; }
    }

    @Inject(method="renderBlockOutline", at=@At("HEAD"), cancellable=true)
    private void liferp$startDraw(CallbackInfo ci) {
        if (!ReviewTrace.active()) return;
        if (ReviewTrace.NO_LINES) ci.cancel();
        else liferp$draw = ReviewTrace.begin("outlineSubmission");
    }

    @Inject(method="renderBlockOutline", at=@At("RETURN"))
    private void liferp$endDraw(CallbackInfo ci) {
        if (liferp$draw != null) { liferp$draw.commit(); liferp$draw = null; }
    }

    @Inject(method="renderHitOutline", at=@At("HEAD"))
    private void liferp$lines(CallbackInfo ci) {
        if (ReviewTrace.active()) ReviewTrace.begin("emitOutlineLines").commit();
    }
}
