package com.tranquoc.gardendelight.registry;

import com.tranquoc.gardendelight.GardenDelight;
import java.util.ArrayList;
import java.util.List;
import java.util.function.Function;
import net.minecraft.ChatFormatting;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.food.VillagerFood;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.PlaceOnWaterBlockItem;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.Consumable;
import net.minecraft.world.item.component.Consumables;
import net.minecraft.world.item.component.ItemLore;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.storage.loot.providers.number.ints.ContextIntProviders;
import vectorwing.farmersdelight.common.FoodValues;
import vectorwing.farmersdelight.common.item.ConsumableItem;
import com.tranquoc.gardendelight.block.TeapotBlock;
import com.tranquoc.gardendelight.item.PlaceableCupItem;

public final class GDItems {
    private GDItems() {
    }

    // Thứ tự trong tab sáng tạo
    public static final List<Item> ALL = new ArrayList<>();

    // Cây dại
    public static final Item WILD_CASSAVA = blockItem(GDBlocks.WILD_CASSAVA, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_KALE = blockItem(GDBlocks.WILD_KALE, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_STRAWBERRIES = blockItem(GDBlocks.WILD_STRAWBERRIES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_BANANA = blockItem(GDBlocks.WILD_BANANA, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_WATER_SPINACH = blockItem(GDBlocks.WILD_WATER_SPINACH, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_TARO = blockItem(GDBlocks.WILD_TARO, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_MUNG_BEANS = blockItem(GDBlocks.WILD_MUNG_BEANS, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_CORIANDER = blockItem(GDBlocks.WILD_CORIANDER, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_GREEN_ONION = blockItem(GDBlocks.WILD_GREEN_ONION, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_WATER_CELERY = blockItem(GDBlocks.WILD_WATER_CELERY, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_MUSTARD_GREENS = blockItem(GDBlocks.WILD_MUSTARD_GREENS, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_PERILLA = blockItem(GDBlocks.WILD_PERILLA, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_VIETNAMESE_CORIANDER = blockItem(GDBlocks.WILD_VIETNAMESE_CORIANDER, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_MINT = blockItem(GDBlocks.WILD_MINT, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_CULANTRO = blockItem(GDBlocks.WILD_CULANTRO, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_LUFFA = blockItem(GDBlocks.WILD_LUFFA, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_BITTER_MELON = blockItem(GDBlocks.WILD_BITTER_MELON, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_BOTTLE_GOURD = blockItem(GDBlocks.WILD_BOTTLE_GOURD, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_YARDLONG_BEANS = blockItem(GDBlocks.WILD_YARDLONG_BEANS, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_PURPLE_SUGARCANE = blockItem(GDBlocks.WILD_PURPLE_SUGARCANE, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_TEA = blockItem(GDBlocks.WILD_TEA, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_DRAGON_FRUIT = blockItem(GDBlocks.WILD_DRAGON_FRUIT, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WILD_SESAME = blockItem(GDBlocks.WILD_SESAME, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));

    // Thùng và bao
    public static final Item CASSAVA_CRATE = blockItem(GDBlocks.CASSAVA_CRATE, new Item.Properties());
    public static final Item KALE_CRATE = blockItem(GDBlocks.KALE_CRATE, new Item.Properties());
    public static final Item STRAWBERRY_CRATE = blockItem(GDBlocks.STRAWBERRY_CRATE, new Item.Properties());
    public static final Item BANANA_CRATE = blockItem(GDBlocks.BANANA_CRATE, new Item.Properties());
    public static final Item TARO_CRATE = blockItem(GDBlocks.TARO_CRATE, new Item.Properties());
    public static final Item MUNG_BEAN_BAG = blockItem(GDBlocks.MUNG_BEAN_BAG, new Item.Properties());
    public static final Item GREEN_ONION_CRATE = blockItem(GDBlocks.GREEN_ONION_CRATE, new Item.Properties());
    public static final Item MUSTARD_GREENS_CRATE = blockItem(GDBlocks.MUSTARD_GREENS_CRATE, new Item.Properties());
    public static final Item WATER_CELERY_CRATE = blockItem(GDBlocks.WATER_CELERY_CRATE, new Item.Properties());
    public static final Item LUFFA_CRATE = blockItem(GDBlocks.LUFFA_CRATE, new Item.Properties());
    public static final Item BITTER_MELON_CRATE = blockItem(GDBlocks.BITTER_MELON_CRATE, new Item.Properties());
    public static final Item BOTTLE_GOURD_CRATE = blockItem(GDBlocks.BOTTLE_GOURD_CRATE, new Item.Properties());
    public static final Item YARDLONG_BEAN_CRATE = blockItem(GDBlocks.YARDLONG_BEAN_CRATE, new Item.Properties());
    public static final Item PURPLE_SUGARCANE_CRATE = blockItem(GDBlocks.PURPLE_SUGARCANE_CRATE, new Item.Properties());
    public static final Item TEA_LEAF_BAG = blockItem(GDBlocks.TEA_LEAF_BAG, new Item.Properties());
    public static final Item LONGAN_CRATE = blockItem(GDBlocks.LONGAN_CRATE, new Item.Properties());
    public static final Item TANGERINE_CRATE = blockItem(GDBlocks.TANGERINE_CRATE, new Item.Properties());
    public static final Item SESAME_BAG = blockItem(GDBlocks.SESAME_BAG, new Item.Properties());

    // Nông sản và hạt giống (vật phẩm trồng được mang tên riêng, không lấy tên khối cây)
    public static final Item CASSAVA = seed("cassava", GDBlocks.CASSAVA_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item KALE = register("kale", Item::new,
            villager(food(GDFoods.KALE, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item KALE_SEEDS = seed("kale_seeds", GDBlocks.KALE_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item STRAWBERRY = register("strawberry", Item::new,
            villager(food(GDFoods.STRAWBERRY, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item STRAWBERRY_SEEDS = seed("strawberry_seeds", GDBlocks.STRAWBERRY_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item BANANA = register("banana", Item::new,
            villager(food(GDFoods.BANANA, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item BANANA_SHOOT = seed("banana_shoot", GDBlocks.BANANA_STALK, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item WATER_SPINACH = register("water_spinach", Item::new,
            villager(food(GDFoods.WATER_SPINACH, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item WATER_SPINACH_SEEDS = seed("water_spinach_seeds", GDBlocks.WATER_SPINACH_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item TARO = seed("taro", GDBlocks.TARO_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item MUNG_BEANS = seed("mung_beans", GDBlocks.MUNG_BEAN_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW)));

    // Đợt 1: rau gia vị, rau thơm, vừng (hành lá, rau cần, rau răm, húng lủi trồng bằng chính cây/ngọn)
    public static final Item CORIANDER = register("coriander", Item::new,
            villager(food(GDFoods.CORIANDER, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item CORIANDER_SEEDS = seed("coriander_seeds", GDBlocks.CORIANDER_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item GREEN_ONION = seed("green_onion", GDBlocks.GREEN_ONION_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item WATER_CELERY = seed("water_celery", GDBlocks.WATER_CELERY_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item MUSTARD_GREENS = register("mustard_greens", Item::new,
            villager(food(GDFoods.MUSTARD_GREENS, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item MUSTARD_SEEDS = seed("mustard_seeds", GDBlocks.MUSTARD_GREENS_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item PERILLA = register("perilla", Item::new,
            villager(food(GDFoods.PERILLA, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item PERILLA_SEEDS = seed("perilla_seeds", GDBlocks.PERILLA_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item VIETNAMESE_CORIANDER = seed("vietnamese_coriander", GDBlocks.VIETNAMESE_CORIANDER_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item MINT = seed("mint", GDBlocks.MINT_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item CULANTRO = register("culantro", Item::new,
            villager(food(GDFoods.CULANTRO, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item CULANTRO_SEEDS = seed("culantro_seeds", GDBlocks.CULANTRO_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item SESAME_SEEDS = seed("sesame_seeds", GDBlocks.SESAME_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW)));

    // Đợt 2: giàn tre và rau quả leo giàn
    public static final Item BAMBOO_TRELLIS = blockItem(GDBlocks.BAMBOO_TRELLIS, new Item.Properties());
    public static final Item LUFFA = register("luffa", Item::new, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item LUFFA_SEEDS = seed("luffa_seeds", GDBlocks.LUFFA_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item BITTER_MELON = register("bitter_melon", Item::new, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item BITTER_MELON_SLICES = register("bitter_melon_slices", Item::new, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item DRIED_BITTER_MELON = register("dried_bitter_melon", Item::new, villager(new Item.Properties()));
    public static final Item BITTER_MELON_SEEDS = seed("bitter_melon_seeds", GDBlocks.BITTER_MELON_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item BOTTLE_GOURD = register("bottle_gourd", Item::new, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM_HIGH)));
    public static final Item BOTTLE_GOURD_SEEDS = seed("bottle_gourd_seeds", GDBlocks.BOTTLE_GOURD_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item YARDLONG_BEANS = register("yardlong_beans", Item::new,
            villager(food(GDFoods.YARDLONG_BEANS, null).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item YARDLONG_BEAN_SEEDS = seed("yardlong_bean_seeds", GDBlocks.YARDLONG_BEAN_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));

    // Đợt 3: mía tím (trồng bằng khúc mía), chè
    public static final Item PURPLE_SUGARCANE = seed("purple_sugarcane", GDBlocks.PURPLE_SUGARCANE_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item TEA_LEAVES = register("tea_leaves", Item::new, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item WITHERED_TEA_LEAVES = register("withered_tea_leaves", Item::new, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item DRIED_GREEN_TEA = register("dried_green_tea", Item::new, villager(new Item.Properties()));
    public static final Item OOLONG_TEA_LEAVES = register("oolong_tea_leaves", Item::new, villager(new Item.Properties()));
    public static final Item BLACK_TEA_LEAVES = register("black_tea_leaves", Item::new, villager(new Item.Properties()));
    public static final Item TEA_DRYING_TRAY = blockItem(GDBlocks.TEA_DRYING_TRAY, new Item.Properties());
    public static final Item TEAPOT = blockItem(GDBlocks.TEAPOT, new Item.Properties().stacksTo(16));
    public static final Item TEA_CUP = blockItem(GDBlocks.TEA_CUP, new Item.Properties());
    public static final Item TEA_SEEDS = seed("tea_seeds", GDBlocks.TEA_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));

    // Đợt 4: cây ăn quả
    public static final Item LONGAN_SAPLING = blockItem(GDBlocks.LONGAN_SAPLING, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item TANGERINE_SAPLING = blockItem(GDBlocks.TANGERINE_SAPLING, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item POMELO_SAPLING = blockItem(GDBlocks.POMELO_SAPLING, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item JACKFRUIT_SAPLING = blockItem(GDBlocks.JACKFRUIT_SAPLING, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item LONGAN_LEAVES = blockItem(GDBlocks.LONGAN_LEAVES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item TANGERINE_LEAVES = blockItem(GDBlocks.TANGERINE_LEAVES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item POMELO_LEAVES = blockItem(GDBlocks.POMELO_LEAVES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item JACKFRUIT_LEAVES = blockItem(GDBlocks.JACKFRUIT_LEAVES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item LONGAN = register("longan", Item::new, villager(food(GDFoods.LONGAN, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item TANGERINE = register("tangerine", Item::new, villager(food(GDFoods.TANGERINE, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item POMELO = register("pomelo", Item::new, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM_HIGH)));
    public static final Item POMELO_SEGMENT = register("pomelo_segment", Item::new, food(GDFoods.POMELO_SEGMENT, FoodValues.ConsumableValues.FAST_FOOD));
    public static final Item JACKFRUIT = register("jackfruit", Item::new, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM_HIGH)));
    public static final Item JACKFRUIT_PODS = register("jackfruit_pods", Item::new, food(GDFoods.JACKFRUIT_PODS, FoodValues.ConsumableValues.FAST_FOOD));

    // Đợt 4b: thanh long (trồng bằng hom), sen (gieo hạt trên mặt nước)
    public static final Item DRAGON_FRUIT = register("dragon_fruit", Item::new, villager(food(GDFoods.DRAGON_FRUIT, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item DRAGON_FRUIT_CUTTING = seed("dragon_fruit_cutting", GDBlocks.DRAGON_FRUIT_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item LOTUS_SEEDS = register("lotus_seeds", props -> new PlaceOnWaterBlockItem(GDBlocks.LOTUS, props),
            villager(food(GDFoods.LOTUS_SEEDS, FoodValues.ConsumableValues.FAST_FOOD).useItemDescriptionPrefix().compostable(ContextIntProviders.COMPOSTABLE_LOW)));
    public static final Item LOTUS_FLOWER = register("lotus_flower", Item::new, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item LOTUS_SEED_POD = register("lotus_seed_pod", Item::new, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item LOTUS_LEAF = register("lotus_leaf", Item::new, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item LOTUS_ROOT = register("lotus_root", Item::new, villager(food(GDFoods.LOTUS_ROOT, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item LOTUS_TEA = register("lotus_tea", Item::new, villager(new Item.Properties()));

    // Đợt 5 (Overworld): ổi, hồ tiêu (trồng vào thân cây), nghệ, lá lốt (ưa râm)
    public static final Item GUAVA_SAPLING = blockItem(GDBlocks.GUAVA_SAPLING, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item GUAVA_LEAVES = blockItem(GDBlocks.GUAVA_LEAVES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item GUAVA_CRATE = blockItem(GDBlocks.GUAVA_CRATE, new Item.Properties());
    public static final Item GUAVA = register("guava", Item::new, villager(food(GDFoods.GUAVA, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item GUAVA_SLICES = register("guava_slices", Item::new, food(GDFoods.GUAVA_SLICES, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item WILD_TURMERIC = blockItem(GDBlocks.WILD_TURMERIC, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item TURMERIC_CRATE = blockItem(GDBlocks.TURMERIC_CRATE, new Item.Properties());
    public static final Item TURMERIC = seed("turmeric", GDBlocks.TURMERIC_CROP, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    // Củ cải trắng
    public static final Item WILD_WHITE_RADISH = blockItem(GDBlocks.WILD_WHITE_RADISH, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item WHITE_RADISH_CRATE = blockItem(GDBlocks.WHITE_RADISH_CRATE, new Item.Properties());
    public static final Item WHITE_RADISH = register("white_radish", Item::new, villager(food(GDFoods.WHITE_RADISH, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item WHITE_RADISH_SEEDS = seed("white_radish_seeds", GDBlocks.WHITE_RADISH_CROP, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item WHITE_RADISH_SLICES = register("white_radish_slices", Item::new, food(GDFoods.WHITE_RADISH_SLICES, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item TURMERIC_POWDER = register("turmeric_powder", Item::new, new Item.Properties());
    public static final Item WILD_LOLOT = blockItem(GDBlocks.WILD_LOLOT, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item LOLOT_CRATE = blockItem(GDBlocks.LOLOT_CRATE, new Item.Properties());
    public static final Item LOLOT_LEAF = seed("lolot_leaf", GDBlocks.LOLOT_CROP, hint("lolot_leaf", villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM))));
    public static final Item BLACK_PEPPER_BAG = blockItem(GDBlocks.BLACK_PEPPER_BAG, new Item.Properties());
    public static final Item FRESH_PEPPERCORNS = seed("fresh_peppercorns", GDBlocks.PEPPER_VINE, hint("fresh_peppercorns", villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW))));
    public static final Item BLACK_PEPPER = register("black_pepper", Item::new, villager(new Item.Properties()));

    // Đợt 5 (Nether): lựu, linh chi (bám cuống nấm khổng lồ), hoa tiêu (mọc trên đá bazan)
    public static final Item POMEGRANATE_SAPLING = blockItem(GDBlocks.POMEGRANATE_SAPLING, hint("pomegranate_sapling", new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item POMEGRANATE_LEAVES = blockItem(GDBlocks.POMEGRANATE_LEAVES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item POMEGRANATE_CRATE = blockItem(GDBlocks.POMEGRANATE_CRATE, new Item.Properties());
    public static final Item POMEGRANATE = register("pomegranate", Item::new, villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item POMEGRANATE_SEEDS = register("pomegranate_seeds", Item::new, food(GDFoods.POMEGRANATE_SEEDS, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW));
    public static final Item LINGZHI_CRATE = blockItem(GDBlocks.LINGZHI_CRATE, new Item.Properties());
    public static final Item LINGZHI = seed("lingzhi", GDBlocks.LINGZHI, hint("lingzhi", new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item DRIED_LINGZHI = register("dried_lingzhi", Item::new, new Item.Properties());
    public static final Item SICHUAN_PEPPER_BAG = blockItem(GDBlocks.SICHUAN_PEPPER_BAG, new Item.Properties());
    public static final Item SICHUAN_PEPPERCORNS = seed("sichuan_peppercorns", GDBlocks.SICHUAN_PEPPER_BUSH, hint("sichuan_peppercorns", villager(new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW))));
    // Đợt 5 (The End): khế, hoa quỳnh (mọc trên Đá End), nấm tuyết (bám cây Chorus, purpur)
    public static final Item STARFRUIT_SAPLING = blockItem(GDBlocks.STARFRUIT_SAPLING, hint("starfruit_sapling", new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item STARFRUIT_LEAVES = blockItem(GDBlocks.STARFRUIT_LEAVES, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item STARFRUIT_CRATE = blockItem(GDBlocks.STARFRUIT_CRATE, new Item.Properties());
    public static final Item STARFRUIT = register("starfruit", Item::new, villager(food(GDFoods.STARFRUIT, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item GREEN_STARFRUIT = register("green_starfruit", Item::new, food(GDFoods.GREEN_GUAVA, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item STARFRUIT_SLICES = register("starfruit_slices", Item::new, food(GDFoods.STARFRUIT_SLICES, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    public static final Item EPIPHYLLUM_CUTTING = seed("epiphyllum_cutting", GDBlocks.EPIPHYLLUM, hint("epiphyllum_cutting", new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM)));
    public static final Item EPIPHYLLUM_FLOWER = register("epiphyllum_flower", Item::new, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM));
    public static final Item TREMELLA_CRATE = blockItem(GDBlocks.TREMELLA_CRATE, new Item.Properties());
    public static final Item TREMELLA = seed("tremella", GDBlocks.TREMELLA, hint("tremella", new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item DRIED_TREMELLA = register("dried_tremella", Item::new, new Item.Properties());

    // Quả hái lúc còn xanh
    public static final Item GREEN_GUAVA = register("green_guava", Item::new, hint("green_fruit", food(GDFoods.GREEN_GUAVA, null).compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    public static final Item YOUNG_JACKFRUIT = register("young_jackfruit", Item::new, hint("green_fruit", new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM)));
    // Quả xanh thái lát, cho vào tô trộn, chấm muối, làm gỏi. Quả của mod khác thì chỉ có miếng thái khi cài mod đó
    public static final Item SLICED_GREEN_GUAVA = slicedFruit("guava");
    public static final Item SLICED_GREEN_STARFRUIT = slicedFruit("starfruit");

    static {
        if (net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("fruitsdelight")) {
            for (String fruit : new String[]{"apple", "pear", "hawberry", "persimmon", "peach", "orange", "mangosteen", "bayberry", "kiwi", "fig"}) slicedFruit(fruit);
        }
        if (net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("muffins_thaidelight")) slicedFruit("mango");
    }

    public static final Item GROUND_CHILI = register("ground_chili", Item::new, new Item.Properties());
    // Muối chấm: tiêu hoặc ớt trộn với muối
    public static final Item PEPPER_SALT = register("pepper_salt", Item::new, new Item.Properties());
    public static final Item CHILI_SALT = register("chili_salt", Item::new, new Item.Properties());
    public static final Item MIXING_BOWL = blockItem(GDBlocks.MIXING_BOWL, hint("mixing_bowl", new Item.Properties()));
    // Quả tự rụng có 30% bị hỏng, chỉ để ủ phân
    public static final Item ROTTEN_FRUIT = register("rotten_fruit", Item::new, new Item.Properties().compostable(ContextIntProviders.COMPOSTABLE_MEDIUM_HIGH));

    // Món ăn
    public static final Item BOILED_CASSAVA = register("boiled_cassava", Item::new, food(GDFoods.BOILED_CASSAVA, null));
    public static final Item CASSAVA_CAKE = register("cassava_cake", Item::new, food(GDFoods.CASSAVA_CAKE, null));
    public static final Item KALE_CHIPS = register("kale_chips", Item::new, food(GDFoods.KALE_CHIPS, FoodValues.ConsumableValues.FAST_FOOD));
    public static final Item MUNG_BEAN_CAKE = register("mung_bean_cake", Item::new, food(GDFoods.MUNG_BEAN_CAKE, FoodValues.ConsumableValues.FAST_FOOD));
    public static final Item FRIED_BANANA = register("fried_banana", Item::new, food(GDFoods.FRIED_BANANA, null));
    public static final Item STRAWBERRY_JAM = register("strawberry_jam", props -> new ConsumableItem(props, true),
            food(GDFoods.STRAWBERRY_JAM, null).craftRemainder(Items.GLASS_BOTTLE).stacksTo(16));
    public static final Item FRUIT_SMOOTHIE = register("fruit_smoothie", props -> new ConsumableItem(props, true),
            drink(GDFoods.FRUIT_SMOOTHIE, GDFoods.SMOOTHIE));
    public static final Item PINEAPPLE_JUICE = register("pineapple_juice", props -> new ConsumableItem(props, true),
            drink(GDFoods.PINEAPPLE_JUICE, GDFoods.PINEAPPLE_JUICE_DRINK));
    public static final Item KALE_SALAD = register("kale_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.KALE_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));
    public static final Item STIR_FRIED_WATER_SPINACH = register("stir_fried_water_spinach", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STIR_FRIED_WATER_SPINACH, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item TARO_SOUP = register("taro_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.TARO_SOUP, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item STICKY_RICE_WITH_MUNG_BEANS = register("sticky_rice_with_mung_beans", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STICKY_RICE_WITH_MUNG_BEANS, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item BANANA_CHE = register("banana_che", props -> new ConsumableItem(props, true),
            bowl(GDFoods.BANANA_CHE, GDFoods.COMFORT_MEDIUM));
    public static final Item MUNG_BEAN_CHE = register("mung_bean_che", props -> new ConsumableItem(props, true),
            bowl(GDFoods.MUNG_BEAN_CHE, GDFoods.COMFORT_MEDIUM));
    public static final Item MUSTARD_GREENS_SOUP = register("mustard_greens_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.MUSTARD_GREENS_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item BEEF_PHO = register("beef_pho", props -> new ConsumableItem(props, true),
            bowl(GDFoods.BEEF_PHO, FoodValues.ConsumableValues.NOURISHMENT_LONG_DURATION));
    public static final Item CHICKEN_HERB_SALAD = register("chicken_herb_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.CHICKEN_HERB_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));
    public static final Item STIR_FRIED_WATER_CELERY = register("stir_fried_water_celery", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STIR_FRIED_WATER_CELERY, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item CANH_CHUA = register("canh_chua", props -> new ConsumableItem(props, true),
            bowl(GDFoods.CANH_CHUA, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item LUFFA_SOUP = register("luffa_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.LUFFA_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item BITTER_MELON_SOUP = register("bitter_melon_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.BITTER_MELON_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item BOTTLE_GOURD_SOUP = register("bottle_gourd_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.BOTTLE_GOURD_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item STIR_FRIED_BOTTLE_GOURD = register("stir_fried_bottle_gourd", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STIR_FRIED_BOTTLE_GOURD, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item STIR_FRIED_YARDLONG_BEANS = register("stir_fried_yardlong_beans", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STIR_FRIED_YARDLONG_BEANS, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item SUGARCANE_JUICE = register("sugarcane_juice", props -> new ConsumableItem(props, true),
            drink(GDFoods.SUGARCANE_JUICE, GDFoods.SUGARCANE_JUICE_DRINK));
    public static final Item GREEN_TEA = register("green_tea", props -> new ConsumableItem(props, true),
            drink(GDFoods.GREEN_TEA, GDFoods.GREEN_TEA_DRINK));
    public static final Item ICED_TEA = register("iced_tea", props -> new ConsumableItem(props, true),
            drink(GDFoods.ICED_TEA, GDFoods.ICED_TEA_DRINK));
    public static final Item CUP_OF_GREEN_TEA = register("cup_of_green_tea", props -> new PlaceableCupItem(props, () -> GDBlocks.TEA_CUP, TeapotBlock.Tea.GREEN), cup(GDFoods.CUP_OF_GREEN_TEA_DRINK));
    public static final Item CUP_OF_OOLONG_TEA = register("cup_of_oolong_tea", props -> new PlaceableCupItem(props, () -> GDBlocks.TEA_CUP, TeapotBlock.Tea.OOLONG), cup(GDFoods.CUP_OF_OOLONG_TEA_DRINK));
    public static final Item CUP_OF_BLACK_TEA = register("cup_of_black_tea", props -> new PlaceableCupItem(props, () -> GDBlocks.TEA_CUP, TeapotBlock.Tea.BLACK), cup(GDFoods.CUP_OF_BLACK_TEA_DRINK));
    public static final Item ORANGE_JUICE = register("orange_juice", props -> new ConsumableItem(props, true),
            drink(GDFoods.ORANGE_JUICE, GDFoods.ORANGE_JUICE_DRINK));
    public static final Item DRIED_LYCHEE = register("dried_lychee", Item::new, food(GDFoods.DRIED_LYCHEE, FoodValues.ConsumableValues.FAST_FOOD));
    public static final Item DRIED_JACKFRUIT = register("dried_jackfruit", Item::new, food(GDFoods.DRIED_JACKFRUIT, FoodValues.ConsumableValues.FAST_FOOD));
    public static final Item LONGAN_SWEET_SOUP = register("longan_sweet_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.LONGAN_SWEET_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item POMELO_SALAD = register("pomelo_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.POMELO_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));
    public static final Item CUP_OF_BITTER_MELON_TEA = register("cup_of_bitter_melon_tea", props -> new PlaceableCupItem(props, () -> GDBlocks.TEA_CUP, TeapotBlock.Tea.BITTER_MELON), cup(GDFoods.CUP_OF_BITTER_MELON_TEA_DRINK));
    public static final Item CUP_OF_LOTUS_TEA = register("cup_of_lotus_tea", props -> new PlaceableCupItem(props, () -> GDBlocks.TEA_CUP, TeapotBlock.Tea.LOTUS), cup(GDFoods.CUP_OF_LOTUS_TEA_DRINK));
    public static final Item DRAGON_FRUIT_SMOOTHIE = register("dragon_fruit_smoothie", props -> new ConsumableItem(props, true),
            drink(GDFoods.DRAGON_FRUIT_SMOOTHIE, GDFoods.DRAGON_FRUIT_SMOOTHIE_DRINK));
    public static final Item LOTUS_SEED_SWEET_SOUP = register("lotus_seed_sweet_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.LOTUS_SEED_SWEET_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item STIR_FRIED_LOTUS_ROOT = register("stir_fried_lotus_root", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STIR_FRIED_LOTUS_ROOT, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item LOTUS_LEAF_RICE = register("lotus_leaf_rice", props -> new ConsumableItem(props, true),
            food(GDFoods.LOTUS_LEAF_RICE, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item FRESH_SPRING_ROLLS = register("fresh_spring_rolls", Item::new, food(GDFoods.FRESH_SPRING_ROLLS, null));
    public static final Item GREEN_ONION_OMELETTE = register("green_onion_omelette", Item::new, food(GDFoods.GREEN_ONION_OMELETTE, null));
    public static final Item SESAME_CANDY = register("sesame_candy", Item::new, food(GDFoods.SESAME_CANDY, FoodValues.ConsumableValues.FAST_FOOD));

    // Đợt 5
    public static final Item GUAVA_WITH_PEPPER_SALT = register("guava_with_pepper_salt", Item::new, food(GDFoods.GUAVA_WITH_PEPPER_SALT, FoodValues.ConsumableValues.FAST_FOOD));
    public static final Item DRIED_GUAVA = register("dried_guava", Item::new, food(GDFoods.DRIED_GUAVA, FoodValues.ConsumableValues.FAST_FOOD));
    public static final Item GUAVA_TART = register("guava_tart", Item::new, food(GDFoods.GUAVA_TART, null));
    public static final Item GUAVA_POPSICLE = register("guava_popsicle", Item::new, food(GDFoods.GUAVA_POPSICLE, GDFoods.GUAVA_POPSICLE_COLD).craftRemainder(Items.STICK));
    public static final Item GUAVA_JAM = register("guava_jam", props -> new ConsumableItem(props, true),
            food(GDFoods.GUAVA_JAM, null).craftRemainder(Items.GLASS_BOTTLE).stacksTo(16));
    public static final Item GUAVA_JUICE = register("guava_juice", props -> new ConsumableItem(props, true),
            drink(GDFoods.GUAVA_JUICE, GDFoods.GUAVA_JUICE_DRINK));
    public static final Item GUAVA_SMOOTHIE = register("guava_smoothie", props -> new ConsumableItem(props, true),
            drink(GDFoods.GUAVA_SMOOTHIE, GDFoods.GUAVA_SMOOTHIE_DRINK));
    public static final Item GUAVA_LEAF_TEA = register("guava_leaf_tea", props -> new ConsumableItem(props, true),
            drink(GDFoods.GUAVA_LEAF_TEA, GDFoods.GUAVA_LEAF_TEA_DRINK));
    public static final Item GUAVA_SALAD = register("guava_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.GUAVA_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));
    public static final Item GUAVA_GLAZED_CHICKEN = register("guava_glazed_chicken", props -> new ConsumableItem(props, true),
            bowl(GDFoods.GUAVA_GLAZED_CHICKEN, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item BLACK_PEPPER_BEEF = register("black_pepper_beef", props -> new ConsumableItem(props, true),
            bowl(GDFoods.BLACK_PEPPER_BEEF, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item BRAISED_PEPPER_FISH = register("braised_pepper_fish", props -> new ConsumableItem(props, true),
            bowl(GDFoods.BRAISED_PEPPER_FISH, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item RADISH_PORK_SOUP = register("radish_pork_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.RADISH_PORK_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item RADISH_BEEF_STEW = register("radish_beef_stew", props -> new ConsumableItem(props, true),
            bowl(GDFoods.RADISH_BEEF_STEW, FoodValues.ConsumableValues.NOURISHMENT_LONG_DURATION));
    public static final Item TURMERIC_CHICKEN_CURRY = register("turmeric_chicken_curry", props -> new ConsumableItem(props, true),
            bowl(GDFoods.TURMERIC_CHICKEN_CURRY, FoodValues.ConsumableValues.NOURISHMENT_LONG_DURATION));
    public static final Item BANH_XEO = register("banh_xeo", Item::new, food(GDFoods.BANH_XEO, null));
    public static final Item GOLDEN_MILK = register("golden_milk", props -> new ConsumableItem(props, true),
            drink(GDFoods.GOLDEN_MILK, GDFoods.GOLDEN_MILK_DRINK));
    public static final Item RAW_BEEF_IN_LOLOT = register("raw_beef_in_lolot", Item::new, new Item.Properties());
    public static final Item BEEF_IN_LOLOT = register("beef_in_lolot", Item::new, food(GDFoods.BEEF_IN_LOLOT, null));
    public static final Item LOLOT_SOUP = register("lolot_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.LOLOT_SOUP, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item LOLOT_OMELETTE = register("lolot_omelette", Item::new, food(GDFoods.LOLOT_OMELETTE, null));
    public static final Item POMEGRANATE_JUICE = register("pomegranate_juice", props -> new ConsumableItem(props, true),
            drink(GDFoods.POMEGRANATE_JUICE, GDFoods.POMEGRANATE_JUICE_DRINK));
    public static final Item POMEGRANATE_JAM = register("pomegranate_jam", props -> new ConsumableItem(props, true),
            food(GDFoods.POMEGRANATE_JAM, null).craftRemainder(Items.GLASS_BOTTLE).stacksTo(16));
    public static final Item POMEGRANATE_CHE = register("pomegranate_che", props -> new ConsumableItem(props, true),
            bowl(GDFoods.POMEGRANATE_CHE, GDFoods.COMFORT_MEDIUM));
    public static final Item POMEGRANATE_SALAD = register("pomegranate_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.POMEGRANATE_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));
    public static final Item POMEGRANATE_GLAZED_PORK = register("pomegranate_glazed_pork", props -> new ConsumableItem(props, true),
            bowl(GDFoods.POMEGRANATE_GLAZED_PORK, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item LINGZHI_TEA = register("lingzhi_tea", props -> new ConsumableItem(props, true),
            drink(GDFoods.LINGZHI_TEA, GDFoods.LINGZHI_TEA_DRINK));
    public static final Item LINGZHI_CHICKEN_SOUP = register("lingzhi_chicken_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.LINGZHI_CHICKEN_SOUP, GDFoods.LINGZHI_SOUP_EFFECT));
    public static final Item DAN_DAN_NOODLES = register("dan_dan_noodles", props -> new ConsumableItem(props, true),
            bowl(GDFoods.DAN_DAN_NOODLES, FoodValues.ConsumableValues.NOURISHMENT_LONG_DURATION));
    public static final Item SICHUAN_CHICKEN = register("sichuan_chicken", props -> new ConsumableItem(props, true),
            bowl(GDFoods.SICHUAN_CHICKEN, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item SICHUAN_HOTPOT = register("sichuan_hotpot", props -> new ConsumableItem(props, true),
            bowl(GDFoods.SICHUAN_HOTPOT, FoodValues.ConsumableValues.NOURISHMENT_LONG_DURATION));
    public static final Item SICHUAN_SKEWER = register("sichuan_skewer", Item::new, food(GDFoods.SICHUAN_SKEWER, null).craftRemainder(Items.STICK));
    public static final Item RAW_SICHUAN_SKEWER = register("raw_sichuan_skewer", Item::new, new Item.Properties());
    public static final Item GREEN_FRUIT_WITH_PEPPER_SALT = register("green_fruit_with_pepper_salt", props -> new ConsumableItem(props, true), food(GDFoods.GREEN_FRUIT_WITH_PEPPER_SALT, GDFoods.PEPPER_DIP));
    public static final Item GREEN_FRUIT_WITH_CHILI_SALT = register("green_fruit_with_chili_salt", props -> new ConsumableItem(props, true), food(GDFoods.GREEN_FRUIT_WITH_CHILI_SALT, GDFoods.CHILI_DIP));
    public static final Item PEPPER_SHAKEN_FRUIT = register("pepper_shaken_fruit", props -> new ConsumableItem(props, true),
            bowl(GDFoods.SHAKEN_FRUIT, GDFoods.shakenFruit(false, 1)));
    public static final Item CHILI_SHAKEN_FRUIT = register("chili_shaken_fruit", props -> new ConsumableItem(props, true),
            bowl(GDFoods.SHAKEN_FRUIT, GDFoods.shakenFruit(true, 1)));
    public static final Item GREEN_FRUIT_SALAD = register("green_fruit_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.GREEN_FRUIT_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));
    public static final Item YOUNG_JACKFRUIT_SALAD = register("young_jackfruit_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.YOUNG_JACKFRUIT_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));

    // Món từ cây The End
    public static final Item STARFRUIT_JUICE = register("starfruit_juice", props -> new ConsumableItem(props, true),
            drink(GDFoods.STARFRUIT_JUICE, GDFoods.STARFRUIT_JUICE_DRINK));
    public static final Item STARFRUIT_JAM = register("starfruit_jam", props -> new ConsumableItem(props, true),
            food(GDFoods.STARFRUIT_JAM, null).craftRemainder(Items.GLASS_BOTTLE).stacksTo(16));
    public static final Item STARFRUIT_FISH_SOUP = register("starfruit_fish_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STARFRUIT_FISH_SOUP, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item STARFRUIT_BEEF = register("starfruit_beef", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STARFRUIT_BEEF, FoodValues.ConsumableValues.NOURISHMENT_MEDIUM_DURATION));
    public static final Item EPIPHYLLUM_TEA = register("epiphyllum_tea", props -> new ConsumableItem(props, true),
            drink(GDFoods.LINGZHI_TEA, GDFoods.EPIPHYLLUM_TEA_DRINK));
    public static final Item EPIPHYLLUM_SOUP = register("epiphyllum_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.EPIPHYLLUM_SOUP, GDFoods.EPIPHYLLUM_SOUP_EFFECT));
    public static final Item EPIPHYLLUM_EGGS = register("epiphyllum_eggs", props -> new ConsumableItem(props, true),
            bowl(GDFoods.EPIPHYLLUM_EGGS, FoodValues.ConsumableValues.NOURISHMENT_SHORT_DURATION));
    public static final Item TREMELLA_CHE = register("tremella_che", props -> new ConsumableItem(props, true),
            bowl(GDFoods.TREMELLA_CHE, GDFoods.TREMELLA_CHE_EFFECT));
    public static final Item TREMELLA_CHICKEN_SOUP = register("tremella_chicken_soup", props -> new ConsumableItem(props, true),
            bowl(GDFoods.TREMELLA_CHICKEN_SOUP, FoodValues.ConsumableValues.NOURISHMENT_LONG_DURATION));
    public static final Item TREMELLA_SALAD = register("tremella_salad", props -> new ConsumableItem(props, true),
            bowl(GDFoods.TREMELLA_SALAD, FoodValues.ConsumableValues.MIXED_SALAD));
    public static final Item STARLIGHT_CHE = register("starlight_che", props -> new ConsumableItem(props, true),
            bowl(GDFoods.STARLIGHT_CHE, GDFoods.STARLIGHT_CHE_EFFECT));

    private static Item slicedFruit(String fruit) {
        return register("sliced_green_" + fruit, Item::new, food(GDFoods.SLICED_GREEN_FRUIT, FoodValues.ConsumableValues.FAST_FOOD).compostable(ContextIntProviders.COMPOSTABLE_LOW_MEDIUM));
    }

    /** Dòng chú thích cách trồng dưới tên vật phẩm. */
    private static Item.Properties hint(String name, Item.Properties properties) {
        return properties.component(DataComponents.LORE, new ItemLore(List.of(
                Component.translatable("tooltip.gardendelight." + name).withStyle(style -> style.withItalic(false).withColor(ChatFormatting.GRAY)))));
    }

    private static Item.Properties villager(Item.Properties properties) {
        return properties.component(DataComponents.VILLAGER_FOOD, new VillagerFood(1));
    }

    private static Item.Properties food(FoodProperties food, Consumable consumable) {
        return new Item.Properties().food(food)
                .component(DataComponents.CONSUMABLE, consumable != null ? consumable : Consumables.DEFAULT_FOOD);
    }

    private static Item.Properties bowl(FoodProperties food, Consumable consumable) {
        return food(food, consumable).craftRemainder(Items.BOWL).stacksTo(16);
    }

    private static Item.Properties drink(FoodProperties food, Consumable consumable) {
        return food(food, consumable).craftRemainder(Items.GLASS_BOTTLE).stacksTo(16);
    }

    private static Item.Properties cup(Consumable consumable) {
        return food(GDFoods.CUP_OF_TEA, consumable).craftRemainder(TEA_CUP).stacksTo(16);
    }

    private static Item seed(String name, Block crop, Item.Properties properties) {
        return register(name, props -> new BlockItem(crop, props), properties);
    }

    private static Item blockItem(Block block, Item.Properties properties) {
        ResourceKey<Item> key = ResourceKey.create(Registries.ITEM, BuiltInRegistries.BLOCK.getKey(block));
        Item item = Registry.register(BuiltInRegistries.ITEM, key, new BlockItem(block, properties.setId(key).useBlockDescriptionPrefix()));
        ALL.add(item);
        return item;
    }

    private static Item register(String name, Function<Item.Properties, Item> factory, Item.Properties properties) {
        ResourceKey<Item> key = ResourceKey.create(Registries.ITEM, GardenDelight.id(name));
        Item item = Registry.register(BuiltInRegistries.ITEM, key, factory.apply(properties.setId(key)));
        ALL.add(item);
        return item;
    }

    public static void init() {
    }

    /** Quả hỏng mang tên loại quả ("Quả cam hỏng"). Tên là khóa dịch nên tự đổi theo ngôn ngữ của người chơi. */
    public static net.minecraft.world.item.ItemStack rotten(net.minecraft.world.level.ItemLike fruit) {
        var stack = new net.minecraft.world.item.ItemStack(ROTTEN_FRUIT);
        stack.set(net.minecraft.core.component.DataComponents.ITEM_NAME, net.minecraft.network.chat.Component.translatable(
                "item.gardendelight.rotten_fruit.of", new net.minecraft.world.item.ItemStack(fruit).getItemName()));
        return stack;
    }
}
