package com.tranquoc.gardendelight.block;

import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.gameevent.GameEvent;
import net.minecraft.world.phys.BlockHitResult;

/**
 * Rau thơm, hành lá, rau cần: khi chín, nhấn chuột phải để cắt lấy lá (1-2 cây), gốc giữ lại và mọc lại từ giai đoạn giữa.
 * Phá khối vẫn thu hoạch như cây thường.
 */
public class HerbCropBlock extends GardenCropBlock {
    private static final int REGROW_AGE = 4;
    private final Supplier<ItemLike> produce;

    public HerbCropBlock(Supplier<ItemLike> seed, Supplier<ItemLike> produce, Properties properties) {
        super(seed, properties);
        this.produce = produce;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hitResult) {
        if (!this.isMaxAge(state)) {
            return super.useWithoutItem(state, level, pos, player, hitResult);
        }
        if (level instanceof ServerLevel serverLevel) {
            Block.popResource(serverLevel, pos, new ItemStack(this.produce.get(), 1 + serverLevel.getRandom().nextInt(2)));
            serverLevel.playSound(null, pos, SoundEvents.SWEET_BERRY_BUSH_PICK_BERRIES, SoundSource.BLOCKS, 1.0F, 0.8F + serverLevel.getRandom().nextFloat() * 0.4F);
            BlockState newState = state.setValue(this.getAgeProperty(), REGROW_AGE);
            serverLevel.setBlock(pos, newState, 2);
            serverLevel.gameEvent(GameEvent.BLOCK_CHANGE, pos, GameEvent.Context.of(player, newState));
            com.tranquoc.gardendelight.advancement.GDTriggers.award(com.tranquoc.gardendelight.advancement.GDTriggers.HERB_HARVEST, player);
        }
        return InteractionResult.SUCCESS;
    }
}
