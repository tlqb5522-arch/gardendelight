package com.tranquoc.gardendelight.item;

import com.tranquoc.gardendelight.block.TeaCupBlock;
import com.tranquoc.gardendelight.block.TeapotBlock;
import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.gameevent.GameEvent;
import vectorwing.farmersdelight.common.item.ConsumableItem;

/** Chén trà đầy: cầm chuột phải để uống; Shift + chuột phải vào mặt khối để đặt chén xuống. */
public class PlaceableCupItem extends ConsumableItem {
    private final Supplier<Block> block;
    private final TeapotBlock.Tea tea;

    public PlaceableCupItem(Properties properties, Supplier<Block> block, TeapotBlock.Tea tea) {
        super(properties, true);
        this.block = block;
        this.tea = tea;
    }

    @Override
    public InteractionResult useOn(UseOnContext context) {
        Player player = context.getPlayer();
        if (player == null || !player.isSecondaryUseActive()) return InteractionResult.PASS;
        BlockPlaceContext ctx = new BlockPlaceContext(context);
        if (!ctx.canPlace()) return InteractionResult.FAIL;
        BlockState state = this.block.get().getStateForPlacement(ctx);
        if (state == null) return InteractionResult.FAIL;
        state = state.setValue(TeaCupBlock.TEA, this.tea);
        Level level = ctx.getLevel();
        BlockPos pos = ctx.getClickedPos();
        if (!state.canSurvive(level, pos)) return InteractionResult.FAIL;
        if (!level.isClientSide()) {
            level.setBlock(pos, state, 11);
            SoundType sound = state.getSoundType();
            level.playSound(null, pos, sound.getPlaceSound(), SoundSource.BLOCKS, (sound.getVolume() + 1.0F) / 2.0F, sound.getPitch() * 0.8F);
            level.gameEvent(GameEvent.BLOCK_PLACE, pos, GameEvent.Context.of(player, state));
            ItemStack stack = ctx.getItemInHand();
            stack.consume(1, player);
        }
        return InteractionResult.SUCCESS;
    }
}
