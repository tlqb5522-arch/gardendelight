package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.registry.GDItems;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.util.StringRepresentable;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.ItemUtils;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.jspecify.annotations.Nullable;
import vectorwing.farmersdelight.common.tag.ModTags;

/**
 * Ấm trà: đổ một xô nước, cho một nắm chè khô (trà xanh, ô long, hồng trà) rồi đặt lên bếp/lửa trại.
 * Sau 10 giây trà ngấm, rót được 4 chén bằng chén trà.
 */
public class TeapotBlock extends Block {
    public enum Tea implements StringRepresentable {
        NONE, GREEN, OOLONG, BLACK, LOTUS, BITTER_MELON;
        @Override public String getSerializedName() { return name().toLowerCase(java.util.Locale.ROOT); }
    }
    public static final EnumProperty<Direction> FACING = BlockStateProperties.HORIZONTAL_FACING;
    public static final BooleanProperty WATER = BooleanProperty.create("water");
    public static final EnumProperty<Tea> TEA = EnumProperty.create("tea", Tea.class);
    public static final BooleanProperty BREWED = BooleanProperty.create("brewed");
    public static final IntegerProperty SERVINGS = IntegerProperty.create("servings", 0, 4);
    public static final int BREW_TICKS = 200;
    private static final VoxelShape SHAPE = Block.box(4.0, 0.0, 4.0, 12.0, 9.0, 12.0);

    public TeapotBlock(Properties properties) {
        super(properties);
        this.registerDefaultState(this.stateDefinition.any().setValue(FACING, Direction.NORTH).setValue(WATER, false)
                .setValue(TEA, Tea.NONE).setValue(BREWED, false).setValue(SERVINGS, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FACING, WATER, TEA, BREWED, SERVINGS);
    }

    @Override
    public @Nullable BlockState getStateForPlacement(BlockPlaceContext context) {
        return this.defaultBlockState().setValue(FACING, context.getHorizontalDirection().getOpposite());
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }

    private static Tea teaOf(ItemStack stack) {
        if (stack.is(GDItems.DRIED_GREEN_TEA)) return Tea.GREEN;
        if (stack.is(GDItems.OOLONG_TEA_LEAVES)) return Tea.OOLONG;
        if (stack.is(GDItems.BLACK_TEA_LEAVES)) return Tea.BLACK;
        if (stack.is(GDItems.LOTUS_TEA)) return Tea.LOTUS;
        if (stack.is(GDItems.DRIED_BITTER_MELON)) return Tea.BITTER_MELON;
        return Tea.NONE;
    }

    private static @Nullable Item cupOf(Tea tea) {
        return switch (tea) {
            case GREEN -> GDItems.CUP_OF_GREEN_TEA;
            case OOLONG -> GDItems.CUP_OF_OOLONG_TEA;
            case BLACK -> GDItems.CUP_OF_BLACK_TEA;
            case LOTUS -> GDItems.CUP_OF_LOTUS_TEA;
            case BITTER_MELON -> GDItems.CUP_OF_BITTER_MELON_TEA;
            case NONE -> null;
        };
    }

    /** Có nguồn nhiệt bên dưới (bếp, lửa trại đang cháy...) theo tag của Farmer's Delight, kể cả qua khối dẫn nhiệt. */
    public static boolean isHeated(LevelReader level, BlockPos pos) {
        BlockState below = level.getBlockState(pos.below());
        if (below.is(ModTags.Blocks.HEAT_SOURCES)) {
            return !below.hasProperty(BlockStateProperties.LIT) || below.getValue(BlockStateProperties.LIT);
        }
        if (below.is(ModTags.Blocks.HEAT_CONDUCTORS)) {
            BlockState further = level.getBlockState(pos.below(2));
            if (further.is(ModTags.Blocks.HEAT_SOURCES)) {
                return !further.hasProperty(BlockStateProperties.LIT) || further.getValue(BlockStateProperties.LIT);
            }
        }
        return false;
    }

    private static boolean waitingToBrew(BlockState state) {
        return state.getValue(WATER) && state.getValue(TEA) != Tea.NONE && !state.getValue(BREWED);
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        // Đổ nước
        if (stack.is(Items.WATER_BUCKET) && !state.getValue(WATER)) {
            if (!level.isClientSide()) {
                player.setItemInHand(hand, ItemUtils.createFilledResult(stack, player, new ItemStack(Items.BUCKET)));
                level.setBlock(pos, state.setValue(WATER, true), 3);
                level.playSound(null, pos, SoundEvents.BUCKET_EMPTY, SoundSource.BLOCKS, 1.0F, 1.0F);
            }
            return InteractionResult.SUCCESS;
        }
        // Cho chè vào
        Tea tea = teaOf(stack);
        if (tea != Tea.NONE && state.getValue(WATER) && state.getValue(TEA) == Tea.NONE) {
            if (!level.isClientSide()) {
                stack.consume(1, player);
                level.setBlock(pos, state.setValue(TEA, tea), 3);
                level.playSound(null, pos, SoundEvents.AZALEA_LEAVES.placeSound().orElseThrow().value(), SoundSource.BLOCKS, 0.8F, 1.2F);
                if (isHeated(level, pos)) level.scheduleTick(pos, this, BREW_TICKS);
            }
            return InteractionResult.SUCCESS;
        }
        // Rót trà
        if (stack.is(GDItems.TEA_CUP) && state.getValue(BREWED) && state.getValue(SERVINGS) > 0) {
            Item cup = cupOf(state.getValue(TEA));
            if (cup == null) return InteractionResult.TRY_WITH_EMPTY_HAND;
            if (!level.isClientSide()) {
                player.setItemInHand(hand, ItemUtils.createFilledResult(stack, player, new ItemStack(cup)));
                int left = state.getValue(SERVINGS) - 1;
                level.setBlock(pos, left > 0 ? state.setValue(SERVINGS, left)
                        : this.defaultBlockState().setValue(FACING, state.getValue(FACING)), 3);
                level.playSound(null, pos, SoundEvents.BOTTLE_FILL, SoundSource.BLOCKS, 1.0F, 1.0F);
            }
            return InteractionResult.SUCCESS;
        }
        return InteractionResult.TRY_WITH_EMPTY_HAND;
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos, Direction direction,
                                     BlockPos neighborPos, BlockState neighborState, RandomSource random) {
        if (direction == Direction.DOWN && waitingToBrew(state) && isHeated(level, pos)) {
            ticks.scheduleTick(pos, this, BREW_TICKS);
        }
        return state;
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return waitingToBrew(state);
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (isHeated(level, pos) && !level.getBlockTicks().hasScheduledTick(pos, this)) {
            level.scheduleTick(pos, this, BREW_TICKS);
        }
    }

    @Override
    protected void tick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (waitingToBrew(state) && isHeated(level, pos)) {
            level.setBlock(pos, state.setValue(BREWED, true).setValue(SERVINGS, 4), 3);
            level.playSound(null, pos, SoundEvents.BREWING_STAND_BREW, SoundSource.BLOCKS, 0.6F, 1.2F);
            com.tranquoc.gardendelight.advancement.GDTriggers.awardNear(com.tranquoc.gardendelight.advancement.GDTriggers.TEA_BREWED, level, pos, 12);
        }
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (state.getValue(BREWED) && random.nextInt(3) == 0) {
            Direction f = state.getValue(FACING);
            double x = pos.getX() + 0.5 + f.getStepX() * 0.32;
            double z = pos.getZ() + 0.5 + f.getStepZ() * 0.32;
            level.addParticle(ParticleTypes.WHITE_SMOKE, x, pos.getY() + 0.55, z, 0.0, 0.02, 0.0);
        }
    }
}
