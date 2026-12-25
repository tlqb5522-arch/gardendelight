package com.tranquoc.gardendelight.block;

import java.util.Locale;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.RandomSource;
import net.minecraft.util.StringRepresentable;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.EnumProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Tô trộn: cho 2–4 miếng quả đã thái, một phần muối và một phần tiêu đen hoặc ớt xay, tay không nhấn để hai thìa đảo cho thấm, rồi múc ra bằng bát.
 * Khom người tay không thì lấy nguyên liệu lại. Trạng thái khối chỉ để hiển thị, dữ liệu thật nằm ở {@link MixingBowlBlockEntity}.
 */
public class MixingBowlBlock extends Block implements EntityBlock {
    public enum Seasoning implements StringRepresentable {
        NONE, PEPPER, CHILI;

        @Override
        public String getSerializedName() {
            return name().toLowerCase(Locale.ROOT);
        }
    }

    public static final IntegerProperty FRUITS = IntegerProperty.create("fruits", 0, 4);
    public static final EnumProperty<Seasoning> SEASONING = EnumProperty.create("seasoning", Seasoning.class);
    public static final BooleanProperty MIXED = BooleanProperty.create("mixed");
    /** Hai thìa: 0 nghỉ, 1 thìa trái nhấc lên, 2 thìa phải nhấc lên, 3 không vẽ (cảnh Diegesis tự vẽ thìa riêng). */
    public static final IntegerProperty SPOONS = IntegerProperty.create("spoons", 0, 3);
    public static final int NO_SPOONS = 3;
    private static final VoxelShape SHAPE = Block.box(2, 0, 2, 14, 7, 14);

    public MixingBowlBlock(Properties properties) {
        super(properties);
        this.registerDefaultState(this.stateDefinition.any().setValue(FRUITS, 0).setValue(SEASONING, Seasoning.NONE).setValue(MIXED, false).setValue(SPOONS, 0));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FRUITS, SEASONING, MIXED, SPOONS);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }

    @Override
    protected void tick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (level.getBlockEntity(pos) instanceof MixingBowlBlockEntity bowl) bowl.moveSpoons();
    }

    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new MixingBowlBlockEntity(pos, state);
    }

    @Override
    protected InteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        if (!(level.getBlockEntity(pos) instanceof MixingBowlBlockEntity bowl)) return InteractionResult.PASS;
        if (stack.is(Items.BOWL) && bowl.isMixed()) {
            if (!level.isClientSide()) {
                stack.consume(1, player);
                give(player, bowl.serve());
            }
            return InteractionResult.SUCCESS;
        }
        if (bowl.slotFor(stack) >= 0) {
            if (!level.isClientSide()) bowl.add(stack.consumeAndReturn(1, player));
            return InteractionResult.SUCCESS;
        }
        if (stack.is(MixingBowlBlockEntity.WHOLE_FRUITS)) {
            if (!level.isClientSide()) player.sendOverlayMessage(Component.translatable("message.gardendelight.mixing_bowl.slice"));
            return InteractionResult.CONSUME;
        }
        // Có nguyên liệu mà tô đã đầy: đừng để rơi xuống lần nhấn tay không
        return MixingBowlBlockEntity.isFruit(stack) || MixingBowlBlockEntity.isSalt(stack) || MixingBowlBlockEntity.isSpice(stack) ? InteractionResult.CONSUME : super.useItemOn(stack, state, level, pos, player, hand, hit);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!(level.getBlockEntity(pos) instanceof MixingBowlBlockEntity bowl)) return InteractionResult.PASS;
        if (player.isSecondaryUseActive()) {
            if (bowl.isEmpty()) return InteractionResult.PASS;
            if (!level.isClientSide()) give(player, bowl.takeLast());
            return InteractionResult.SUCCESS;
        }
        if (!bowl.isReady()) {
            if (!level.isClientSide()) {
                player.sendOverlayMessage(Component.translatable(bowl.isMixed() ? "message.gardendelight.mixing_bowl.serve" : "message.gardendelight.mixing_bowl.need"));
            }
            return InteractionResult.SUCCESS;
        }
        if (!level.isClientSide()) bowl.mix();
        return InteractionResult.SUCCESS;
    }

    private static void give(Player player, ItemStack stack) {
        if (!stack.isEmpty() && !player.getInventory().add(stack)) player.drop(stack, false, net.minecraft.util.Prediction.SERVER_ONLY);
    }
}
