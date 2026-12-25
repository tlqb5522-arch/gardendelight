package com.tranquoc.gardendelight.compat;

import java.util.Set;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.world.level.block.LeavesBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BlockStateProperties;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.level.block.state.properties.Property;
import org.jspecify.annotations.Nullable;

/** Độ chín để Jade hiện. Game so thuộc tính theo đúng đối tượng, nên quả của mod tự tạo "age" riêng thì Jade không nhận ra. */
public final class FruitRipeness {
    /** Quả chỉ có hai nấc (non, chín), Jade không có nấc nào khớp: quy về thang 0–2. */
    private static final Set<Identifier> TWO_STAGES = Set.of(thai("hanging_durian"), thai("papaya"));

    private FruitRipeness() {
    }

    private static Identifier thai(String path) {
        return Identifier.fromNamespaceAndPath("muffins_thaidelight", path);
    }

    /** Không dùng getValueOrElse(property, null): game không nhận giá trị mặc định null, khối không có property là văng lỗi. */
    private static @Nullable Comparable<?> own(BlockState state, Property<?> property) {
        return state.hasProperty(property) ? state.getValue(property) : null;
    }

    /** Giá trị của property trong state; null nghĩa là khối này không có hoặc không nên hiện. */
    public static @Nullable Comparable<?> get(BlockState state, Property<?> property) {
        if (state.getBlock() instanceof LeavesBlock) {   // lá chanh vàng, bơ: độ chín nằm ở quả treo, không phải ở lá
            boolean cultural = BuiltInRegistries.BLOCK.getKey(state.getBlock()).getNamespace().equals("culturaldelights");
            return cultural ? null : own(state, property);
        }
        Comparable<?> value = own(state, property);
        if (value != null) return value;
        for (Property<?> own : state.getProperties()) {
            if (own.equals(property)) return state.getValue(own);
            if (property == BlockStateProperties.AGE_2 && own instanceof IntegerProperty age && age.getName().equals("age")
                    && TWO_STAGES.contains(BuiltInRegistries.BLOCK.getKey(state.getBlock()))) {
                return state.getValue(age).equals(age.getPossibleValues().getLast()) ? 2 : 1;
            }
        }
        return null;
    }
}
