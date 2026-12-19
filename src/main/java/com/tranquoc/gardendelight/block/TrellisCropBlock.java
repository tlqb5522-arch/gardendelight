package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.registry.GDBlocks;
import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.jspecify.annotations.Nullable;

/**
 * Dây leo giàn (mướp, bầu, đậu đũa). Gốc trồng trên đất canh tác; khi đủ lớn sẽ leo lên giàn tre phía trên,
 * cao tối đa 3 khối. Mỗi đoạn tự ra hoa, ra quả; nhấn chuột phải để hái, dây giữ lại và ra quả tiếp.
 * Đoạn nằm trên giàn (trellis=true) khi bị phá sẽ trả lại giàn.
 */
public class TrellisCropBlock extends GardenCropBlock {
    public static final BooleanProperty TRELLIS = BooleanProperty.create("trellis");
    public static final int MAX_HEIGHT = 3;
    private static final int CLIMB_AGE = 4;
    private static final int REGROW_AGE = 5;
    private static final VoxelShape SHAPE = Block.box(2.0, 0.0, 2.0, 14.0, 16.0, 14.0);
    private final Supplier<ItemLike> produce;

    public TrellisCropBlock(Supplier<ItemLike> seed, Supplier<ItemLike> produce, Properties properties) {
        super(seed, properties);
        this.produce = produce;
        this.registerDefaultState(this.stateDefinition.any().setValue(this.getAgeProperty(), 0).setValue(TRELLIS, false));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        super.createBlockStateDefinition(builder);
        builder.add(TRELLIS);
    }

    @Override
    public VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return state.getValue(TRELLIS) || this.getAge(state) >= CLIMB_AGE ? SHAPE : super.getShape(state, level, pos, context);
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
        if (age >= CLIMB_AGE && random.nextFloat() < 0.3F) {
            this.climb(level, pos);
        }
    }

    /** Leo lên giàn ngay phía trên nếu dây chưa đủ 3 khối. */
    private boolean climb(ServerLevel level, BlockPos pos) {
        BlockPos above = pos.above();
        if (!level.getBlockState(above).is(GDBlocks.BAMBOO_TRELLIS)) return false;
        int height = 1;
        while (height <= MAX_HEIGHT && level.getBlockState(pos.below(height)).is(this)) height++;
        if (height >= MAX_HEIGHT) return false;
        level.setBlockAndUpdate(above, this.defaultBlockState().setValue(TRELLIS, true));
        com.tranquoc.gardendelight.advancement.GDTriggers.awardNear(com.tranquoc.gardendelight.advancement.GDTriggers.VINE_CLIMB, level, pos, 24);
        return true;
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hitResult) {
        return !this.isMaxAge(state) && stack.is(Items.BONE_MEAL) ? InteractionResult.PASS : super.useItemOn(stack, state, level, pos, player, hand, hitResult);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hitResult) {
        if (!this.isMaxAge(state)) {
            return super.useWithoutItem(state, level, pos, player, hitResult);
        }
        if (level instanceof ServerLevel serverLevel) {
            Block.popResource(serverLevel, pos, new ItemStack(this.produce.get(), 1 + serverLevel.getRandom().nextInt(2)));
            serverLevel.playSound(null, pos, SoundEvents.SWEET_BERRY_BUSH_PICK_BERRIES, SoundSource.BLOCKS, 1.0F, 0.8F + serverLevel.getRandom().nextFloat() * 0.4F);
            serverLevel.setBlock(pos, state.setValue(this.getAgeProperty(), REGROW_AGE), 2);
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        BlockState below = level.getBlockState(pos.below());
        if (below.is(this)) {
            return level.getRawBrightness(pos, 0) >= 8 || level.canSeeSky(pos);
        }
        return !state.getValue(TRELLIS) && super.canSurvive(state, level, pos);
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
            if (state.getValue(TRELLIS)) {
                level.setBlockAndUpdate(pos, GDBlocks.BAMBOO_TRELLIS.defaultBlockState());
            }
        }
    }

    @Override
    public void playerDestroy(ServerLevel level, ServerPlayer player, BlockPos pos, BlockState state, @Nullable BlockEntity blockEntity, ItemStack destroyedWith) {
        super.playerDestroy(level, player, pos, state, blockEntity, destroyedWith);
        if (state.getValue(TRELLIS)) {
            level.setBlockAndUpdate(pos, GDBlocks.BAMBOO_TRELLIS.defaultBlockState());
        }
    }

    @Override
    public boolean isValidBonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source) {
        return !this.isMaxAge(state) || level.getBlockState(pos.above()).is(GDBlocks.BAMBOO_TRELLIS);
    }

    @Override
    public void performBonemeal(ServerLevel level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        int age = Math.min(this.getMaxAge(), this.getAge(state) + this.getBonemealAgeIncrease(level));
        level.setBlock(pos, state.setValue(this.getAgeProperty(), age), 2);
        if (age >= CLIMB_AGE) this.climb(level, pos);
    }
}
