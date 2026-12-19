package com.tranquoc.gardendelight.block;

import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Mía tím: trồng bằng khúc mía trên đất canh tác; khi đủ lớn sẽ vươn thêm đoạn phía trên, cao tối đa 3 khối.
 * Chặt đoạn trên lấy mía, gốc giữ lại mọc tiếp; chặt gốc thì cả cây đổ.
 */
public class TallCaneCropBlock extends GardenCropBlock {
    public static final int MAX_HEIGHT = 3;
    private static final int GROW_UP_AGE = 5;
    private static final VoxelShape SHAPE = Block.box(3.0, 0.0, 3.0, 13.0, 16.0, 13.0);

    public TallCaneCropBlock(Supplier<ItemLike> seed, Properties properties) {
        super(seed, properties);
    }

    @Override
    public VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return this.getAge(state) >= 3 || level.getBlockState(pos.below()).is(this) ? SHAPE : super.getShape(state, level, pos, context);
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return true;
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (level.getRawBrightness(pos, 0) < 9) return;
        int age = this.getAge(state);
        if (age < this.getMaxAge()) {
            float speed = getGrowthSpeed(this, level, pos);
            if (random.nextInt((int) (25.0F / speed) + 1) == 0) {
                level.setBlock(pos, state.setValue(this.getAgeProperty(), age + 1), 2);
            }
        }
        if (age >= GROW_UP_AGE && random.nextFloat() < 0.25F) {
            this.growUp(level, pos);
        }
    }

    private boolean growUp(ServerLevel level, BlockPos pos) {
        BlockPos above = pos.above();
        if (!level.isEmptyBlock(above)) return false;
        int height = 1;
        while (height <= MAX_HEIGHT && level.getBlockState(pos.below(height)).is(this)) height++;
        if (height >= MAX_HEIGHT) return false;
        level.setBlockAndUpdate(above, this.defaultBlockState());
        return true;
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        if (level.getBlockState(pos.below()).is(this)) return true;
        return super.canSurvive(state, level, pos);
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos, Direction direction,
                                     BlockPos neighborPos, BlockState neighborState, RandomSource random) {
        if (!state.canSurvive(level, pos)) {
            ticks.scheduleTick(pos, this, 1);
        }
        return state;
    }

    @Override
    protected void tick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (!state.canSurvive(level, pos)) {
            level.destroyBlock(pos, true);
        }
    }

    @Override
    public boolean isValidBonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source) {
        return !this.isMaxAge(state) || level.getBlockState(pos.above()).isAir();
    }

    @Override
    public void performBonemeal(ServerLevel level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        int age = Math.min(this.getMaxAge(), this.getAge(state) + this.getBonemealAgeIncrease(level));
        level.setBlock(pos, state.setValue(this.getAgeProperty(), age), 2);
        if (age >= GROW_UP_AGE) this.growUp(level, pos);
    }
}
