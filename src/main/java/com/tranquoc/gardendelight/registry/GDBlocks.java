package com.tranquoc.gardendelight.registry;

import net.minecraft.world.level.material.MapColor;
import com.tranquoc.gardendelight.GardenDelight;
import com.tranquoc.gardendelight.block.BananaCanopyBlock;
import com.tranquoc.gardendelight.block.BananaStalkBlock;
import com.tranquoc.gardendelight.block.GardenCropBlock;
import com.tranquoc.gardendelight.block.HerbCropBlock;
import com.tranquoc.gardendelight.block.TallCaneCropBlock;
import com.tranquoc.gardendelight.block.TeaCupBlock;
import com.tranquoc.gardendelight.block.TeaDryingTrayBlock;
import com.tranquoc.gardendelight.block.TeapotBlock;
import com.tranquoc.gardendelight.block.TrellisBlock;
import com.tranquoc.gardendelight.block.TrellisCropBlock;
import com.tranquoc.gardendelight.block.WaterSpinachCropBlock;
import java.util.function.Function;
import java.util.function.Supplier;
import net.minecraft.core.Holder;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.level.ItemLike;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import vectorwing.farmersdelight.common.block.WildCropBlock;

public final class GDBlocks {
    private GDBlocks() {
    }

    // Cây trồng
    public static final Block PINEAPPLE_CROP = crop("pineapple_crop", () -> GDItems.PINEAPPLE_CROWN);
    public static final Block CASSAVA_CROP = crop("cassava_crop", () -> GDItems.CASSAVA);
    public static final Block KALE_CROP = crop("kale_crop", () -> GDItems.KALE_SEEDS);
    public static final Block STRAWBERRY_CROP = crop("strawberry_crop", () -> GDItems.STRAWBERRY_SEEDS);
    public static final Block WATER_SPINACH_CROP = register("water_spinach_crop", props -> new WaterSpinachCropBlock(() -> GDItems.WATER_SPINACH_SEEDS, props),
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT));
    public static final Block TARO_CROP = crop("taro_crop", () -> GDItems.TARO);
    public static final Block MUNG_BEAN_CROP = crop("mung_bean_crop", () -> GDItems.MUNG_BEANS);
    // Đợt 1: rau gia vị, rau thơm, vừng
    public static final Block CORIANDER_CROP = crop("coriander_crop", () -> GDItems.CORIANDER_SEEDS);
    public static final Block GREEN_ONION_CROP = herb("green_onion_crop", () -> GDItems.GREEN_ONION, () -> GDItems.GREEN_ONION);
    public static final Block WATER_CELERY_CROP = herb("water_celery_crop", () -> GDItems.WATER_CELERY, () -> GDItems.WATER_CELERY);
    public static final Block MUSTARD_GREENS_CROP = crop("mustard_greens_crop", () -> GDItems.MUSTARD_SEEDS);
    public static final Block PERILLA_CROP = herb("perilla_crop", () -> GDItems.PERILLA_SEEDS, () -> GDItems.PERILLA);
    public static final Block VIETNAMESE_CORIANDER_CROP = herb("vietnamese_coriander_crop", () -> GDItems.VIETNAMESE_CORIANDER, () -> GDItems.VIETNAMESE_CORIANDER);
    public static final Block MINT_CROP = herb("mint_crop", () -> GDItems.MINT, () -> GDItems.MINT);
    public static final Block CULANTRO_CROP = herb("culantro_crop", () -> GDItems.CULANTRO_SEEDS, () -> GDItems.CULANTRO);
    public static final Block SESAME_CROP = crop("sesame_crop", () -> GDItems.SESAME_SEEDS);
    // Đợt 2: giàn tre và dây leo
    public static final Block BAMBOO_TRELLIS = register("bamboo_trellis", TrellisBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.PLANT).strength(0.5F).sound(SoundType.BAMBOO).noOcclusion().ignitedByLava());
    public static final Block LUFFA_CROP = vine("luffa_crop", () -> GDItems.LUFFA_SEEDS, () -> GDItems.LUFFA);
    public static final Block BOTTLE_GOURD_CROP = vine("bottle_gourd_crop", () -> GDItems.BOTTLE_GOURD_SEEDS, () -> GDItems.BOTTLE_GOURD);
    public static final Block YARDLONG_BEAN_CROP = vine("yardlong_bean_crop", () -> GDItems.YARDLONG_BEAN_SEEDS, () -> GDItems.YARDLONG_BEANS);
    // Đợt 3: mía tím, chè
    public static final Block PURPLE_SUGARCANE_CROP = register("purple_sugarcane_crop", props -> new TallCaneCropBlock(() -> GDItems.PURPLE_SUGARCANE, props),
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT));
    public static final Block TEA_CROP = herb("tea_crop", () -> GDItems.TEA_SEEDS, () -> GDItems.TEA_LEAVES);
    public static final Block TEA_DRYING_TRAY = register("tea_drying_tray", TeaDryingTrayBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.SAND).strength(0.5F).sound(SoundType.BAMBOO).noOcclusion().ignitedByLava());
    public static final Block TEAPOT = register("teapot", TeapotBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.TERRACOTTA_BROWN).strength(0.8F).sound(SoundType.DECORATED_POT).noOcclusion());
    public static final Block TEA_CUP = register("tea_cup", TeaCupBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.TERRACOTTA_BROWN).strength(0.3F).sound(SoundType.DECORATED_POT).noOcclusion()
                    .pushReaction(net.minecraft.world.level.material.PushReaction.POPPED));
    public static final Block BANANA_STALK = register("banana_stalk", BananaStalkBlock::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT).sound(SoundType.GRASS));
    public static final Block BANANA_CANOPY = register("banana_canopy", BananaCanopyBlock::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT).sound(SoundType.GRASS));

    // Cây dại
    public static final Block WILD_PINEAPPLE = wild("wild_pineapple", MobEffects.SPEED, 6);
    public static final Block WILD_CASSAVA = wild("wild_cassava", MobEffects.RESISTANCE, 6);
    public static final Block WILD_KALE = wild("wild_kale", MobEffects.REGENERATION, 6);
    public static final Block WILD_STRAWBERRIES = wild("wild_strawberries", MobEffects.SATURATION, 6);
    public static final Block WILD_BANANA = wild("wild_banana", MobEffects.STRENGTH, 6);
    public static final Block WILD_WATER_SPINACH = wild("wild_water_spinach", MobEffects.WATER_BREATHING, 6);
    public static final Block WILD_TARO = wild("wild_taro", MobEffects.NIGHT_VISION, 6);
    public static final Block WILD_MUNG_BEANS = wild("wild_mung_beans", MobEffects.FIRE_RESISTANCE, 6);
    public static final Block WILD_CORIANDER = wild("wild_coriander", MobEffects.HASTE, 6);
    public static final Block WILD_GREEN_ONION = wild("wild_green_onion", MobEffects.STRENGTH, 6);
    public static final Block WILD_WATER_CELERY = wild("wild_water_celery", MobEffects.WATER_BREATHING, 6);
    public static final Block WILD_MUSTARD_GREENS = wild("wild_mustard_greens", MobEffects.RESISTANCE, 6);
    public static final Block WILD_PERILLA = wild("wild_perilla", MobEffects.REGENERATION, 6);
    public static final Block WILD_VIETNAMESE_CORIANDER = wild("wild_vietnamese_coriander", MobEffects.FIRE_RESISTANCE, 6);
    public static final Block WILD_MINT = wild("wild_mint", MobEffects.SPEED, 6);
    public static final Block WILD_CULANTRO = wild("wild_culantro", MobEffects.HASTE, 6);
    public static final Block WILD_LUFFA = wild("wild_luffa", MobEffects.WATER_BREATHING, 6);
    public static final Block WILD_BOTTLE_GOURD = wild("wild_bottle_gourd", MobEffects.RESISTANCE, 6);
    public static final Block WILD_YARDLONG_BEANS = wild("wild_yardlong_beans", MobEffects.SPEED, 6);
    public static final Block WILD_PURPLE_SUGARCANE = wild("wild_purple_sugarcane", MobEffects.SPEED, 6);
    public static final Block WILD_TEA = wild("wild_tea", MobEffects.HASTE, 6);
    public static final Block WILD_SESAME = wild("wild_sesame", MobEffects.SATURATION, 6);

    // Thùng và bao
    public static final Block PINEAPPLE_CRATE = crate("pineapple_crate");
    public static final Block CASSAVA_CRATE = crate("cassava_crate");
    public static final Block KALE_CRATE = crate("kale_crate");
    public static final Block STRAWBERRY_CRATE = crate("strawberry_crate");
    public static final Block BANANA_CRATE = crate("banana_crate");
    public static final Block TARO_CRATE = crate("taro_crate");
    public static final Block MUNG_BEAN_BAG = register("mung_bean_bag", Block::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WOOL.white()));
    public static final Block GREEN_ONION_CRATE = crate("green_onion_crate");
    public static final Block MUSTARD_GREENS_CRATE = crate("mustard_greens_crate");
    public static final Block WATER_CELERY_CRATE = crate("water_celery_crate");
    public static final Block LUFFA_CRATE = crate("luffa_crate");
    public static final Block BOTTLE_GOURD_CRATE = crate("bottle_gourd_crate");
    public static final Block YARDLONG_BEAN_CRATE = crate("yardlong_bean_crate");
    public static final Block PURPLE_SUGARCANE_CRATE = crate("purple_sugarcane_crate");
    public static final Block TEA_LEAF_BAG = register("tea_leaf_bag", Block::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WOOL.white()));
    public static final Block SESAME_BAG = register("sesame_bag", Block::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WOOL.white()));

    private static Block crop(String name, Supplier<ItemLike> seed) {
        return register(name, props -> new GardenCropBlock(seed, props), BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT));
    }

    private static Block herb(String name, Supplier<ItemLike> seed, Supplier<ItemLike> produce) {
        return register(name, props -> new HerbCropBlock(seed, produce, props), BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT));
    }

    private static Block vine(String name, Supplier<ItemLike> seed, Supplier<ItemLike> produce) {
        return register(name, props -> new TrellisCropBlock(seed, produce, props),
                BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT));
    }

    private static Block wild(String name, Holder<MobEffect> stewEffect, int stewSeconds) {
        return register(name, props -> new WildCropBlock(stewEffect, stewSeconds, props), BlockBehaviour.Properties.ofFullCopy(Blocks.TALL_GRASS));
    }

    private static Block crate(String name) {
        return register(name, Block::new, BlockBehaviour.Properties.ofFullCopy(Blocks.OAK_PLANKS).strength(2.0F, 3.0F).sound(SoundType.WOOD));
    }

    private static Block register(String name, Function<BlockBehaviour.Properties, Block> factory, BlockBehaviour.Properties properties) {
        ResourceKey<Block> key = ResourceKey.create(Registries.BLOCK, GardenDelight.id(name));
        return Registry.register(BuiltInRegistries.BLOCK, key, factory.apply(properties.setId(key)));
    }

    public static void init() {
    }
}
