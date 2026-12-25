package com.tranquoc.gardendelight.block;

import com.tranquoc.gardendelight.GardenDelight;
import com.tranquoc.gardendelight.registry.GDBlocks;
import com.tranquoc.gardendelight.registry.GDFoods;
import com.tranquoc.gardendelight.registry.GDItems;
import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Set;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.NonNullList;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.particles.ItemParticleOption;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.TagKey;
import net.minecraft.world.Container;
import net.minecraft.world.ContainerHelper;
import net.minecraft.world.Containers;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.ItemLore;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.storage.ValueInput;
import net.minecraft.world.level.storage.ValueOutput;

/** Ruột tô trộn: ô 0–3 là quả đã thái, ô 4 là muối, ô 5 là tiêu đen hoặc ớt xay; trộn đủ thì đổi hết thành món, cứ hai miếng được một phần. */
public class MixingBowlBlockEntity extends BlockEntity implements Container {
    public static final int FRUIT_SLOTS = 4;
    public static final int SALT_SLOT = 4;
    public static final int SPICE_SLOT = 5;
    public static final int MIXES = 6;
    public static final TagKey<Item> FRUITS = tag("shaken_fruits");
    /** Quả còn nguyên, phải thái trước khi cho vào tô. */
    public static final TagKey<Item> WHOLE_FRUITS = tag("green_fruits");
    private static final TagKey<Item> SALT = tag("salt");
    private static final TagKey<Item> CHILI_POWDER = tag("chili_powder");
    /** Không có mod nào cho muối thì dùng tảo bẹ khô, như công thức muối tiêu. */
    private static final boolean KELP_SALT = !FabricLoader.getInstance().isModLoaded("expandeddelight") && !FabricLoader.getInstance().isModLoaded("culturaldelights");
    private final NonNullList<ItemStack> items = NonNullList.withSize(FRUIT_SLOTS + 2, ItemStack.EMPTY);
    private ItemStack dish = ItemStack.EMPTY;
    private int mixes;
    private long lastMix;
    /** Số nhịp thìa còn phải đảo (không lưu: tải lại thế giới thì thìa nằm yên). */
    private int spoonBeats;

    public MixingBowlBlockEntity(BlockPos pos, BlockState state) {
        super(GDBlocks.MIXING_BOWL_ENTITY, pos, state);
    }

    public static boolean isFruit(ItemStack stack) {
        return stack.is(FRUITS);
    }

    private static TagKey<Item> tag(String name) {
        return TagKey.create(Registries.ITEM, GardenDelight.id(name));
    }

    public static boolean isSalt(ItemStack stack) {
        return stack.is(SALT) || KELP_SALT && stack.is(Items.DRIED_KELP);
    }

    public static boolean isSpice(ItemStack stack) {
        return stack.is(GDItems.BLACK_PEPPER) || isChili(stack);
    }

    private static boolean isChili(ItemStack stack) {
        return stack.is(CHILI_POWDER);
    }

    /** Món đã trộn xong đang nằm trong tô (rỗng nếu chưa). */
    public ItemStack dish() {
        return this.dish;
    }

    public boolean isMixed() {
        return !this.dish.isEmpty();
    }

    /** Có ít nhất hai miếng quả, muối, và tiêu đen hoặc ớt xay. */
    public boolean isReady() {
        return !this.isMixed() && this.fruitCount() >= 2 && !this.items.get(SALT_SLOT).isEmpty() && !this.items.get(SPICE_SLOT).isEmpty();
    }

    private int fruitCount() {
        int count = 0;
        for (int i = 0; i < FRUIT_SLOTS; i++) if (!this.items.get(i).isEmpty()) count++;
        return count;
    }

    /** Ô trống nhận được món này, -1 nếu không nhận. */
    public int slotFor(ItemStack stack) {
        for (int i = 0; i < this.items.size(); i++) if (this.items.get(i).isEmpty() && this.canPlaceItem(i, stack)) return i;
        return -1;
    }

    public void add(ItemStack one) {
        int slot = this.slotFor(one);
        if (slot < 0 || this.level == null) return;
        this.setItem(slot, one);
        this.level.playSound(null, this.worldPosition, SoundEvents.ITEM_FRAME_ADD_ITEM, SoundSource.BLOCKS, 0.6F, 1.2F);
    }

    public ItemStack takeLast() {
        for (int i = this.items.size() - 1; i >= 0; i--) if (!this.items.get(i).isEmpty()) return this.removeItemNoUpdate(i);
        return ItemStack.EMPTY;
    }

    /** Đảo một lượt. Trả về false nếu chưa trộn được (thiếu nguyên liệu, nhấn quá nhanh). */
    public boolean mix() {
        if (!(this.level instanceof ServerLevel server) || !this.isReady() || server.getGameTime() - this.lastMix < 4) return false;
        this.lastMix = server.getGameTime();
        this.mixes++;
        double x = this.worldPosition.getX() + 0.5, y = this.worldPosition.getY() + 0.5, z = this.worldPosition.getZ() + 0.5;
        for (ItemStack stack : this.items) {
            if (!stack.isEmpty()) server.sendParticles(new ItemParticleOption(ParticleTypes.ITEM, stack.getItem()), x, y, z, 2, 0.15, 0.05, 0.15, 0.04);
        }
        server.playSound(null, this.worldPosition, SoundEvents.COMPOSTER_FILL, SoundSource.BLOCKS, 0.7F, 1.0F + this.mixes * 0.08F);
        if (this.mixes >= MIXES) {
            this.dish = this.cook();
            this.items.clear();
            this.mixes = 0;
            server.playSound(null, this.worldPosition, SoundEvents.COMPOSTER_READY, SoundSource.BLOCKS, 0.8F, 1.2F);
        }
        this.setChanged();
        boolean still = this.spoonBeats == 0;
        this.spoonBeats = Math.min(6, this.spoonBeats + 4);
        if (still) this.moveSpoons();
        return true;
    }

    /** Hai thìa thay nhau nhấc lên, ba tick một nhịp; hết nhịp thì cùng hạ xuống. */
    void moveSpoons() {
        if (!(this.level instanceof ServerLevel server)) return;
        BlockState state = this.getBlockState();
        boolean go = this.spoonBeats > 0;
        server.setBlock(this.worldPosition, state.setValue(MixingBowlBlock.SPOONS, !go ? 0 : state.getValue(MixingBowlBlock.SPOONS) == 1 ? 2 : 1), 2);
        if (go) {
            this.spoonBeats--;
            server.scheduleTick(this.worldPosition, GDBlocks.MIXING_BOWL, 3);
        }
    }

    private ItemStack cook() {
        Set<Item> kinds = new LinkedHashSet<>();
        for (int i = 0; i < FRUIT_SLOTS; i++) if (!this.items.get(i).isEmpty()) kinds.add(this.items.get(i).getItem());
        boolean chili = isChili(this.items.get(SPICE_SLOT));
        ItemStack result = new ItemStack(chili ? GDItems.CHILI_SHAKEN_FRUIT : GDItems.PEPPER_SHAKEN_FRUIT, (this.fruitCount() + 1) / 2);
        result.set(DataComponents.CONSUMABLE, GDFoods.shakenFruit(chili, kinds.size()));
        List<Component> lore = new ArrayList<>();
        for (Item kind : kinds) {
            lore.add(new ItemStack(kind).getHoverName().copy().withStyle(style -> style.withItalic(false).withColor(ChatFormatting.GRAY)));
        }
        result.set(DataComponents.LORE, new ItemLore(lore));
        return result;
    }

    /** Múc ra một phần (đã trừ bát ở nơi gọi). */
    public ItemStack serve() {
        ItemStack one = this.dish.split(1);
        if (this.level != null) this.level.playSound(null, this.worldPosition, SoundEvents.ITEM_FRAME_REMOVE_ITEM, SoundSource.BLOCKS, 0.7F, 1.0F);
        this.setChanged();
        return one;
    }

    @Override
    public void setChanged() {
        super.setChanged();
        if (!(this.level instanceof ServerLevel server) || this.isRemoved()) return;
        BlockState state = this.getBlockState();
        if (!state.is(GDBlocks.MIXING_BOWL)) return;
        ItemStack spice = this.items.get(SPICE_SLOT);
        boolean chili = isChili(spice) || this.dish.is(GDItems.CHILI_SHAKEN_FRUIT);
        boolean pepper = spice.is(GDItems.BLACK_PEPPER) || this.dish.is(GDItems.PEPPER_SHAKEN_FRUIT);
        BlockState shown = state.setValue(MixingBowlBlock.MIXED, this.isMixed())
                .setValue(MixingBowlBlock.FRUITS, this.isMixed() ? Math.min(4, this.dish.getCount() * 2) : this.fruitCount())
                .setValue(MixingBowlBlock.SEASONING, chili ? MixingBowlBlock.Seasoning.CHILI : pepper ? MixingBowlBlock.Seasoning.PEPPER : MixingBowlBlock.Seasoning.NONE);
        if (shown != state) server.setBlock(this.worldPosition, shown, 3);
    }

    @Override
    protected void loadAdditional(ValueInput input) {
        super.loadAdditional(input);
        this.items.clear();
        ContainerHelper.loadAllItems(input, this.items);
        this.dish = input.read("Dish", ItemStack.CODEC).orElse(ItemStack.EMPTY);
        this.mixes = input.getIntOr("Mixes", 0);
    }

    @Override
    protected void saveAdditional(ValueOutput output) {
        super.saveAdditional(output);
        ContainerHelper.saveAllItems(output, this.items, true);
        if (!this.dish.isEmpty()) output.store("Dish", ItemStack.CODEC, this.dish);
        output.putInt("Mixes", this.mixes);
    }

    /** Phá tô thì rơi nguyên liệu; món đã trộn rơi ra kèm bát như vật phẩm món. */
    @Override
    public void preRemoveSideEffects(BlockPos pos, BlockState state) {
        if (this.level != null) {
            Containers.dropContents(this.level, pos, this.items);
            if (!this.dish.isEmpty()) Containers.dropItemStack(this.level, pos.getX(), pos.getY(), pos.getZ(), this.dish);
        }
    }

    @Override
    public int getContainerSize() {
        return this.items.size();
    }

    @Override
    public boolean isEmpty() {
        return this.items.stream().allMatch(ItemStack::isEmpty);
    }

    @Override
    public ItemStack getItem(int slot) {
        return this.items.get(slot);
    }

    @Override
    public ItemStack removeItem(int slot, int count) {
        ItemStack taken = ContainerHelper.removeItem(this.items, slot, count);
        this.contentsChanged();
        return taken;
    }

    @Override
    public ItemStack removeItemNoUpdate(int slot) {
        ItemStack taken = ContainerHelper.takeItem(this.items, slot);
        this.contentsChanged();
        return taken;
    }

    @Override
    public void setItem(int slot, ItemStack stack) {
        this.items.set(slot, stack);
        this.contentsChanged();
    }

    private void contentsChanged() {
        this.mixes = 0;
        this.setChanged();
    }

    @Override
    public int getMaxStackSize() {
        return 1;
    }

    @Override
    public boolean canPlaceItem(int slot, ItemStack stack) {
        return !this.isMixed() && switch (slot) {
            case SALT_SLOT -> isSalt(stack);
            case SPICE_SLOT -> isSpice(stack);
            default -> isFruit(stack);
        };
    }

    @Override
    public boolean canTakeItem(Container into, int slot, ItemStack stack) {
        return false;
    }

    @Override
    public boolean stillValid(Player player) {
        return Container.stillValidBlockEntity(this, player);
    }

    @Override
    public void clearContent() {
        this.items.clear();
        this.contentsChanged();
    }
}
