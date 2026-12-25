package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.GardenDelight;
import java.util.List;
import java.util.Map;
import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.Registries;
import net.minecraft.tags.TagKey;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Nấm tuyết: mọc như linh chi nhưng bám thân cây điệp hợp và khối purpur ở The End. */
public class TremellaBlock extends LingzhiBlock {
    public static final TagKey<Block> GROWS_ON = TagKey.create(Registries.BLOCK, GardenDelight.id("tremella_grows_on"));
    private static final List<Map<Direction, VoxelShape>> SHAPES = List.of(
            Shapes.rotateHorizontal(Block.box(5, 5, 0, 11, 11, 4)),
            Shapes.rotateHorizontal(Block.box(3, 3, 0, 13, 13, 6)),
            Shapes.rotateHorizontal(Block.box(1, 1, 0, 15, 15, 8)));

    public TremellaBlock(Supplier<ItemLike> produce, Properties properties) {
        super(produce, properties);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPES.get(state.getValue(AGE)).get(state.getValue(FACING));
    }

    /** Không bám khi trên hoặc dưới là cành điệp hợp: cành bị kẹp hai đầu sẽ tự gãy. */
    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        return level.getBlockState(pos.relative(state.getValue(FACING))).is(GROWS_ON)
                && !level.getBlockState(pos.above()).is(Blocks.CHORUS_PLANT) && !level.getBlockState(pos.below()).is(Blocks.CHORUS_PLANT);
    }

    @Override
    protected boolean needsSupportFrom(Direction direction, Direction facing) {
        return direction.getAxis().isVertical() || super.needsSupportFrom(direction, facing);
    }
}
