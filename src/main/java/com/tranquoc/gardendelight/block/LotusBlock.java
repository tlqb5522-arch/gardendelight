package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.registry.GDItems;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.tags.FluidTags;
import net.minecraft.tags.ItemTags;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.LilyPadBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import org.jspecify.annotations.Nullable;

/**
 * Sen: gieo hạt sen trên mặt ao sâu đúng 2 khối nước, đáy là bùn. age: 0 lá sen, 1 nụ, 2 hoa, 3 đài sen.
 * Hoa (age 2): nhấn chuột phải hái hoa sen, cây trở về lá. Đài sen (age 3): hái đài sen, cây trở về lá.
 * Ngó sen: lặn xuống, cầm xẻng nhấn chuột phải vào lớp bùn dưới gốc sen đã ra hoa (age >= 2).
 */
public class LotusBlock extends LilyPadBlock {
    public static final IntegerProperty AGE = BlockStateProperties.AGE_3;

    public LotusBlock(Properties properties) {
        super(properties);
        this.registerDefaultState(this.stateDefinition.any().setValue(AGE, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(AGE);
    }

    /** Ao đủ sâu: 2 khối nước ngay dưới, đáy thứ 3 là bùn. */
    public static boolean isPond(LevelReader level, BlockPos pos) {
        return level.getFluidState(pos.below()).is(FluidTags.WATER) && level.getFluidState(pos.below()).isSource()
                && level.getFluidState(pos.below(2)).is(FluidTags.WATER)
                && level.getBlockState(pos.below(3)).is(Blocks.MUD);
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        return isPond(level, pos) && level.getFluidState(pos).isEmpty();
    }

    /** Xẻng + chuột phải vào bùn dưới gốc sen đã ra hoa: đào được ngó sen, cây sen trở về lá. */
    public static InteractionResult onUseBlock(Player player, Level level, InteractionHand hand, BlockHitResult hit) {
        ItemStack tool = player.getItemInHand(hand);
        if (!tool.is(ItemTags.SHOVELS) || player.isSpectator()) return InteractionResult.PASS;
        BlockPos mud = hit.getBlockPos();
        if (!level.getBlockState(mud).is(Blocks.MUD)) return InteractionResult.PASS;
        BlockPos lotusPos = mud.above(3);
        BlockState lotus = level.getBlockState(lotusPos);
        if (!(lotus.getBlock() instanceof LotusBlock) || !level.getFluidState(mud.above()).is(FluidTags.WATER)
                || !level.getFluidState(mud.above(2)).is(FluidTags.WATER)) return InteractionResult.PASS;
        if (lotus.getValue(AGE) < 2) return InteractionResult.PASS;
        if (level instanceof ServerLevel serverLevel) {
            Block.popResource(serverLevel, mud.above(), new ItemStack(GDItems.LOTUS_ROOT, 1 + serverLevel.getRandom().nextInt(2)));
            serverLevel.playSound(null, mud, SoundEvents.MUD.breakSound().orElseThrow().value(), SoundSource.BLOCKS, 1.0F, 1.0F);
            serverLevel.setBlock(lotusPos, lotus.setValue(AGE, 0), 2);
            tool.hurtAndBreak(1, player, hand);
            com.tranquoc.gardendelight.advancement.GDTriggers.award(com.tranquoc.gardendelight.advancement.GDTriggers.LOTUS_ROOT, player);
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return state.getValue(AGE) < 3;
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (level.getRawBrightness(pos, 0) >= 9 && random.nextInt(6) == 0) {
            level.setBlock(pos, state.setValue(AGE, state.getValue(AGE) + 1), 2);
        }
    }

    private static @Nullable Item harvest(int age) {
        return age == 2 ? GDItems.LOTUS_FLOWER : age == 3 ? GDItems.LOTUS_SEED_POD : null;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        Item item = harvest(state.getValue(AGE));
        if (item == null) return InteractionResult.PASS;
        if (level instanceof ServerLevel serverLevel) {
            Block.popResource(serverLevel, pos, new ItemStack(item));
            serverLevel.playSound(null, pos, SoundEvents.SWEET_BERRY_BUSH_PICK_BERRIES, SoundSource.BLOCKS, 1.0F, 1.0F);
            serverLevel.setBlock(pos, state.setValue(AGE, 0), 2);
        }
        return InteractionResult.SUCCESS;
    }
}
