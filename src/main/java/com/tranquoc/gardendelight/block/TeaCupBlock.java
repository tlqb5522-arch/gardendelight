package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.registry.GDItems;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;
import net.minecraft.util.RandomSource;
import org.jspecify.annotations.Nullable;

/**
 * Chén trà đặt trên mặt khối. Chén có trà: nhấn chuột phải tay không để uống tại chỗ, còn lại chén không.
 */
public class TeaCupBlock extends Block {
    public static final EnumProperty<TeapotBlock.Tea> TEA = EnumProperty.create("tea", TeapotBlock.Tea.class);
    public static final EnumProperty<Direction> FACING = BlockStateProperties.HORIZONTAL_FACING;
    private static final VoxelShape SHAPE = Block.box(5.0, 0.0, 5.0, 11.0, 4.0, 11.0);

    public TeaCupBlock(Properties properties) {
        super(properties);
        this.registerDefaultState(this.stateDefinition.any().setValue(TEA, TeapotBlock.Tea.NONE).setValue(FACING, Direction.NORTH));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(TEA, FACING);
    }

    @Override
    public @Nullable BlockState getStateForPlacement(BlockPlaceContext context) {
        return this.defaultBlockState().setValue(FACING, context.getHorizontalDirection().getOpposite());
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        return Block.canSupportCenter(level, pos.below(), Direction.UP);
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos, Direction direction,
                                     BlockPos neighborPos, BlockState neighborState, RandomSource random) {
        return direction == Direction.DOWN && !state.canSurvive(level, pos) ? Blocks.AIR.defaultBlockState()
                : super.updateShape(state, level, ticks, pos, direction, neighborPos, neighborState, random);
    }

    public static @Nullable Item cupItem(TeapotBlock.Tea tea) {
        return switch (tea) {
            case GREEN -> GDItems.CUP_OF_GREEN_TEA;
            case OOLONG -> GDItems.CUP_OF_OOLONG_TEA;
            case BLACK -> GDItems.CUP_OF_BLACK_TEA;
            case LOTUS -> GDItems.CUP_OF_LOTUS_TEA;
            case BITTER_MELON -> GDItems.CUP_OF_BITTER_MELON_TEA;
            case NONE -> null;
        };
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        Item cup = cupItem(state.getValue(TEA));
        if (cup == null) return InteractionResult.PASS;
        if (!level.isClientSide()) {
            // uống như cầm chén uống, nhưng chén ở lại trên bàn
            ItemStack sip = new ItemStack(cup);
            sip.finishUsingItem(level, player);
            level.setBlock(pos, state.setValue(TEA, TeapotBlock.Tea.NONE), 3);
            level.playSound(null, pos, SoundEvents.GENERIC_DRINK.value(), SoundSource.PLAYERS, 0.8F, 1.0F);
        }
        return InteractionResult.SUCCESS;
    }
}
