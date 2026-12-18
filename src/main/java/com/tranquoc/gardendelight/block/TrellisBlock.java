package com.tranquoc.gardendelight.block;

import net.minecraft.core.BlockPos;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Giàn tre: khung đan cho mướp, bầu, đậu đũa leo; leo trèo được như thang. */
public class TrellisBlock extends Block {
    private static final VoxelShape SHAPE = Shapes.or(Block.box(7.0, 0.0, 0.0, 9.0, 16.0, 16.0), Block.box(0.0, 0.0, 7.0, 16.0, 16.0, 9.0));
    private static final VoxelShape COLLISION = Block.box(6.0, 0.0, 6.0, 10.0, 16.0, 10.0);

    public TrellisBlock(Properties properties) {
        super(properties);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }

    @Override
    protected VoxelShape getCollisionShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return COLLISION;
    }
}
