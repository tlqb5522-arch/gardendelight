package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.advancement.GDTriggers;
import com.tranquoc.gardendelight.registry.GDItems;
import java.util.function.Supplier;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.BlockTags;
import net.minecraft.tags.TagKey;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.BonemealSource;
import net.minecraft.world.level.block.BonemealableBlock;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.jspecify.annotations.Nullable;

/**
 * Quả mọc thành khối: treo dưới tán lá (nhãn, quýt, bưởi, ổi, lựu) hoặc bám thân cây (mít).
 * age: 0 quả non, 1 quả xanh, 2 chín. Quả chín: nhấn chuột phải để hái (hoặc phá khối).
 * Vài loại hái được lúc còn xanh: cầm dao nhấn vào quả xanh (hoặc phá khối).
 * Quả treo dưới tán để lâu thì tự rụng, mỗi quả rụng có 30% bị hỏng.
 */
public class HangingFruitBlock extends Block implements BonemealableBlock {
    public static final IntegerProperty AGE = BlockStateProperties.AGE_2;
    private static final TagKey<Item> KNIVES = TagKey.create(Registries.ITEM, Identifier.fromNamespaceAndPath("c", "tools/knife"));
    private final Supplier<ItemLike> fruit;
    private final @Nullable Supplier<ItemLike> greenFruit;
    private final FruitLeavesBlock.Hang hang;
    private static final float ROT_CHANCE = 0.3F;
    private final int minCount;
    private final int maxCount;
    private final VoxelShape[] shapes;

    public HangingFruitBlock(Supplier<ItemLike> fruit, @Nullable Supplier<ItemLike> greenFruit, FruitLeavesBlock.Hang hang, int minCount, int maxCount, Properties properties) {
        super(properties);
        this.fruit = fruit;
        this.greenFruit = greenFruit;
        this.hang = hang;
        this.minCount = minCount;
        this.maxCount = maxCount;
        this.shapes = hang == FruitLeavesBlock.Hang.BELOW
                ? new VoxelShape[]{Block.box(6, 10, 6, 10, 16, 10), Block.box(5, 7, 5, 11, 16, 11), Block.box(4, 5, 4, 12, 16, 12)}
                : new VoxelShape[]{Block.box(5, 6, 5, 11, 13, 11), Block.box(4, 3, 4, 12, 14, 12), Block.box(3, 1, 3, 13, 15, 13)};
        this.registerDefaultState(this.stateDefinition.any().setValue(AGE, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(AGE);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return this.shapes[state.getValue(AGE)];
    }

    @Override
    protected boolean canSurvive(BlockState state, LevelReader level, BlockPos pos) {
        if (this.hang == FruitLeavesBlock.Hang.BELOW) {
            return level.getBlockState(pos.above()).is(BlockTags.LEAVES);
        }
        if (level.getBlockState(pos.above()).is(BlockTags.LOGS)) return true;
        for (Direction d : Direction.Plane.HORIZONTAL) {
            if (level.getBlockState(pos.relative(d)).is(BlockTags.LOGS)) return true;
        }
        return false;
    }

    @Override
    protected BlockState updateShape(BlockState state, LevelReader level, ScheduledTickAccess ticks, BlockPos pos, Direction direction,
                                     BlockPos neighborPos, BlockState neighborState, RandomSource random) {
        return state.canSurvive(level, pos) ? state : Blocks.AIR.defaultBlockState();
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return state.getValue(AGE) < 2 || this.hang == FruitLeavesBlock.Hang.BELOW;
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (state.getValue(AGE) < 2) {
            if (random.nextInt(5) == 0) level.setBlock(pos, state.setValue(AGE, state.getValue(AGE) + 1), 2);
        } else if (random.nextInt(8) == 0) {
            this.fall(level, pos, random);
        }
    }

    private void fall(ServerLevel level, BlockPos pos, RandomSource random) {
        level.destroyBlock(pos, false);
        for (int i = this.count(random); i > 0; i--) {
            Block.popResource(level, pos, random.nextFloat() < ROT_CHANCE ? GDItems.rotten(this.fruit.get()) : new ItemStack(this.fruit.get()));
        }
    }

    private int count(RandomSource random) {
        return this.minCount + random.nextInt(this.maxCount - this.minCount + 1);
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        if (this.greenFruit == null || state.getValue(AGE) != 1 || !stack.is(KNIVES)) return super.useItemOn(stack, state, level, pos, player, hand, hit);
        if (level instanceof ServerLevel serverLevel) {
            Block.popResource(serverLevel, pos, new ItemStack(this.greenFruit.get(), this.count(serverLevel.getRandom())));
            serverLevel.playSound(null, pos, SoundEvents.SWEET_BERRY_BUSH_PICK_BERRIES, SoundSource.BLOCKS, 1.0F, 1.1F);
            serverLevel.removeBlock(pos, false);
            stack.hurtAndBreak(1, player, hand.asEquipmentSlot());
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (state.getValue(AGE) < 2) return InteractionResult.PASS;
        if (level instanceof ServerLevel serverLevel) {
            Block.popResource(serverLevel, pos, new ItemStack(this.fruit.get(), this.count(serverLevel.getRandom())));
            serverLevel.playSound(null, pos, SoundEvents.SWEET_BERRY_BUSH_PICK_BERRIES, SoundSource.BLOCKS, 1.0F, 0.7F);
            serverLevel.removeBlock(pos, false);
            if (this.hang == FruitLeavesBlock.Hang.BELOW) GDTriggers.award(GDTriggers.LEAF_FRUIT, player);
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    public boolean isValidBonemealTarget(LevelReader level, BlockPos pos, BlockState state, BonemealSource source) {
        return state.getValue(AGE) < 2;
    }

    @Override
    public boolean isBonemealSuccess(Level level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        return true;
    }

    @Override
    public void performBonemeal(ServerLevel level, RandomSource random, BlockPos pos, BlockState state, BonemealSource source) {
        level.setBlock(pos, state.setValue(AGE, state.getValue(AGE) + 1), 2);
    }
}
