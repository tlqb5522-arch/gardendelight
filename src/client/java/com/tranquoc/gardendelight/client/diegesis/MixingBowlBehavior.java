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

/** Phía máy khách của trạm tô trộn: vẽ tô theo trạng thái khối, mỗi lần tô đang cầm đổi chiều là một cái lắc. */
public final class MixingBowlBehavior implements StationBehavior {
    private BlockState shown;

    private MixingBowlBehavior(StationView view) {
    }

    public static void init() {
        DiegesisClient.registerBehavior(MixingBowlStation.TYPE.id(), MixingBowlBehavior::new);
    }

    @Override
    public void onSceneReady(StationView view) {
        this.shown = null;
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
        BlockState wanted = state.getValue(MixingBowlBlock.MIXED) ? state : GDBlocks.MIXING_BOWL.defaultBlockState();
        if (wanted == this.shown) return;
        this.shown = wanted;
        view.node("bowl").ifPresent(node -> node.setVisual(Visual.ofBlock(wanted)));
    }

    @Override
    public void onEvent(StationView view, SceneEvent event) {
        if (event instanceof SceneEvent.Shake shake && "bowl".equals(shake.node())) {
            view.sendAction(MixingBowlStation.ACTION_SHAKE, new CompoundTag());
        }
    }
}
