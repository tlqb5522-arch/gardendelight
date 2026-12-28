package com.tranquoc.gardendelight.registry;

import net.minecraft.world.level.material.MapColor;
import com.tranquoc.gardendelight.GardenDelight;
import com.tranquoc.gardendelight.block.BananaCanopyBlock;
import com.tranquoc.gardendelight.block.BananaStalkBlock;
import com.tranquoc.gardendelight.block.EpiphyllumBlock;
import com.tranquoc.gardendelight.block.FruitLeavesBlock;
import com.tranquoc.gardendelight.block.GardenCropBlock;
import com.tranquoc.gardendelight.block.HangingFruitBlock;
import com.tranquoc.gardendelight.block.LingzhiBlock;
import com.tranquoc.gardendelight.block.LotusBlock;
import com.tranquoc.gardendelight.block.MixingBowlBlock;
import com.tranquoc.gardendelight.block.MixingBowlBlockEntity;
import com.tranquoc.gardendelight.block.NetherSaplingBlock;
import com.tranquoc.gardendelight.block.PepperVineBlock;
import com.tranquoc.gardendelight.block.ShadeCropBlock;
import com.tranquoc.gardendelight.block.SichuanPepperBushBlock;
import com.tranquoc.gardendelight.block.HerbCropBlock;
import com.tranquoc.gardendelight.block.TallCaneCropBlock;
import com.tranquoc.gardendelight.block.TeaCupBlock;
import com.tranquoc.gardendelight.block.TeaDryingTrayBlock;
import com.tranquoc.gardendelight.block.TeapotBlock;
import com.tranquoc.gardendelight.block.TrellisBlock;
import com.tranquoc.gardendelight.block.TrellisCropBlock;
import com.tranquoc.gardendelight.block.TremellaBlock;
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
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.fabricmc.fabric.api.object.builder.v1.block.entity.FabricBlockEntityTypeBuilder;
import net.minecraft.world.level.block.SaplingBlock;
import net.minecraft.world.level.block.grower.TreeGrower;
import net.minecraft.util.random.WeightedList;
import net.minecraft.world.level.material.PushReaction;
import net.minecraft.world.level.block.state.BlockBehaviour;
import vectorwing.farmersdelight.common.block.WildCropBlock;

public final class GDBlocks {
    private GDBlocks() {
    }

    // Cây trồng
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
            BlockBehaviour.Properties.of().mapColor(MapColor.PLANT).strength(0.5F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.BAMBOO).noOcclusion().ignitedByLava());
    public static final Block LUFFA_CROP = vine("luffa_crop", () -> GDItems.LUFFA_SEEDS, () -> GDItems.LUFFA);
    public static final Block BITTER_MELON_CROP = vine("bitter_melon_crop", () -> GDItems.BITTER_MELON_SEEDS, () -> GDItems.BITTER_MELON);
    public static final Block BOTTLE_GOURD_CROP = vine("bottle_gourd_crop", () -> GDItems.BOTTLE_GOURD_SEEDS, () -> GDItems.BOTTLE_GOURD);
    public static final Block YARDLONG_BEAN_CROP = vine("yardlong_bean_crop", () -> GDItems.YARDLONG_BEAN_SEEDS, () -> GDItems.YARDLONG_BEANS);
    // Đợt 3: mía tím, chè
    public static final Block PURPLE_SUGARCANE_CROP = register("purple_sugarcane_crop", props -> new TallCaneCropBlock(() -> GDItems.PURPLE_SUGARCANE, props),
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT));
    public static final Block TEA_CROP = herb("tea_crop", () -> GDItems.TEA_SEEDS, () -> GDItems.TEA_LEAVES);
    public static final Block TEA_DRYING_TRAY = register("tea_drying_tray", TeaDryingTrayBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.SAND).strength(0.5F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.BAMBOO).noOcclusion().ignitedByLava());
    public static final Block TEAPOT = register("teapot", TeapotBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.TERRACOTTA_BROWN).strength(0.8F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.DECORATED_POT).noOcclusion());
    public static final Block TEA_CUP = register("tea_cup", TeaCupBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.TERRACOTTA_BROWN).strength(0.3F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.DECORATED_POT).noOcclusion()
                    .pushReaction(net.minecraft.world.level.material.PushReaction.POPPED));
    // Đợt 4: cây ăn quả
    public static final Block HANGING_POMELO = hanging("pomelo", () -> GDItems.POMELO, null, 1, 1, MapColor.COLOR_LIGHT_GREEN);
    public static final Block HANGING_LONGAN = hanging("longan", () -> GDItems.LONGAN, null, 2, 3, MapColor.COLOR_BROWN);
    public static final Block HANGING_TANGERINE = hanging("tangerine", () -> GDItems.TANGERINE, null, 1, 2, MapColor.COLOR_ORANGE);
    public static final Block HANGING_JACKFRUIT = register("hanging_jackfruit", p -> new HangingFruitBlock(() -> GDItems.JACKFRUIT, () -> GDItems.YOUNG_JACKFRUIT, FruitLeavesBlock.Hang.TRUNK, 1, 1, p),
            BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_LIGHT_GREEN).strength(0.8F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.WOOD).noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    public static final Block LONGAN_LEAVES = leaves("longan_leaves", FruitLeavesBlock.Hang.BELOW, () -> HANGING_LONGAN);
    public static final Block TANGERINE_LEAVES = leaves("tangerine_leaves", FruitLeavesBlock.Hang.BELOW, () -> HANGING_TANGERINE);
    public static final Block POMELO_LEAVES = leaves("pomelo_leaves", FruitLeavesBlock.Hang.BELOW, () -> HANGING_POMELO);
    public static final Block JACKFRUIT_LEAVES = leaves("jackfruit_leaves", FruitLeavesBlock.Hang.TRUNK, () -> HANGING_JACKFRUIT);
    public static final Block LONGAN_SAPLING = sapling("longan");
    public static final Block TANGERINE_SAPLING = sapling("tangerine");
    public static final Block POMELO_SAPLING = sapling("pomelo");
    public static final Block JACKFRUIT_SAPLING = sapling("jackfruit");
    public static final Block LONGAN_CRATE = crate("longan_crate");
    public static final Block TANGERINE_CRATE = crate("tangerine_crate");
    // Đợt 4b: thanh long leo giàn, sen
    public static final Block DRAGON_FRUIT_CROP = vine("dragon_fruit_crop", () -> GDItems.DRAGON_FRUIT_CUTTING, () -> GDItems.DRAGON_FRUIT);
    public static final Block LOTUS = register("lotus", LotusBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.PLANT).instabreak().sound(net.minecraft.world.level.block.sounds.BlockSoundSets.LILY_PAD).noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    // Đợt 5 (Overworld): ổi, hồ tiêu, nghệ, lá lốt
    public static final Block HANGING_GUAVA = hanging("guava", () -> GDItems.GUAVA, () -> GDItems.GREEN_GUAVA, 1, 2, MapColor.COLOR_LIGHT_GREEN);
    public static final Block GUAVA_LEAVES = leaves("guava_leaves", FruitLeavesBlock.Hang.BELOW, () -> HANGING_GUAVA);
    public static final Block GUAVA_SAPLING = sapling("guava");
    public static final Block GUAVA_CRATE = crate("guava_crate");
    public static final Block PEPPER_VINE = register("pepper_vine", p -> new PepperVineBlock(() -> GDItems.FRESH_PEPPERCORNS, p),
            BlockBehaviour.Properties.of().mapColor(MapColor.PLANT).strength(0.2F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.VINE).noCollision().noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    public static final Block BLACK_PEPPER_BAG = register("black_pepper_bag", Block::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WOOL.white()));
    public static final Block TURMERIC_CROP = crop("turmeric_crop", () -> GDItems.TURMERIC);
    public static final Block TURMERIC_CRATE = crate("turmeric_crate");
    public static final Block WHITE_RADISH_CROP = crop("white_radish_crop", () -> GDItems.WHITE_RADISH_SEEDS);
    public static final Block WHITE_RADISH_CRATE = crate("white_radish_crate");
    public static final Block LOLOT_CROP = register("lolot_crop", p -> new ShadeCropBlock(() -> GDItems.LOLOT_LEAF, () -> GDItems.LOLOT_LEAF, p),
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT));
    public static final Block LOLOT_CRATE = crate("lolot_crate");
    // Đợt 5 (Nether): lựu, linh chi, hoa tiêu
    public static final Block HANGING_POMEGRANATE = hanging("pomegranate", () -> GDItems.POMEGRANATE, null, 1, 2, MapColor.COLOR_PINK);
    public static final Block POMEGRANATE_LEAVES = register("pomegranate_leaves", p -> new FruitLeavesBlock(FruitLeavesBlock.Hang.BELOW, () -> HANGING_POMEGRANATE, p),
            fireproofLeaves(MapColor.WARPED_NYLIUM));
    public static final Block POMEGRANATE_SAPLING = register("pomegranate_sapling", p -> new NetherSaplingBlock(grower("pomegranate"), soil("pomegranate"), p), saplingProperties());
    public static final Block POMEGRANATE_CRATE = crate("pomegranate_crate");
    public static final Block LINGZHI = register("lingzhi", p -> new LingzhiBlock(() -> GDItems.LINGZHI, p),
            BlockBehaviour.Properties.of().mapColor(MapColor.COLOR_RED).strength(0.3F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.FUNGUS).noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    public static final Block LINGZHI_CRATE = crate("lingzhi_crate");
    public static final Block SICHUAN_PEPPER_BUSH = register("sichuan_pepper_bush", p -> new SichuanPepperBushBlock(() -> GDItems.SICHUAN_PEPPERCORNS, p),
            BlockBehaviour.Properties.of().mapColor(MapColor.PLANT).strength(0.2F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.SWEET_BERRY_BUSH).noCollision().noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    public static final Block SICHUAN_PEPPER_BAG = register("sichuan_pepper_bag", Block::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WOOL.white()));
    // Đợt 5 (The End): khế, hoa quỳnh, nấm tuyết
    public static final Block HANGING_STARFRUIT = hanging("starfruit", () -> GDItems.STARFRUIT, () -> GDItems.GREEN_STARFRUIT, 1, 2, MapColor.COLOR_YELLOW);
    public static final Block STARFRUIT_LEAVES = register("starfruit_leaves", p -> new FruitLeavesBlock(FruitLeavesBlock.Hang.BELOW, () -> HANGING_STARFRUIT, p),
            fireproofLeaves(MapColor.COLOR_PURPLE));
    public static final Block STARFRUIT_SAPLING = register("starfruit_sapling", p -> new NetherSaplingBlock(grower("starfruit"), soil("starfruit"), p), saplingProperties());
    public static final Block STARFRUIT_CRATE = crate("starfruit_crate");
    public static final Block EPIPHYLLUM = register("epiphyllum", p -> new EpiphyllumBlock(() -> GDItems.EPIPHYLLUM_FLOWER, p),
            BlockBehaviour.Properties.of().mapColor(MapColor.PLANT).strength(0.2F).lightLevel(EpiphyllumBlock::lightLevel).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.GRASS).noCollision().noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    public static final Block TREMELLA = register("tremella", p -> new TremellaBlock(() -> GDItems.TREMELLA, p),
            BlockBehaviour.Properties.of().mapColor(MapColor.SNOW).strength(0.3F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.FUNGUS).noCollision().noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    public static final Block TREMELLA_CRATE = crate("tremella_crate");
    // Tô trộn hoa quả lắc
    public static final Block MIXING_BOWL = register("mixing_bowl", MixingBowlBlock::new,
            BlockBehaviour.Properties.of().mapColor(MapColor.WOOD).strength(0.8F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.WOOD).noOcclusion().ignitedByLava());
    public static final BlockEntityType<MixingBowlBlockEntity> MIXING_BOWL_ENTITY = Registry.register(BuiltInRegistries.BLOCK_ENTITY_TYPE, GardenDelight.id("mixing_bowl"),
            FabricBlockEntityTypeBuilder.create(MixingBowlBlockEntity::new, MIXING_BOWL).build());
    // Chanh vàng, bơ của Cultural Delights (không cài mod đó thì hai khối này không dùng tới)
    public static final Block HANGING_LEMON = hanging("lemon", () -> cultural("lemon"), null, 2, 3, MapColor.COLOR_YELLOW);
    public static final Block HANGING_AVOCADO = hanging("avocado", () -> cultural("avocado"), null, 2, 3, MapColor.COLOR_GREEN);
    public static final Block BANANA_STALK = register("banana_stalk", BananaStalkBlock::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.GRASS));
    public static final Block BANANA_CANOPY = register("banana_canopy", BananaCanopyBlock::new,
            BlockBehaviour.Properties.ofFullCopy(Blocks.WHEAT).mapColor(MapColor.PLANT).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.GRASS));

    // Cây dại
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
    public static final Block WILD_BITTER_MELON = wild("wild_bitter_melon", MobEffects.HASTE, 6);
    public static final Block WILD_BOTTLE_GOURD = wild("wild_bottle_gourd", MobEffects.RESISTANCE, 6);
    public static final Block WILD_YARDLONG_BEANS = wild("wild_yardlong_beans", MobEffects.SPEED, 6);
    public static final Block WILD_PURPLE_SUGARCANE = wild("wild_purple_sugarcane", MobEffects.SPEED, 6);
    public static final Block WILD_TEA = wild("wild_tea", MobEffects.HASTE, 6);
    public static final Block WILD_DRAGON_FRUIT = wild("wild_dragon_fruit", MobEffects.FIRE_RESISTANCE, 6);
    public static final Block WILD_SESAME = wild("wild_sesame", MobEffects.SATURATION, 6);

    public static final Block WILD_WHITE_RADISH = wild("wild_white_radish", MobEffects.HASTE, 6);
    public static final Block WILD_TURMERIC = wild("wild_turmeric", MobEffects.REGENERATION, 6);
    public static final Block WILD_LOLOT = wild("wild_lolot", MobEffects.NIGHT_VISION, 6);

    // Thùng và bao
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
    public static final Block BITTER_MELON_CRATE = crate("bitter_melon_crate");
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

    private static ItemLike cultural(String item) {
        return BuiltInRegistries.ITEM.getValue(net.minecraft.resources.Identifier.fromNamespaceAndPath("culturaldelights", item));
    }

    /** Quả treo dưới tán, đi xuyên qua được như chồi cây đước. */
    private static Block hanging(String kind, Supplier<ItemLike> fruit, Supplier<ItemLike> green, int min, int max, MapColor color) {
        return register("hanging_" + kind, p -> new HangingFruitBlock(fruit, green, FruitLeavesBlock.Hang.BELOW, min, max, p),
                BlockBehaviour.Properties.of().mapColor(color).strength(0.2F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.SWEET_BERRY_BUSH).noCollision().noOcclusion().randomTicks().pushReaction(PushReaction.POPPED));
    }

    private static Block leaves(String name, FruitLeavesBlock.Hang hang, Supplier<Block> hanging) {
        return register(name, p -> new FruitLeavesBlock(hang, hanging, p), Blocks.leavesProperties(net.minecraft.world.level.block.sounds.BlockSoundSets.GRASS));
    }

    /** Cây non: mọc thành cây theo feature gardendelight:sapling/<loại>_tree (thấp hơn cây mọc tự nhiên một chút, với tới quả). */
    private static Block sapling(String kind) {
        return register(kind + "_sapling", p -> new SaplingBlock(grower(kind), p), saplingProperties());
    }

    private static net.minecraft.tags.TagKey<Block> soil(String kind) {
        return net.minecraft.tags.TagKey.create(Registries.BLOCK, GardenDelight.id(kind + "_grows_on"));
    }

    /** Lá của cây ở Nether, The End: màu riêng, không bắt lửa. */
    private static BlockBehaviour.Properties fireproofLeaves(MapColor color) {
        return BlockBehaviour.Properties.of().mapColor(color).strength(0.2F).randomTicks().sound(net.minecraft.world.level.block.sounds.BlockSoundSets.GRASS).noOcclusion()
                .isSuffocating((state, level, pos) -> false).isRedstoneConductor((state, level, pos) -> false).pushReaction(PushReaction.POPPED);
    }

    private static TreeGrower grower(String kind) {
        ResourceKey<net.minecraft.world.level.levelgen.feature.Feature> tree =
                ResourceKey.create(Registries.FEATURE, GardenDelight.id("sapling/" + kind + "_tree"));
        return new TreeGrower(WeightedList.of(tree), WeightedList.of(), WeightedList.of(), tree);
    }

    private static BlockBehaviour.Properties saplingProperties() {
        return BlockBehaviour.Properties.of().mapColor(MapColor.PLANT).noCollision().randomTicks().instabreak().sound(net.minecraft.world.level.block.sounds.BlockSoundSets.GRASS).pushReaction(PushReaction.POPPED);
    }

    private static Block crate(String name) {
        return register(name, Block::new, BlockBehaviour.Properties.ofFullCopy(Blocks.OAK_PLANKS).strength(2.0F, 3.0F).sound(net.minecraft.world.level.block.sounds.BlockSoundSets.WOOD));
    }

    private static Block register(String name, Function<BlockBehaviour.Properties, Block> factory, BlockBehaviour.Properties properties) {
        ResourceKey<Block> key = ResourceKey.create(Registries.BLOCK, GardenDelight.id(name));
        return Registry.register(BuiltInRegistries.BLOCK, key, factory.apply(properties.setId(key)));
    }

    public static void init() {
    }
}
