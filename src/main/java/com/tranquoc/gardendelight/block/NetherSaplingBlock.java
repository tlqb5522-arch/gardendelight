package com.tranquoc.gardendelight.block;

import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.TagKey;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SaplingBlock;
import net.minecraft.world.level.block.grower.TreeGrower;
import net.minecraft.world.level.block.state.BlockState;

/** Cây non sống được ở Nether, The End: ngoài đất thường còn bén rễ trên các khối trong thẻ soil, lớn không cần ánh sáng. */
public class NetherSaplingBlock extends SaplingBlock {
    private final TagKey<Block> soil;

    public NetherSaplingBlock(TreeGrower grower, TagKey<Block> soil, Properties properties) {
        super(grower, properties);
        this.soil = soil;
    }

    @Override
    protected boolean mayPlaceOn(BlockState state, BlockGetter level, BlockPos pos) {
        return super.mayPlaceOn(state, level, pos) || state.is(this.soil);
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (random.nextInt(7) == 0) this.advanceTree(level, pos, state, random);
    }
}
