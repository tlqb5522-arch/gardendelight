package com.tranquoc.gardendelight.block;

import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Rau muống: thân rỗng mọc vươn cao một khối. Khi chín, cây mẹ bò lan sang tối đa 2 ô đất canh tác trống kề bên
 * (ngang hàng), mỗi ô mọc một cây non. Cây con không lan tiếp.
 */
public class WaterSpinachCropBlock extends GardenCropBlock {
    /** Số lần còn được lan. Cây trồng từ hạt: 2; cây con mọc ra: 0. */
    public static final IntegerProperty SPREAD = IntegerProperty.create("spread", 0, 2);
    private static final VoxelShape[] SHAPES = new VoxelShape[]{
            Block.box(2, 0, 2, 14, 4, 14), Block.box(2, 0, 2, 14, 5, 14),
            Block.box(2, 0, 2, 14, 8, 14), Block.box(2, 0, 2, 14, 10, 14),
            Block.box(2, 0, 2, 14, 12, 14), Block.box(2, 0, 2, 14, 13, 14),
            Block.box(2, 0, 2, 14, 14, 14), Block.box(2, 0, 2, 14, 16, 14)};

    public WaterSpinachCropBlock(Supplier<ItemLike> seed, Properties properties) {
        super(seed, properties);
        this.registerDefaultState(this.stateDefinition.any().setValue(this.getAgeProperty(), 0).setValue(SPREAD, 2));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(SPREAD);
    }

    @Override
    public VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPES[state.getValue(this.getAgeProperty())];
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return !this.isMaxAge(state) || state.getValue(SPREAD) > 0;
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
        } else if (state.getValue(SPREAD) > 0 && random.nextInt(5) == 0) {
            this.trySpread(state, level, pos, random);
        }
    }

    /** Bò sang một ô kề bên còn trống; trả về true nếu lan được. */
    private boolean trySpread(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        Direction start = Direction.Plane.HORIZONTAL.getRandomDirection(random);
        Direction dir = start;
        for (int i = 0; i < 4; i++) {
            BlockPos target = pos.relative(dir);
            BlockState child = this.defaultBlockState().setValue(SPREAD, 0);
            if (level.isEmptyBlock(target) && child.canSurvive(level, target)) {
                level.setBlockAndUpdate(target, child);
                level.setBlock(pos, state.setValue(SPREAD, state.getValue(SPREAD) - 1), 2);
                com.tranquoc.gardendelight.advancement.GDTriggers.awardNear(com.tranquoc.gardendelight.advancement.GDTriggers.SPINACH_SPREAD, level, pos, 24);
                return true;
            }
            dir = dir.getClockWise();
        }
        return false;
    }

    @Override
    public void growCrops(Level level, BlockPos pos, BlockState state) {
        int age = Math.min(this.getMaxAge(), this.getAge(state) + this.getBonemealAgeIncrease(level));
        level.setBlock(pos, state.setValue(this.getAgeProperty(), age), 2);
    }

    @Override
    public boolean isValidBonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source) {
        return !this.isMaxAge(state) || state.getValue(SPREAD) > 0;
    }

    @Override
    public void performBonemeal(ServerLevel level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        if (this.isMaxAge(state)) this.trySpread(state, level, pos, random);
        else this.growCrops(level, pos, state);
    }
}
