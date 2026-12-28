package com.tranquoc.gardendelight;

import com.tranquoc.gardendelight.registry.GDBlocks;
import com.tranquoc.gardendelight.registry.GDItems;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.biome.v1.BiomeModifications;
import net.fabricmc.fabric.api.biome.v1.BiomeSelectors;
import net.fabricmc.fabric.api.creativetab.v1.FabricCreativeModeTab;
import net.fabricmc.fabric.api.tag.convention.v2.ConventionalBiomeTags;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.tags.BiomeTags;
import net.minecraft.tags.TagKey;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.biome.Biome;
import net.minecraft.world.level.biome.Biomes;
import org.slf4j.LoggerFactory;
import net.minecraft.world.level.levelgen.GenerationStep;
import net.minecraft.world.level.levelgen.placement.PlacedFeature;
import vectorwing.farmersdelight.common.registry.ModBiomeModifiers;

// Garden Delight: thêm các cây còn thiếu trong bộ mod Farmer's Delight 26.3 (dứa, sắn, cải xoăn, dâu tây, chuối, rau muống, khoai môn, đậu xanh).
public class GardenDelight implements ModInitializer {
    public static final String MOD_ID = "gardendelight";
    public static final ResourceKey<CreativeModeTab> TAB = ResourceKey.create(Registries.CREATIVE_MODE_TAB, id("main"));

    public static Identifier id(String path) {
        return Identifier.fromNamespaceAndPath(MOD_ID, path);
    }

    @Override
    public void onInitialize() {
        GDBlocks.init();
        GDItems.init();
        com.tranquoc.gardendelight.compat.OceansCompost.init();
        com.tranquoc.gardendelight.compat.CulturalFruits.init();
        initDiegesis("com.tranquoc.gardendelight.compat.diegesis.MixingBowlStation");
        com.tranquoc.gardendelight.advancement.GDTriggers.init();
        net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents.END_SERVER_TICK.register(com.tranquoc.gardendelight.advancement.GDTriggers::onServerTick);
        net.fabricmc.fabric.api.event.player.UseBlockCallback.EVENT.register(com.tranquoc.gardendelight.block.LotusBlock::onUseBlock);
        Registry.register(BuiltInRegistries.CREATIVE_MODE_TAB, TAB, FabricCreativeModeTab.builder()
                .title(Component.translatable("itemGroup.gardendelight"))
                .icon(() -> new ItemStack(GDItems.DRAGON_FRUIT))
                .displayItems((parameters, output) -> GDItems.ALL.forEach(output::accept))
                .build());

        // Cây dại: nhiệt độ min/max theo nhiệt độ gốc của quần xã (đồng bằng 0,8; rừng rậm 0,95; xavan 2,0; taiga 0,25)
        wild("wild_cassava", 0.9F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_banana", 0.9F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_kale", -0.5F, 0.4F, BiomeTags.IS_TAIGA);
        wild("wild_strawberries", 0.5F, 0.8F, BiomeTags.IS_FOREST);
        wild("wild_water_spinach", 0.5F, 1.0F, ConventionalBiomeTags.IS_SWAMP);
        wild("wild_taro", 0.5F, 1.0F, ConventionalBiomeTags.IS_SWAMP);
        wild("wild_mung_beans", 0.7F, 1.0F, ConventionalBiomeTags.IS_PLAINS);
        wild("wild_water_spinach_river", 0.5F, 1.0F, BiomeTags.IS_RIVER);
        wild("wild_coriander", 0.5F, 1.0F, ConventionalBiomeTags.IS_PLAINS);
        wild("wild_green_onion", 0.3F, 0.9F, ConventionalBiomeTags.IS_PLAINS);
        wild("wild_water_celery", 0.5F, 1.0F, ConventionalBiomeTags.IS_SWAMP);
        wild("wild_water_celery_river", 0.5F, 1.0F, BiomeTags.IS_RIVER);
        wild("wild_mustard_greens", 0.2F, 0.8F, BiomeTags.IS_FOREST);
        wild("wild_perilla", 0.5F, 1.0F, BiomeTags.IS_FOREST);
        wild("wild_vietnamese_coriander", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_mint", 0.5F, 1.0F, BiomeTags.IS_RIVER);
        wild("wild_culantro", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_luffa", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_bitter_melon", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_bottle_gourd", 0.5F, 1.0F, ConventionalBiomeTags.IS_SWAMP);
        wild("wild_yardlong_beans", 0.7F, 2.0F, ConventionalBiomeTags.IS_PLAINS);
        wild("wild_purple_sugarcane", 0.8F, 2.0F, ConventionalBiomeTags.IS_SAVANNA);
        wild("wild_tea", 0.3F, 1.0F, ConventionalBiomeTags.IS_MOUNTAIN_SLOPE);
        tree("jackfruit", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        tree("longan", 0.6F, 1.0F, BiomeTags.IS_FOREST);
        tree("pomelo", 0.6F, 1.0F, BiomeTags.IS_FOREST);
        tree("tangerine", 0.7F, 1.0F, ConventionalBiomeTags.IS_PLAINS);
        // Đợt 5 (Nether): lựu ở Rừng đỏ thẫm, linh chi ở Rừng kì dị, hoa tiêu ở Châu thổ đá bazan
        dimension("trees_pomegranate", Biomes.CRIMSON_FOREST);
        dimension("patch_lingzhi", Biomes.WARPED_FOREST);
        dimension("patch_sichuan_pepper", Biomes.BASALT_DELTAS);
        // Đợt 5 (The End): khế, hoa quỳnh ở đảo ngoài; nấm tuyết bám cây Chorus và Thành phố End
        for (ResourceKey<Biome> island : java.util.List.of(Biomes.END_HIGHLANDS, Biomes.END_MIDLANDS)) {
            dimension("trees_starfruit", island);
            dimension("patch_epiphyllum", island);
            dimension("patch_tremella", island);
        }
        // Đợt 5: ổi ở xavan và rừng rậm, nghệ và hồ tiêu ở rừng rậm, lá lốt dưới tán rừng
        tree("guava", 0.9F, 2.0F, ConventionalBiomeTags.IS_SAVANNA);
        tree("guava", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_white_radish", 0.2F, 0.9F, ConventionalBiomeTags.IS_PLAINS);
        wild("wild_turmeric", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("pepper_vine", 0.8F, 2.0F, BiomeTags.IS_JUNGLE);
        wild("wild_lolot", 0.6F, 1.0F, BiomeTags.IS_FOREST);
        wild("lotus", 0.5F, 2.0F, ConventionalBiomeTags.IS_SWAMP);
        wild("wild_dragon_fruit", 1.0F, 2.0F, ConventionalBiomeTags.IS_SAVANNA);
        wild("wild_sesame", 1.0F, 2.0F, BiomeTags.IS_SAVANNA);
    }

    private static void tree(String kind, float minTemp, float maxTemp, TagKey<Biome> biomes) {
        BiomeModifications.addFeature(new ModBiomeModifiers.FDBiomeSelector(minTemp, maxTemp, biomes, null),
                GenerationStep.Decoration.VEGETAL_DECORATION,
                ResourceKey.create(Registries.PLACED_FEATURE, id("trees_" + kind)));
    }

    private static void dimension(String placed, ResourceKey<Biome> biome) {
        BiomeModifications.addFeature(BiomeSelectors.includeByKey(biome), GenerationStep.Decoration.VEGETAL_DECORATION,
                ResourceKey.create(Registries.PLACED_FEATURE, id(placed)));
    }

    /** Gọi init() của lớp nối với Diegesis; không cài Diegesis, hoặc bản build không kèm phần đó, thì tô trộn dùng kiểu nhấn chuột thường. */
    public static void initDiegesis(String className) {
        if (!net.fabricmc.loader.api.FabricLoader.getInstance().isModLoaded("diegesis")) return;
        try {
            Class.forName(className).getMethod("init").invoke(null);
        } catch (ReflectiveOperationException | LinkageError e) {
            LoggerFactory.getLogger("gardendelight").warn("Không nối được tô trộn với Diegesis", e);
        }
    }

    private static void wild(String placed, float minTemp, float maxTemp, TagKey<Biome> biomes) {
        BiomeModifications.addFeature(new ModBiomeModifiers.FDBiomeSelector(minTemp, maxTemp, biomes, null),
                GenerationStep.Decoration.VEGETAL_DECORATION,
                ResourceKey.create(Registries.PLACED_FEATURE, id("patch_" + placed)));
    }
}
