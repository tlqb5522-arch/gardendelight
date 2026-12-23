package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.registry.GDItems;
import net.minecraft.core.BlockPos;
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
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.jspecify.annotations.Nullable;

/**
 * Nia phơi chè: rải tối đa 4 lá chè tươi, để ngoài trời nắng (thấy trời, ban ngày, không mưa).
 * Lá tươi phơi thành chè héo; chè héo phơi tiếp thành hồng trà (lá chè đen).
 * Lát khổ qua phơi thành khổ qua khô (pha trà khổ qua).
 * Nhấn chuột phải tay không để thu lại.
 */
public class TeaDryingTrayBlock extends Block {
    public enum Stage implements StringRepresentable {
        EMPTY, FRESH, WITHERED, BLACK, BITTER_MELON_FRESH, BITTER_MELON_DRIED;
        @Override public String getSerializedName() { return name().toLowerCase(java.util.Locale.ROOT); }
    }
    public static final EnumProperty<Stage> STAGE = EnumProperty.create("stage", Stage.class);
    public static final IntegerProperty LEAVES = IntegerProperty.create("leaves", 0, 4);
    private static final VoxelShape SHAPE = Block.box(0.0, 0.0, 0.0, 16.0, 2.0, 16.0);

    public TeaDryingTrayBlock(Properties properties) {
        super(properties);
        this.registerDefaultState(this.stateDefinition.any().setValue(STAGE, Stage.EMPTY).setValue(LEAVES, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(STAGE, LEAVES);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }

    private static @Nullable Stage stageOf(ItemStack stack) {
        if (stack.is(GDItems.TEA_LEAVES)) return Stage.FRESH;
        if (stack.is(GDItems.WITHERED_TEA_LEAVES)) return Stage.WITHERED;
        if (stack.is(GDItems.BITTER_MELON_SLICES)) return Stage.BITTER_MELON_FRESH;
        return null;
    }

    private static @Nullable Item itemOf(Stage stage) {
        return switch (stage) {
            case FRESH -> GDItems.TEA_LEAVES;
            case WITHERED -> GDItems.WITHERED_TEA_LEAVES;
            case BLACK -> GDItems.BLACK_TEA_LEAVES;
            case BITTER_MELON_FRESH -> GDItems.BITTER_MELON_SLICES;
            case BITTER_MELON_DRIED -> GDItems.DRIED_BITTER_MELON;
            case EMPTY -> null;
        };
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        Stage incoming = stageOf(stack);
        if (incoming == null) return InteractionResult.TRY_WITH_EMPTY_HAND;
        Stage stage = state.getValue(STAGE);
        int leaves = state.getValue(LEAVES);
        if (stage != Stage.EMPTY && (stage != incoming || leaves >= 4)) return InteractionResult.TRY_WITH_EMPTY_HAND;
        if (!level.isClientSide()) {
            level.setBlock(pos, state.setValue(STAGE, incoming).setValue(LEAVES, leaves + 1), 3);
            stack.consume(1, player);
            level.playSound(null, pos, SoundEvents.AZALEA_LEAVES.placeSound().orElseThrow().value(), SoundSource.BLOCKS, 0.8F, 1.0F);
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        Item item = itemOf(state.getValue(STAGE));
        if (item == null) return InteractionResult.PASS;
        if (!level.isClientSide()) {
            ItemStack out = new ItemStack(item, state.getValue(LEAVES));
            if (!player.getInventory().add(out)) Block.popResource(level, pos.above(), out);
            level.setBlock(pos, this.defaultBlockState(), 3);
            level.playSound(null, pos, SoundEvents.AZALEA_LEAVES.breakSound().orElseThrow().value(), SoundSource.BLOCKS, 0.8F, 1.0F);
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        Stage s = state.getValue(STAGE);
        return s == Stage.FRESH || s == Stage.WITHERED || s == Stage.BITTER_MELON_FRESH;
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        BlockPos above = pos.above();
        if (!level.canSeeSky(above) || !level.isBrightOutside() || level.isRainingAt(above)) return;
        if (random.nextInt(3) != 0) return;
        Stage now = state.getValue(STAGE);
        Stage next = now == Stage.FRESH ? Stage.WITHERED : now == Stage.BITTER_MELON_FRESH ? Stage.BITTER_MELON_DRIED : Stage.BLACK;
        level.setBlock(pos, state.setValue(STAGE, next), 3);
    }

    @Override
    protected void affectNeighborsAfterRemoval(BlockState state, ServerLevel level, BlockPos pos, boolean movedByPiston) {
        Item item = itemOf(state.getValue(STAGE));
        if (item != null) Block.popResource(level, pos, new ItemStack(item, state.getValue(LEAVES)));
        super.affectNeighborsAfterRemoval(state, level, pos, movedByPiston);
    }
}
