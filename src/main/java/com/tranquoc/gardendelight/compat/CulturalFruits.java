package com.tranquoc.gardendelight.compat;

import com.tranquoc.gardendelight.GardenDelight;
import com.tranquoc.gardendelight.registry.GDBlocks;
import net.fabricmc.fabric.api.resource.v1.ResourceLoader;
import net.fabricmc.fabric.api.resource.v1.pack.PackActivationType;
import net.fabricmc.loader.api.FabricLoader;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.level.block.state.properties.Property;

/**
 * Chanh vàng và bơ của Cultural Delights ra quả như các cây khác: hoa ở mặt dưới lá, quả treo bên dưới.
 * Gói dựng sẵn cultural_fruit đổi hình lá và khung cây; mixin CulturalFruitingLeavesMixin đổi cách lớn.
 */
public final class CulturalFruits {
    private CulturalFruits() {
    }

    public static void init() {
        FabricLoader loader = FabricLoader.getInstance();
        if (!loader.isModLoaded("culturaldelights")) return;
        ResourceLoader.registerBuiltinPack(GardenDelight.id("cultural_fruit"), loader.getModContainer("gardendelight").orElseThrow(), PackActivationType.ALWAYS_ENABLED);
    }

    private static Block fruitOf(BlockState leaves) {
        Identifier id = BuiltInRegistries.BLOCK.getKey(leaves.getBlock());
        return id.getPath().contains("avocado") ? GDBlocks.HANGING_AVOCADO : GDBlocks.HANGING_LEMON;
    }

    private static IntegerProperty age(BlockState leaves) {
        for (Property<?> property : leaves.getProperties()) {
            if (property instanceof IntegerProperty ints && property.getName().equals("age")) return ints;
        }
        throw new IllegalStateException("Lá không có age: " + leaves);
    }

    /** Dưới lá là ô trống và bốn ô cạnh ô đó chưa có quả. */
    public static boolean hasRoomBelow(LevelReader level, BlockPos pos, BlockState leaves) {
        BlockPos below = pos.below();
        if (!level.getBlockState(below).isAir()) return false;
        for (Direction direction : Direction.Plane.HORIZONTAL) {
            if (level.getBlockState(below.relative(direction)).is(fruitOf(leaves))) return false;
        }
        return true;
    }

    /** age 0 là lá, từ 1 trở lên coi như đang ra hoa. */
    public static void advance(BlockState leaves, ServerLevel level, BlockPos pos) {
        IntegerProperty age = age(leaves);
        boolean flowering = leaves.getValue(age) > 0;
        if (!hasRoomBelow(level, pos, leaves)) {
            if (flowering) level.setBlock(pos, leaves.setValue(age, 0), 2);
        } else if (!flowering) {
            level.setBlock(pos, leaves.setValue(age, 1), 2);
        } else {
            level.setBlockAndUpdate(pos.below(), fruitOf(leaves).defaultBlockState());
            level.setBlock(pos, leaves.setValue(age, 0), 2);
        }
    }
}
