package com.tranquoc.gardendelight.block;

import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.BonemealableBlock;
import net.minecraft.world.level.block.LeavesBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;

/**
 * Lá cây ăn quả. age: 0 lá, từ 1 trở lên là ra hoa (2 và 3 chỉ còn ở thế giới cũ, coi như ra hoa).
 * BELOW: như cây đước, chỉ mặt lá quay xuống đất ra hoa rồi đậu một quả treo ngay bên dưới.
 * TRUNK (mít): quả bám thân cây gần đó. Đậu quả xong lá trở lại bình thường.
 */
public class FruitLeavesBlock extends LeavesBlock implements BonemealableBlock {
    public enum Hang { BELOW, TRUNK }
    public static final IntegerProperty AGE = IntegerProperty.create("age", 0, 3);
    private final Hang hang;
    private final Supplier<Block> hangingFruit;

    public FruitLeavesBlock(Hang hang, Supplier<Block> hangingFruit, Properties properties) {
        super(net.minecraft.world.level.block.sounds.AmbientLeavesBlockSoundPlayer.noAmbientSound(), properties);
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
        this.advance(state, level, pos, random);
    }

    private void advance(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        boolean flowering = state.getValue(AGE) > 0;
        if (this.hang == Hang.BELOW && !this.hasRoomBelow(level, pos)) {
            if (flowering) level.setBlock(pos, state.setValue(AGE, 0), 2);
        } else if (!flowering) {
            level.setBlock(pos, state.setValue(AGE, 1), 2);
        } else if (this.trySpawnHanging(level, pos, random)) {
            level.setBlock(pos, state.setValue(AGE, 0), 2);
        }
    }

    /** Dưới lá là ô trống và bốn ô cạnh ô đó chưa có quả, để quả không mọc san sát. */
    private boolean hasRoomBelow(LevelReader level, BlockPos pos) {
        BlockPos below = pos.below();
        if (!level.getBlockState(below).isAir()) return false;
        for (Direction d : Direction.Plane.HORIZONTAL) {
            if (level.getBlockState(below.relative(d)).is(this.hangingFruit.get())) return false;
        }
        return true;
    }

    private boolean trySpawnHanging(ServerLevel level, BlockPos pos, RandomSource random) {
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

    // Bột xương lên lá như lá cây đước: ra hoa, thêm lần nữa thì đậu quả non.
    @Override
    public boolean isValidBonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source) {
        return this.hang == Hang.BELOW && this.hasRoomBelow(level, pos);
    }

    @Override
    public boolean isBonemealSuccess(Level level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        return true;
    }

    @Override
    public void performBonemeal(ServerLevel level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        this.advance(state, level, pos, random);
    }
}
