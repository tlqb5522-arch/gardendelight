package com.tranquoc.gardendelight.block;

import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.LeavesBlock;
import net.minecraft.world.level.block.sounds.AmbientLeavesBlockSoundPlayer;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import org.jspecify.annotations.Nullable;

/**
 * Lá cây ăn quả. age: 0 lá, 1 ra hoa, 2 quả xanh, 3 quả chín (hái bằng chuột phải).
 * Với bưởi và mít, quả to mọc thành khối riêng: khi ra hoa, lá đậu một quả treo dưới tán (bưởi)
 * hoặc bám thân cây gần đó (mít), rồi trở lại lá thường.
 */
public class FruitLeavesBlock extends LeavesBlock {
    public enum Hang { NONE, BELOW, TRUNK }
    public static final IntegerProperty AGE = IntegerProperty.create("age", 0, 3);
    private final Supplier<ItemLike> fruit;
    private final Hang hang;
    private final @Nullable Supplier<Block> hangingFruit;

    public FruitLeavesBlock(Supplier<ItemLike> fruit, Hang hang, @Nullable Supplier<Block> hangingFruit, Properties properties) {
        super(AmbientLeavesBlockSoundPlayer.noAmbientSound(), properties);
        this.fruit = fruit;
        this.hang = hang;
        this.hangingFruit = hangingFruit;
        this.registerDefaultState(this.defaultBlockState().setValue(AGE, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(AGE);
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return true;
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (this.decaying(state)) {
            super.randomTick(state, level, pos, random);
            return;
        }
        if (random.nextInt(6) != 0) return;
        int age = state.getValue(AGE);
        if (this.hang == Hang.NONE) {
            if (age < 3) level.setBlock(pos, state.setValue(AGE, age + 1), 2);
        } else if (age == 0) {
            level.setBlock(pos, state.setValue(AGE, 1), 2);
        } else if (this.trySpawnHanging(level, pos, random)) {
            level.setBlock(pos, state.setValue(AGE, 0), 2);
        }
    }

    private boolean trySpawnHanging(ServerLevel level, BlockPos pos, RandomSource random) {
        if (this.hangingFruit == null) return false;
        BlockState fruitState = this.hangingFruit.get().defaultBlockState();
        if (this.hang == Hang.BELOW) {
            BlockPos below = pos.below();
            if (level.isEmptyBlock(below) && fruitState.canSurvive(level, below)) {
                level.setBlockAndUpdate(below, fruitState);
                return true;
            }
            return false;
        }
        // Mít: tìm một mặt bên còn trống của thân cây trong khoảng gần dưới tán
        for (int i = 0; i < 6; i++) {
            BlockPos log = pos.offset(random.nextInt(5) - 2, -1 - random.nextInt(4), random.nextInt(5) - 2);
            if (!level.getBlockState(log).is(BlockTags.LOGS)) continue;
            Direction side = Direction.Plane.HORIZONTAL.getRandomDirection(random);
            BlockPos target = log.relative(side);
            if (level.isEmptyBlock(target) && fruitState.canSurvive(level, target)) {
                level.setBlockAndUpdate(target, fruitState);
                return true;
            }
        }
        return false;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (this.hang != Hang.NONE || state.getValue(AGE) < 3) return InteractionResult.PASS;
        if (level instanceof ServerLevel serverLevel) {
            Block.popResource(serverLevel, pos, new ItemStack(this.fruit.get(), 1 + serverLevel.getRandom().nextInt(2)));
            serverLevel.playSound(null, pos, SoundEvents.SWEET_BERRY_BUSH_PICK_BERRIES, SoundSource.BLOCKS, 1.0F, 0.8F + serverLevel.getRandom().nextFloat() * 0.4F);
            serverLevel.setBlock(pos, state.setValue(AGE, 0), 2);
            com.tranquoc.gardendelight.advancement.GDTriggers.award(com.tranquoc.gardendelight.advancement.GDTriggers.LEAF_FRUIT, player);
        }
        return InteractionResult.SUCCESS;
    }
}
