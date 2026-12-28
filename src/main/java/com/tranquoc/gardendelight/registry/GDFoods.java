package com.tranquoc.gardendelight.registry;

import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.component.Consumable;
import net.minecraft.world.item.component.Consumables;
import net.minecraft.world.item.consume_effects.ApplyStatusEffectsConsumeEffect;
import vectorwing.farmersdelight.common.FoodValues;
import vectorwing.farmersdelight.common.registry.ModEffects;

// Giá trị dinh dưỡng theo thang của Farmer's Delight.
public final class GDFoods {
    private GDFoods() {
    }

    // Nông sản ăn sống
    public static final FoodProperties PINEAPPLE_SLICE = food(2, 0.3F);
    public static final FoodProperties KALE = food(2, 0.4F);
    public static final FoodProperties STRAWBERRY = food(2, 0.3F);
    public static final FoodProperties BANANA = food(3, 0.4F);
    public static final FoodProperties WATER_SPINACH = food(1, 0.3F);

    // Món ăn
    public static final FoodProperties BOILED_CASSAVA = food(6, 0.6F);
    public static final FoodProperties CASSAVA_CAKE = food(7, 0.7F);
    public static final FoodProperties KALE_CHIPS = food(3, 0.3F);
    public static final FoodProperties KALE_SALAD = food(6, 0.6F);
    public static final FoodProperties STRAWBERRY_JAM = food(4, 0.4F);
    public static final FoodProperties FRUIT_SMOOTHIE = food(5, 0.5F);
    public static final FoodProperties FRIED_BANANA = food(6, 0.6F);
    public static final FoodProperties BANANA_CHE = food(8, 0.7F);
    public static final FoodProperties STIR_FRIED_WATER_SPINACH = food(7, 0.6F);
    public static final FoodProperties TARO_SOUP = food(10, 0.8F);
    public static final FoodProperties MUNG_BEAN_CHE = food(8, 0.7F);
    public static final FoodProperties STICKY_RICE_WITH_MUNG_BEANS = food(10, 0.8F);
    public static final FoodProperties MUNG_BEAN_CAKE = food(4, 0.5F);
    public static final FoodProperties PINEAPPLE_JUICE = food(2, 0.2F);

    // Đợt 1
    public static final FoodProperties CORIANDER = food(1, 0.2F);
    public static final FoodProperties PERILLA = food(1, 0.2F);
    public static final FoodProperties MUSTARD_GREENS = food(2, 0.4F);
    public static final FoodProperties MUSTARD_GREENS_SOUP = food(8, 0.7F);
    public static final FoodProperties BEEF_PHO = food(14, 0.8F);
    public static final FoodProperties FRESH_SPRING_ROLLS = food(6, 0.6F);
    public static final FoodProperties GREEN_ONION_OMELETTE = food(6, 0.6F);
    public static final FoodProperties CHICKEN_HERB_SALAD = food(8, 0.7F);
    public static final FoodProperties STIR_FRIED_WATER_CELERY = food(7, 0.6F);
    public static final FoodProperties CULANTRO = food(1, 0.2F);
    public static final FoodProperties CANH_CHUA = food(12, 0.8F);
    // Đợt 2
    public static final FoodProperties YARDLONG_BEANS = food(2, 0.3F);
    public static final FoodProperties LUFFA_SOUP = food(8, 0.7F);
    public static final FoodProperties BITTER_MELON_SOUP = food(10, 0.8F);
    public static final FoodProperties BOTTLE_GOURD_SOUP = food(9, 0.7F);
    public static final FoodProperties STIR_FRIED_BOTTLE_GOURD = food(8, 0.7F);
    public static final FoodProperties STIR_FRIED_YARDLONG_BEANS = food(10, 0.8F);
    // Đợt 3
    public static final FoodProperties SUGARCANE_JUICE = food(3, 0.3F);
    public static final FoodProperties GREEN_TEA = new FoodProperties.Builder().nutrition(1).saturationModifier(0.2F).alwaysEdible().build();
    public static final FoodProperties ICED_TEA = new FoodProperties.Builder().nutrition(1).saturationModifier(0.2F).alwaysEdible().build();
    public static final FoodProperties CUP_OF_TEA = new FoodProperties.Builder().nutrition(1).saturationModifier(0.3F).alwaysEdible().build();
    // Đợt 4
    public static final FoodProperties LYCHEE = food(2, 0.3F);
    public static final FoodProperties LONGAN = food(2, 0.3F);
    public static final FoodProperties ORANGE = food(4, 0.4F);
    public static final FoodProperties TANGERINE = food(3, 0.3F);
    public static final FoodProperties POMELO_SEGMENT = food(2, 0.3F);
    public static final FoodProperties JACKFRUIT_PODS = food(3, 0.4F);
    public static final FoodProperties ORANGE_JUICE = food(3, 0.4F);
    public static final FoodProperties DRIED_LYCHEE = food(3, 0.5F);
    public static final FoodProperties DRIED_JACKFRUIT = food(4, 0.5F);
    public static final FoodProperties LONGAN_SWEET_SOUP = food(8, 0.6F);
    public static final FoodProperties POMELO_SALAD = food(9, 0.7F);
    // Đợt 4b
    public static final FoodProperties DRAGON_FRUIT = food(3, 0.4F);
    public static final FoodProperties DRAGON_FRUIT_SMOOTHIE = food(4, 0.5F);
    public static final FoodProperties LOTUS_ROOT = food(2, 0.3F);
    public static final FoodProperties LOTUS_SEEDS = food(1, 0.2F);
    public static final FoodProperties LOTUS_SEED_SWEET_SOUP = food(8, 0.7F);
    public static final FoodProperties LOTUS_LEAF_RICE = food(12, 0.8F);
    public static final FoodProperties STIR_FRIED_LOTUS_ROOT = food(9, 0.7F);
    public static final FoodProperties SESAME_CANDY = food(4, 0.4F);

    // Đợt 5
    public static final FoodProperties GUAVA = food(3, 0.4F);
    public static final FoodProperties GUAVA_SLICES = food(1, 0.3F);
    public static final FoodProperties GUAVA_WITH_PEPPER_SALT = food(4, 0.5F);
    public static final FoodProperties DRIED_GUAVA = food(3, 0.5F);
    public static final FoodProperties GUAVA_TART = food(7, 0.6F);
    public static final FoodProperties GUAVA_POPSICLE = food(4, 0.3F);
    public static final FoodProperties GUAVA_JAM = food(4, 0.4F);
    public static final FoodProperties GUAVA_JUICE = food(3, 0.4F);
    public static final FoodProperties GUAVA_SMOOTHIE = food(5, 0.5F);
    public static final FoodProperties GUAVA_SALAD = food(9, 0.7F);
    public static final FoodProperties GUAVA_GLAZED_CHICKEN = food(12, 0.8F);
    public static final FoodProperties BLACK_PEPPER_BEEF = food(12, 0.8F);
    public static final FoodProperties BRAISED_PEPPER_FISH = food(10, 0.8F);
    public static final FoodProperties WHITE_RADISH = food(2, 0.4F);
    public static final FoodProperties WHITE_RADISH_SLICES = food(1, 0.3F);
    public static final FoodProperties RADISH_PORK_SOUP = food(9, 0.7F);
    public static final FoodProperties RADISH_BEEF_STEW = food(13, 0.8F);
    public static final FoodProperties TURMERIC_CHICKEN_CURRY = food(14, 0.8F);
    public static final FoodProperties BANH_XEO = food(11, 0.7F);
    public static final FoodProperties GOLDEN_MILK = food(4, 0.5F);
    public static final FoodProperties BEEF_IN_LOLOT = food(6, 0.7F);
    public static final FoodProperties LOLOT_SOUP = food(9, 0.7F);
    public static final FoodProperties LOLOT_OMELETTE = food(6, 0.6F);
    public static final FoodProperties GUAVA_LEAF_TEA = new FoodProperties.Builder().nutrition(1).saturationModifier(0.2F).alwaysEdible().build();

    public static final Consumable GUAVA_JUICE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 0)))
            .build();
    public static final Consumable GUAVA_SMOOTHIE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.SPEED, 1200, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 100, 0)))
            .build();
    // Trà lá ổi: chữa đau bụng — gỡ Độc, Đói, Choáng.
    public static final Consumable GUAVA_LEAF_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new net.minecraft.world.item.consume_effects.RemoveStatusEffectsConsumeEffect(net.minecraft.core.HolderSet.direct(
                    MobEffects.POISON, MobEffects.HUNGER, MobEffects.NAUSEA)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, 1200, 0, false, false)))
            .build();
    public static final Consumable GOLDEN_MILK_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 300, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, 2400, 0, false, false)))
            .build();
    public static final Consumable GUAVA_POPSICLE_COLD = Consumables.defaultFood()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.FIRE_RESISTANCE, 300, 0)))
            .build();

    // Đợt 5 (Nether)
    public static final FoodProperties POMEGRANATE_SEEDS = food(2, 0.4F);
    public static final FoodProperties POMEGRANATE_JUICE = food(3, 0.4F);
    public static final FoodProperties POMEGRANATE_JAM = food(4, 0.4F);
    public static final FoodProperties POMEGRANATE_CHE = food(8, 0.7F);
    public static final FoodProperties POMEGRANATE_SALAD = food(8, 0.7F);
    public static final FoodProperties POMEGRANATE_GLAZED_PORK = food(13, 0.8F);
    public static final FoodProperties LINGZHI_CHICKEN_SOUP = food(12, 0.9F);
    public static final FoodProperties DAN_DAN_NOODLES = food(14, 0.8F);
    public static final FoodProperties SICHUAN_CHICKEN = food(12, 0.8F);
    public static final FoodProperties SICHUAN_HOTPOT = food(16, 0.9F);
    public static final FoodProperties SICHUAN_SKEWER = food(7, 0.7F);
    public static final FoodProperties LINGZHI_TEA = new FoodProperties.Builder().nutrition(1).saturationModifier(0.3F).alwaysEdible().build();

    public static final Consumable POMEGRANATE_JUICE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.FIRE_RESISTANCE, 1200, 0)))
            .build();
    // Tiêu làm tỉnh táo nhanh tay (Đào nhanh), ớt làm nóng người nhanh chân (Tốc độ).
    public static final Consumable PEPPER_DIP = Consumables.defaultFood().consumeSeconds(0.8F)
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.HASTE, 600, 0))).build();
    public static final Consumable CHILI_DIP = Consumables.defaultFood().consumeSeconds(0.8F)
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.SPEED, 600, 0))).build();

    /** Hoa quả lắc: mỗi loại quả thêm 1 phút hiệu ứng; từ 3 loại trở lên được thêm Hồi phục. */
    public static Consumable shakenFruit(boolean chili, int kinds) {
        Consumable.Builder builder = Consumables.defaultFood()
                .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.NOURISHMENT, FoodValues.MEDIUM_DURATION, 0, false, false)))
                .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(chili ? MobEffects.SPEED : MobEffects.HASTE, 1200 * kinds, 0)));
        if (kinds >= 3) builder.onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 0)));
        return builder.build();
    }

    // Linh chi: bồi bổ — thêm tim Hấp thụ và Hồi phục.
    public static final Consumable LINGZHI_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.ABSORPTION, 2400, 0)))
            .build();
    public static final Consumable LINGZHI_SOUP_EFFECT = Consumables.defaultFood()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.NOURISHMENT, FoodValues.LONG_DURATION, 0, false, false)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.ABSORPTION, 3600, 1)))
            .build();

    // Đợt 5 (The End)
    public static final FoodProperties STARFRUIT = food(4, 0.3F);
    public static final FoodProperties STARFRUIT_SLICES = food(2, 0.3F);
    public static final FoodProperties STARFRUIT_JUICE = food(3, 0.4F);
    public static final FoodProperties STARFRUIT_JAM = food(4, 0.4F);
    public static final FoodProperties STARFRUIT_FISH_SOUP = food(12, 0.8F);
    public static final FoodProperties STARFRUIT_BEEF = food(13, 0.8F);
    public static final FoodProperties EPIPHYLLUM_SOUP = food(10, 0.7F);
    public static final FoodProperties EPIPHYLLUM_EGGS = food(8, 0.7F);
    public static final FoodProperties TREMELLA_CHE = food(9, 0.7F);
    public static final FoodProperties TREMELLA_CHICKEN_SOUP = food(13, 0.9F);
    public static final FoodProperties TREMELLA_SALAD = food(9, 0.7F);
    public static final FoodProperties STARLIGHT_CHE = food(10, 0.8F);

    // Khế nhảy cao, hoa quỳnh nhìn trong đêm, nấm tuyết rơi nhẹ như tuyết
    public static final Consumable STARFRUIT_JUICE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.JUMP_BOOST, 1200, 0)))
            .build();
    public static final Consumable EPIPHYLLUM_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 3600, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, 1200, 0, false, false)))
            .build();
    public static final Consumable EPIPHYLLUM_SOUP_EFFECT = Consumables.defaultFood()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, FoodValues.MEDIUM_DURATION, 0, false, false)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 2400, 0)))
            .build();
    public static final Consumable TREMELLA_CHE_EFFECT = Consumables.defaultFood()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, FoodValues.MEDIUM_DURATION, 0, false, false)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 1200, 0)))
            .build();
    public static final Consumable STARLIGHT_CHE_EFFECT = Consumables.defaultFood()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.JUMP_BOOST, 3600, 1)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 3600, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, 3600, 0)))
            .build();

    // Quả xanh
    public static final FoodProperties GREEN_GUAVA = food(2, 0.2F);
    public static final FoodProperties SLICED_GREEN_FRUIT = food(1, 0.2F);
    public static final FoodProperties GREEN_FRUIT_WITH_PEPPER_SALT = food(5, 0.5F);
    public static final FoodProperties GREEN_FRUIT_WITH_CHILI_SALT = food(5, 0.5F);
    public static final FoodProperties SHAKEN_FRUIT = food(8, 0.6F);
    public static final FoodProperties GREEN_FRUIT_SALAD = food(9, 0.7F);
    public static final FoodProperties YOUNG_JACKFRUIT_SALAD = food(10, 0.7F);

    // Chè ngọt ấm bụng: hiệu ứng Dễ chịu (Comfort) của Farmer's Delight
    public static final Consumable COMFORT_MEDIUM = Consumables.defaultFood()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, FoodValues.MEDIUM_DURATION, 0, false, false)))
            .build();
    public static final Consumable SMOOTHIE = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.SPEED, 1200, 0)))
            .build();
    public static final Consumable PINEAPPLE_JUICE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 100, 0)))
            .build();

    public static final Consumable SUGARCANE_JUICE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.SPEED, 1200, 0)))
            .build();
    public static final Consumable GREEN_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.HASTE, 2400, 0)))
            .build();
    public static final Consumable ICED_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.HASTE, 1200, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.FIRE_RESISTANCE, 600, 0)))
            .build();
    public static final Consumable CUP_OF_GREEN_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.HASTE, 3600, 0)))
            .build();
    public static final Consumable CUP_OF_OOLONG_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.HASTE, 2400, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 0)))
            .build();
    public static final Consumable CUP_OF_BLACK_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, 2400, 0, false, false)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.HASTE, 1200, 0)))
            .build();
    public static final Consumable ORANGE_JUICE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 0)))
            .build();
    // Trà khổ qua: "mát gan, giải độc" — gỡ các hiệu ứng xấu thường gặp, thêm Dễ chịu.
    public static final Consumable CUP_OF_BITTER_MELON_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new net.minecraft.world.item.consume_effects.RemoveStatusEffectsConsumeEffect(net.minecraft.core.HolderSet.direct(
                    MobEffects.POISON, MobEffects.HUNGER, MobEffects.NAUSEA, MobEffects.WEAKNESS, MobEffects.SLOWNESS, MobEffects.MINING_FATIGUE)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, 1200, 0, false, false)))
            .build();
    public static final Consumable CUP_OF_LOTUS_TEA_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(ModEffects.COMFORT, 3600, 0, false, false)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.REGENERATION, 200, 0)))
            .build();
    public static final Consumable DRAGON_FRUIT_SMOOTHIE_DRINK = Consumables.defaultDrink()
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.SPEED, 1200, 0)))
            .onConsume(new ApplyStatusEffectsConsumeEffect(new MobEffectInstance(MobEffects.JUMP_BOOST, 1200, 0)))
            .build();

    private static FoodProperties food(int nutrition, float saturation) {
        return new FoodProperties.Builder().nutrition(nutrition).saturationModifier(saturation).build();
    }
}
