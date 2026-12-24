package com.tranquoc.gardendelight.compat;

import java.util.Map;
import net.fabricmc.fabric.api.item.v1.DefaultItemComponentEvents;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.item.component.Compostable;
import net.minecraft.world.level.storage.loot.providers.number.ints.ContextIntProvider;
import net.minecraft.world.level.storage.loot.providers.number.ints.ContextIntProviders;

// Món từ thực vật của Ocean's Delight ủ được trong Thùng ủ phân (bản chính thức không có).
// Món thịt cá giữ như vanilla, không ủ được. Không có Ocean's Delight thì không làm gì.
public final class OceansCompost {
    private static final Map<Identifier, ResourceKey<ContextIntProvider>> ITEMS = Map.of(
            Identifier.fromNamespaceAndPath("oceansdelight", "braised_sea_pickle"), ContextIntProviders.COMPOSTABLE_MEDIUM,
            Identifier.fromNamespaceAndPath("oceansdelight", "seagrass_salad"), ContextIntProviders.COMPOSTABLE_MEDIUM,
            Identifier.fromNamespaceAndPath("oceansdelight", "honey_fried_kelp"), ContextIntProviders.COMPOSTABLE_LOW_MEDIUM);

    private OceansCompost() {}

    public static void init() {
        DefaultItemComponentEvents.MODIFY.register(context -> context.modify(
                item -> ITEMS.containsKey(BuiltInRegistries.ITEM.getKey(item)),
                (builder, item) -> {
                    if (!builder.build().has(DataComponents.COMPOSTABLE)) {
                        builder.set(DataComponents.COMPOSTABLE, new Compostable(ITEMS.get(BuiltInRegistries.ITEM.getKey(item))));
                    }
                }));
    }
}
