package com.tranquoc.gardendelight.compat.diegesis;

import com.pockyl.diegesis.api.Diegesis;
import com.pockyl.diegesis.api.state.SlotRules;
import com.pockyl.diegesis.api.state.SlotStorage;
import com.pockyl.diegesis.api.state.StationSchema;
import com.pockyl.diegesis.api.station.StationContext;
import com.pockyl.diegesis.api.station.StationLogic;
import com.pockyl.diegesis.api.station.StationType;
import com.tranquoc.gardendelight.GardenDelight;
import com.tranquoc.gardendelight.block.MixingBowlBlockEntity;
import com.tranquoc.gardendelight.registry.GDBlocks;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.world.Container;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;

/**
 * Tô trộn kiểu Hands-on Delight, dựng trên Diegesis: camera lại gần, thả quả và muối vào tô, cầm tô lắc qua lắc lại, rồi nhấn món để múc.
 * Chỉ được gọi khi có cài Diegesis (xem GardenDelight). Lắc và nấu dùng chung mã với {@link MixingBowlBlockEntity}.
 */
public final class MixingBowlStation {
    public static final String FRUITS = "fruits";
    public static final String SEASONING = "seasoning";
    public static final String DISH = "dish";
    public static final String ACTION_SHAKE = "shake";

    public static final StationType TYPE = Diegesis.station(GardenDelight.id("mixing_bowl"))
            .block(() -> GDBlocks.MIXING_BOWL)
            .schema(StationSchema.builder()
                    .slots(FRUITS, MixingBowlBlockEntity.FRUIT_SLOTS, SlotRules.DEFAULT.maxStack(1).kept().accepts(MixingBowlBlockEntity::isFruit))
                    .slots(SEASONING, 1, SlotRules.DEFAULT.maxStack(1).kept().accepts(MixingBowlBlockEntity::isSeasoning))
                    .output(DISH)
                    .build())
            .logic(Logic::new)
            .hidesBlock()
            .build();

    private MixingBowlStation() {
    }

    public static void init() {
        Diegesis.register(TYPE);
    }

    private static final class Logic implements StationLogic {
        private Logic(StationContext station) {
            if (station.blockEntity() instanceof MixingBowlBlockEntity bowl) {
                station.state().bindSlots(FRUITS, storage(bowl, 0, MixingBowlBlockEntity.FRUIT_SLOTS));
                station.state().bindSlots(SEASONING, storage(bowl, MixingBowlBlockEntity.SEASONING_SLOT, 1));
            }
        }

        /** Như SlotStorage.of nhưng hỏi thêm tô có nhận không (tô đang có món thì không). */
        private static SlotStorage storage(MixingBowlBlockEntity bowl, int start, int count) {
            SlotStorage plain = SlotStorage.of((Container) bowl, start, count);
            return new SlotStorage() {
                @Override
                public int size() {
                    return plain.size();
                }

                @Override
                public ItemStack get(int index) {
                    return plain.get(index);
                }

                @Override
                public void set(int index, ItemStack stack) {
                    plain.set(index, stack);
                }

                @Override
                public boolean mayPlace(int index, ItemStack stack) {
                    return bowl.canPlaceItem(start + index, stack);
                }

                @Override
                public int limit(int index, ItemStack stack) {
                    return 1;
                }
            };
        }

        @Override
        public void updateOutputs(StationContext station) {
            if (station.blockEntity() instanceof MixingBowlBlockEntity bowl) station.state().setOutput(DISH, bowl.dish().copy());
        }

        @Override
        public ItemStack takeOutput(StationContext station, Player player, String output) {
            if (!(station.blockEntity() instanceof MixingBowlBlockEntity bowl) || !bowl.isMixed()) return ItemStack.EMPTY;
            if (!player.getAbilities().instabuild && !takeBowl(player.getInventory())) {
                player.sendOverlayMessage(Component.translatable("message.gardendelight.mixing_bowl.serve"));
                return ItemStack.EMPTY;
            }
            return bowl.serve();
        }

        private static boolean takeBowl(Inventory inventory) {
            for (int i = 0; i < inventory.getContainerSize(); i++) {
                if (inventory.getItem(i).is(Items.BOWL)) {
                    inventory.removeItem(i, 1);
                    return true;
                }
            }
            return false;
        }

        @Override
        public void onCustomAction(StationContext station, Player player, String action, CompoundTag data) {
            if (!ACTION_SHAKE.equals(action) || !(station.blockEntity() instanceof MixingBowlBlockEntity bowl)) return;
            if (bowl.shake()) {
                this.updateOutputs(station);
            } else if (!bowl.isReady()) {
                player.sendOverlayMessage(Component.translatable(bowl.isMixed() ? "message.gardendelight.mixing_bowl.serve" : "message.gardendelight.mixing_bowl.need"));
            }
        }
    }
}
