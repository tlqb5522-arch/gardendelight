package com.tranquoc.gardendelight.registry;

import net.minecraft.world.level.material.MapColor;
import com.tranquoc.gardendelight.GardenDelight;
import com.tranquoc.gardendelight.block.BananaCanopyBlock;
import com.tranquoc.gardendelight.block.BananaStalkBlock;
import com.tranquoc.gardendelight.block.GardenCropBlock;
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

    // Thùng và bao
    public static final Block PINEAPPLE_CRATE = crate("pineapple_crate");
    public static final Block CASSAVA_CRATE = crate("cassava_crate");
    public static final Block KALE_CRATE = crate("kale_crate");
    public static final Block STRAWBERRY_CRATE = crate("strawberry_crate");
    public static final Block BANANA_CRATE = crate("banana_crate");
    public static final Block TARO_CRATE = crate("taro_crate");
    public static final Block MUNG_BEAN_BAG = register("mung_bean_bag", Block::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WOOL.white()));

    private static Block crop(String name, Supplier<ItemLike> seed) {
        return register(name, props -> new GardenCropBlock(seed, props), BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT));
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
