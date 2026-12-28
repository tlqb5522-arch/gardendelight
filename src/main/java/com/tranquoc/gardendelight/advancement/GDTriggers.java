package com.tranquoc.gardendelight.advancement;

import com.tranquoc.gardendelight.GardenDelight;
import com.tranquoc.gardendelight.registry.GDItems;
import java.util.List;
import net.minecraft.advancements.triggers.PlayerTrigger;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.stats.Stats;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.Level;

/** Điều kiện thành tựu riêng của Garden Delight (gardendelight:<tên>). */
public final class GDTriggers {
    public static final PlayerTrigger HERB_HARVEST = register("herb_harvest");
    public static final PlayerTrigger SPINACH_SPREAD = register("spinach_spread");
    public static final PlayerTrigger VINE_CLIMB = register("vine_climb");
    public static final PlayerTrigger LEAF_FRUIT = register("leaf_fruit");
    public static final PlayerTrigger LOTUS_ROOT = register("lotus_root");
    public static final PlayerTrigger TEA_BREWED = register("tea_brewed");
    public static final PlayerTrigger PLANTED_FIVE = register("planted_five");
    public static final PlayerTrigger TASTE_TEN = register("taste_ten");
    public static final PlayerTrigger TASTE_ALL = register("taste_all");

    private GDTriggers() {}

    private static PlayerTrigger register(String name) {
        return Registry.register(BuiltInRegistries.TRIGGER_TYPES, GardenDelight.id(name), new PlayerTrigger());
    }

    public static void init() {}

    public static void award(PlayerTrigger trigger, Player player) {
        if (player instanceof ServerPlayer sp) trigger.trigger(sp);
    }

    /** Cho người chơi ở gần một sự việc tự xảy ra (cây lan, dây leo, ấm trà pha xong). */
    public static void awardNear(PlayerTrigger trigger, Level level, BlockPos pos, double radius) {
        if (!(level instanceof ServerLevel serverLevel)) return;
        for (ServerPlayer p : serverLevel.players()) {
            if (p.distanceToSqr(pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5) <= radius * radius) trigger.trigger(p);
        }
    }

    private static List<Item> planting() {
        return List.of(GDItems.CASSAVA, GDItems.KALE_SEEDS, GDItems.STRAWBERRY_SEEDS, GDItems.WATER_SPINACH_SEEDS,
                GDItems.TARO, GDItems.MUNG_BEANS, GDItems.BANANA_SHOOT, GDItems.CORIANDER_SEEDS, GDItems.GREEN_ONION, GDItems.WATER_CELERY,
                GDItems.MUSTARD_SEEDS, GDItems.PERILLA_SEEDS, GDItems.VIETNAMESE_CORIANDER, GDItems.MINT, GDItems.SESAME_SEEDS,
                GDItems.CULANTRO_SEEDS, GDItems.LUFFA_SEEDS, GDItems.BITTER_MELON_SEEDS, GDItems.BOTTLE_GOURD_SEEDS, GDItems.YARDLONG_BEAN_SEEDS, GDItems.PURPLE_SUGARCANE,
                GDItems.TEA_SEEDS, GDItems.DRAGON_FRUIT_CUTTING, GDItems.LOTUS_SEEDS, GDItems.LONGAN_SAPLING,
                GDItems.TANGERINE_SAPLING, GDItems.POMELO_SAPLING, GDItems.JACKFRUIT_SAPLING,
                GDItems.GUAVA_SAPLING, GDItems.FRESH_PEPPERCORNS, GDItems.TURMERIC, GDItems.LOLOT_LEAF, GDItems.WHITE_RADISH_SEEDS,
                GDItems.POMEGRANATE_SAPLING, GDItems.LINGZHI, GDItems.SICHUAN_PEPPERCORNS,
                GDItems.STARFRUIT_SAPLING, GDItems.EPIPHYLLUM_CUTTING, GDItems.TREMELLA);
    }

    public static List<Item> dishes() {
        return List.of(GDItems.KALE_SALAD, GDItems.STIR_FRIED_WATER_SPINACH, GDItems.TARO_SOUP, GDItems.STICKY_RICE_WITH_MUNG_BEANS,
                GDItems.RADISH_PORK_SOUP, GDItems.RADISH_BEEF_STEW, GDItems.MUSTARD_GREENS_SOUP, GDItems.BEEF_PHO, GDItems.CHICKEN_HERB_SALAD, GDItems.STIR_FRIED_WATER_CELERY,
                GDItems.CANH_CHUA, GDItems.LUFFA_SOUP, GDItems.BITTER_MELON_SOUP, GDItems.BOTTLE_GOURD_SOUP, GDItems.STIR_FRIED_BOTTLE_GOURD, GDItems.STIR_FRIED_YARDLONG_BEANS,
                GDItems.KALE_CHIPS, GDItems.BOILED_CASSAVA, GDItems.FRESH_SPRING_ROLLS, GDItems.GREEN_ONION_OMELETTE,
                GDItems.CASSAVA_CAKE, GDItems.MUNG_BEAN_CAKE, GDItems.FRIED_BANANA, GDItems.BANANA_CHE, GDItems.MUNG_BEAN_CHE, GDItems.STRAWBERRY_JAM,
                GDItems.SESAME_CANDY, GDItems.FRUIT_SMOOTHIE, GDItems.PINEAPPLE_JUICE, GDItems.SUGARCANE_JUICE, GDItems.GREEN_TEA, GDItems.ICED_TEA,
                GDItems.CUP_OF_GREEN_TEA, GDItems.CUP_OF_OOLONG_TEA, GDItems.CUP_OF_BLACK_TEA, GDItems.CUP_OF_LOTUS_TEA, GDItems.CUP_OF_BITTER_MELON_TEA, GDItems.DRAGON_FRUIT_SMOOTHIE,
                GDItems.ORANGE_JUICE, GDItems.DRIED_LYCHEE, GDItems.DRIED_JACKFRUIT, GDItems.LONGAN_SWEET_SOUP, GDItems.POMELO_SALAD,
                GDItems.LOTUS_SEED_SWEET_SOUP, GDItems.STIR_FRIED_LOTUS_ROOT, GDItems.LOTUS_LEAF_RICE,
                GDItems.GUAVA_WITH_PEPPER_SALT, GDItems.DRIED_GUAVA, GDItems.GUAVA_TART, GDItems.GUAVA_POPSICLE, GDItems.GUAVA_JAM, GDItems.GUAVA_JUICE, GDItems.GUAVA_SMOOTHIE, GDItems.GUAVA_SALAD, GDItems.GUAVA_GLAZED_CHICKEN, GDItems.BLACK_PEPPER_BEEF, GDItems.BRAISED_PEPPER_FISH, GDItems.TURMERIC_CHICKEN_CURRY, GDItems.BANH_XEO, GDItems.GOLDEN_MILK, GDItems.BEEF_IN_LOLOT, GDItems.LOLOT_SOUP, GDItems.LOLOT_OMELETTE, GDItems.GUAVA_LEAF_TEA,
                GDItems.POMEGRANATE_JUICE, GDItems.POMEGRANATE_JAM, GDItems.POMEGRANATE_CHE, GDItems.POMEGRANATE_SALAD, GDItems.POMEGRANATE_GLAZED_PORK, GDItems.LINGZHI_CHICKEN_SOUP, GDItems.DAN_DAN_NOODLES, GDItems.SICHUAN_CHICKEN, GDItems.SICHUAN_HOTPOT, GDItems.SICHUAN_SKEWER, GDItems.LINGZHI_TEA,
                GDItems.STARFRUIT_JUICE, GDItems.STARFRUIT_JAM, GDItems.STARFRUIT_FISH_SOUP, GDItems.STARFRUIT_BEEF, GDItems.EPIPHYLLUM_TEA, GDItems.EPIPHYLLUM_SOUP, GDItems.EPIPHYLLUM_EGGS, GDItems.TREMELLA_CHE, GDItems.TREMELLA_CHICKEN_SOUP, GDItems.TREMELLA_SALAD, GDItems.STARLIGHT_CHE,
                GDItems.GREEN_FRUIT_WITH_PEPPER_SALT, GDItems.GREEN_FRUIT_WITH_CHILI_SALT, GDItems.PEPPER_SHAKEN_FRUIT, GDItems.CHILI_SHAKEN_FRUIT, GDItems.GREEN_FRUIT_SALAD, GDItems.YOUNG_JACKFRUIT_SALAD);
    }

    private static int ticks;

    /** Mỗi 5 giây đếm thống kê "đã dùng" để chấm các thành tựu đếm số loại (trồng 5 loại, ăn 10 món, ăn mọi món). */
    public static void onServerTick(MinecraftServer server) {
        if (++ticks % 100 != 0) return;
        List<Item> plants = planting();
        List<Item> dishes = dishes();
        for (ServerPlayer p : server.getPlayerList().getPlayers()) {
            var stats = p.getStats();
            int planted = 0;
            for (Item i : plants) if (stats.getValue(Stats.ITEM_USED.get(i)) > 0) planted++;
            if (planted >= 5) PLANTED_FIVE.trigger(p);
            int eaten = 0;
            for (Item i : dishes) if (stats.getValue(Stats.ITEM_USED.get(i)) > 0) eaten++;
            if (eaten >= 10) TASTE_TEN.trigger(p);
            if (eaten >= dishes.size()) TASTE_ALL.trigger(p);
        }
    }
}
