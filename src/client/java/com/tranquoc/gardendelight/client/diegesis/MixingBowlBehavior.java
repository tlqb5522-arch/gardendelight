package com.tranquoc.gardendelight.client.diegesis;

import com.pockyl.diegesis.api.client.DiegesisClient;
import com.pockyl.diegesis.api.client.StationBehavior;
import com.pockyl.diegesis.api.client.StationView;
import com.pockyl.diegesis.api.event.SceneEvent;
import com.pockyl.diegesis.api.scene.Visual;
import com.tranquoc.gardendelight.block.MixingBowlBlock;
import com.tranquoc.gardendelight.compat.diegesis.MixingBowlStation;
import com.tranquoc.gardendelight.registry.GDBlocks;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.level.block.state.BlockState;

/** Phía máy khách của trạm tô trộn: vẽ tô theo trạng thái khối, mỗi lần tô đang cầm đổi chiều (hoặc một lần nhấn vào thìa) là một cái lắc. Thìa quay mượt theo nấc SPOON của khối. */
public final class MixingBowlBehavior implements StationBehavior {
    private static final float DEGREES_PER_SECOND = 900.0F;
    private BlockState shown;
    private int spoonStep = -1;
    private float spoonAngle;
    private float spoonTarget;

    private MixingBowlBehavior(StationView view) {
    }

    public static void init() {
        DiegesisClient.registerBehavior(MixingBowlStation.TYPE.id(), MixingBowlBehavior::new);
    }

    @Override
    public void onSceneReady(StationView view) {
        this.shown = null;
        this.spoonStep = -1;
        this.refresh(view);
    }

    @Override
    public void tick(StationView view) {
        this.refresh(view);
    }

    /** Lúc chưa trộn, nguyên liệu thật nằm ở các ô trong cảnh nên tô vẽ rỗng; trộn xong thì vẽ tô đầy. */
    private void refresh(StationView view) {
        BlockState state = view.level().getBlockState(view.pos());
        if (!state.is(GDBlocks.MIXING_BOWL)) return;
        int step = state.getValue(MixingBowlBlock.SPOON) % 8;
        if (this.spoonStep < 0) this.spoonAngle = this.spoonTarget = step * 45.0F;
        else this.spoonTarget += Math.floorMod(step - this.spoonStep, 8) * 45.0F;
        this.spoonStep = step;
        BlockState wanted = (state.getValue(MixingBowlBlock.MIXED) ? state : GDBlocks.MIXING_BOWL.defaultBlockState()).setValue(MixingBowlBlock.SPOON, MixingBowlBlock.NO_SPOON);
        if (wanted == this.shown) return;
        this.shown = wanted;
        view.node("bowl").ifPresent(node -> node.setVisual(Visual.ofBlock(wanted)));
    }

    @Override
    public void frame(StationView view, float deltaSeconds) {
        this.spoonAngle = Math.min(this.spoonTarget, this.spoonAngle + DEGREES_PER_SECOND * deltaSeconds);
        view.node("spoon").ifPresent(node -> node.rotateTo(0.0F, this.spoonAngle, 0.0F, 0.0F));
    }

    @Override
    public void onEvent(StationView view, SceneEvent event) {
        boolean shaken = event instanceof SceneEvent.Shake shake && "bowl".equals(shake.node());
        boolean stirred = event instanceof SceneEvent.Click click && "spoon".equals(click.node());
        if (shaken || stirred) {
            view.sendAction(MixingBowlStation.ACTION_SHAKE, new CompoundTag());
        }
    }
}
