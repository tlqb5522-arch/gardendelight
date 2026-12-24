package com.tranquoc.gardendelight.block;

import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.state.BlockState;

/**
 * Lá lốt: rau ưa râm, chỉ lớn khi không thấy trời (dưới tán lá, mái che) và chịu được chỗ khá tối.
 * Trồng ngoài nắng thì cây vẫn sống nhưng đứng yên, bột xương cũng không có tác dụng.
 */
public class ShadeCropBlock extends HerbCropBlock {
    private static final int MIN_LIGHT = 4;

    public ShadeCropBlock(Supplier<ItemLike> seed, Supplier<ItemLike> produce, Properties properties) {
        super(seed, produce, properties);
    }

    public static boolean isShaded(LevelReader level, BlockPos pos) {
        return !level.canSeeSky(pos);
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        int age = this.getAge(state);
        if (age >= this.getMaxAge() || !isShaded(level, pos) || level.getRawBrightness(pos, 0) < MIN_LIGHT) return;
        if (random.nextInt((int) (25.0F / getGrowthSpeed(this, level, pos)) + 1) == 0) {
            level.setBlock(pos, this.getStateForAge(age + 1), 2);
        }
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        BlockPos below = pos.below();
        return this.mayPlaceOn(level.getBlockState(below), level, below);
    }

    @Override
    public boolean isValidBonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source) {
        return isShaded(level, pos) && super.isValidBonemealTarget(level, pos, state, source);
    }
}
