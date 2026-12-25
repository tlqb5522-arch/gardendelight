package com.tranquoc.gardendelight.mixin;

import com.tranquoc.gardendelight.compat.FruitRipeness;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.Property;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** Jade: hiện độ chín ở quả treo thay vì ở lá. Không cài Jade thì mixin này bị bỏ qua. */
@Pseudo
@Mixin(targets = "snownee.jade.addon.vanilla.CropProgressProvider")
public abstract class JadeCropProgressMixin {
    @Redirect(method = "appendTooltip", require = 0, at = @At(value = "INVOKE",
            target = "Lnet/minecraft/world/level/block/state/BlockState;hasProperty(Lnet/minecraft/world/level/block/state/properties/Property;)Z"))
    private boolean gardendelight$hasRipeness(BlockState state, Property<?> property) {
        return FruitRipeness.get(state, property) != null;
    }

    @Redirect(method = "appendTooltip", require = 0, at = @At(value = "INVOKE",
            target = "Lnet/minecraft/world/level/block/state/BlockState;getValue(Lnet/minecraft/world/level/block/state/properties/Property;)Ljava/lang/Comparable;"))
    private Comparable<?> gardendelight$ripeness(BlockState state, Property<?> property) {
        Comparable<?> value = FruitRipeness.get(state, property);
        return value != null ? value : state.getValue(property);
    }
}
