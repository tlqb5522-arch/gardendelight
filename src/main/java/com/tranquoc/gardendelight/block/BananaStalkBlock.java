package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.registry.GDBlocks;
import com.tranquoc.gardendelight.registry.GDItems;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.BonemealableBlock;
import net.minecraft.world.level.block.CropBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

// Thân chuối (khối dưới). Lớn hết (tuổi 3) thì mọc tán lá ở trên; buồng chuối ra ở tán lá — cách làm giống cây lúa của Farmer's Delight.
public class BananaStalkBlock extends CropBlock {
    public static final IntegerProperty AGE = BlockStateProperties.AGE_3;
    private static final VoxelShape[] SHAPES = new VoxelShape[]{
            Block.box(4, 0, 4, 12, 8, 12),
            Block.box(3, 0, 3, 13, 12, 13),
            Block.box(2, 0, 2, 14, 16, 14),
            Block.box(2, 0, 2, 14, 16, 14)};

    public BananaStalkBlock(Properties properties) {
        super(properties);
    }

    @Override
    public IntegerProperty getAgeProperty() {
        return AGE;
    }

    @Override
    public int getMaxAge() {
        return 3;
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(AGE);
    }

    @Override
    protected ItemLike getBaseSeedId() {
        return GDItems.BANANA_SHOOT;
    }

    @Override
    public VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPES[state.getValue(AGE)];
    }

    @Override
    public boolean isRandomlyTicking(BlockState state) {
        return true;
    }

    @Override
    public void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (level.getRawBrightness(pos.above(), 0) < 9 || random.nextInt(6) != 0) {
            return;
        }
        int age = state.getValue(AGE);
        if (age < this.getMaxAge()) {
            level.setBlock(pos, state.setValue(AGE, age + 1), 2);
        } else {
            growCanopy(level, pos, 0);
        }
    }

    private static boolean growCanopy(Level level, BlockPos pos, int canopyAge) {
        BlockState top = GDBlocks.BANANA_CANOPY.defaultBlockState().setValue(BananaCanopyBlock.AGE, canopyAge);
        if (level.isEmptyBlock(pos.above()) && top.canSurvive(level, pos.above())) {
            level.setBlockAndUpdate(pos.above(), top);
            return true;
        }
        return false;
    }

    @Override
    public boolean isValidBonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source) {
        BlockState upper = level.getBlockState(pos.above());
        if (upper.getBlock() instanceof BananaCanopyBlock canopy) {
            return !canopy.isMaxAge(upper);
        }
        return true;
    }

    @Override
    public boolean isBonemealSuccess(Level level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        return true;
    }

    @Override
    public void performBonemeal(ServerLevel level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        int grown = state.getValue(AGE) + Mth.nextInt(random, 1, 2);
        if (grown <= this.getMaxAge()) {
            level.setBlockAndUpdate(pos, state.setValue(AGE, grown));
            return;
        }
        BlockState top = level.getBlockState(pos.above());
        if (top.getBlock() instanceof BananaCanopyBlock canopy) {
            if (canopy.isValidBonemealTarget(level, pos.above(), top, source)) {
                canopy.performBonemeal(level, random, pos.above(), top, source);
            }
        } else if (state.getValue(AGE) < this.getMaxAge()) {
            level.setBlockAndUpdate(pos, state.setValue(AGE, this.getMaxAge()));
        } else {
            growCanopy(level, pos, 0);
        }
    }
}
