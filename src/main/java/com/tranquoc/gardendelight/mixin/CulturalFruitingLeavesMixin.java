package com.tranquoc.gardendelight.mixin;

import com.tranquoc.gardendelight.compat.CulturalFruits;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.LeavesBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Lá có quả của Cultural Delights: không hái trên lá nữa mà đậu quả treo bên dưới. Không cài mod đó thì mixin này bị bỏ qua. */
@Pseudo
@Mixin(targets = "com.baisylia.culturaldelights.block.custom.FruitingLeaves")
public abstract class CulturalFruitingLeavesMixin {
    @Inject(method = "isRandomlyTicking", at = @At("HEAD"), cancellable = true, require = 0)
    private void gardendelight$alwaysTick(BlockState state, CallbackInfoReturnable<Boolean> cir) {
        cir.setReturnValue(true);
    }

    @Inject(method = "randomTick", at = @At("HEAD"), cancellable = true, require = 0)
    private void gardendelight$growBelow(BlockState state, ServerLevel level, BlockPos pos, RandomSource random, CallbackInfo ci) {
        if (!state.getValue(LeavesBlock.PERSISTENT) && state.getValue(LeavesBlock.DISTANCE) == 7) return;   // lá rời thân: rụng như cũ
        if (random.nextInt(6) == 0) CulturalFruits.advance(state, level, pos);
        ci.cancel();
    }

    @Inject(method = "useItemOn", at = @At("HEAD"), cancellable = true, require = 0)
    private void gardendelight$noPickByItem(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit, CallbackInfoReturnable<InteractionResult> cir) {
        cir.setReturnValue(stack.is(Items.BONE_MEAL) ? InteractionResult.PASS : InteractionResult.TRY_WITH_EMPTY_HAND);
    }

    @Inject(method = "useWithoutItem", at = @At("HEAD"), cancellable = true, require = 0)
    private void gardendelight$noPick(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit, CallbackInfoReturnable<InteractionResult> cir) {
        cir.setReturnValue(InteractionResult.PASS);
    }

    @Inject(method = "isValidBonemealTarget", at = @At("HEAD"), cancellable = true, require = 0)
    private void gardendelight$bonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source, CallbackInfoReturnable<Boolean> cir) {
        cir.setReturnValue(CulturalFruits.hasRoomBelow(level, pos, state));
    }

    @Inject(method = "performBonemeal", at = @At("HEAD"), cancellable = true, require = 0)
    private void gardendelight$bonemeal(ServerLevel level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source, CallbackInfo ci) {
        CulturalFruits.advance(state, level, pos);
        ci.cancel();
    }
}
