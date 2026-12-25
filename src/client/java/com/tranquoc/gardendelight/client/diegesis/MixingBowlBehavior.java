package com.tranquoc.gardendelight.client.diegesis;

import com.pockyl.diegesis.api.client.DiegesisClient;
import com.pockyl.diegesis.api.client.StationBehavior;
import com.pockyl.diegesis.api.client.StationView;
import com.pockyl.diegesis.api.event.SceneEvent;
import com.pockyl.diegesis.api.scene.Visual;
import com.pockyl.diegesis.api.state.SlotRef;
import com.tranquoc.gardendelight.block.MixingBowlBlock;
import com.tranquoc.gardendelight.compat.diegesis.MixingBowlStation;
import com.tranquoc.gardendelight.registry.GDBlocks;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.level.block.state.BlockState;

/**
 * Phía máy khách của trạm tô trộn. Giữ chuột trong tô là hai thìa thay nhau múc lên đổ xuống liên tục, quả nảy theo;
 * thả ra thì dừng. Người đứng xem thấy cùng động tác nhờ trạng thái SPOONS của khối.
 */
public final class MixingBowlBehavior implements StationBehavior {
    /** Số tick giữa hai lần báo máy chủ khi đang giữ chuột. */
    private static final int SEND_EVERY = 10;
    private static final float BEATS_PER_SECOND = 1.7F;
    private static final float REST_TILT = 20.0F;
    private BlockState shown;
    private boolean held;
    private boolean moving;
    private int untilSend;
    private float strength;
    private float phase;

    private MixingBowlBehavior(StationView view) {
    }

    public static void init() {
        DiegesisClient.registerBehavior(MixingBowlStation.TYPE.id(), MixingBowlBehavior::new);
    }

    @Override
    public void onSceneReady(StationView view) {
        this.shown = null;
        this.held = false;
        this.refresh(view);
    }

    @Override
    public void onClose(StationView view) {
        this.held = false;
    }

    @Override
    public void tick(StationView view) {
        boolean ready = this.refresh(view);
        if (!ready) this.held = false;
        if (this.held && --this.untilSend <= 0) this.send(view);
    }

    private void send(StationView view) {
        this.untilSend = SEND_EVERY;
        view.sendAction(MixingBowlStation.ACTION_MIX, new CompoundTag());
    }

    /** Lúc chưa trộn xong, nguyên liệu thật nằm ở các ô trong cảnh nên tô vẽ rỗng; xong thì vẽ tô đầy. Trả về: đủ đồ để trộn chưa. */
    private boolean refresh(StationView view) {
        BlockState state = view.level().getBlockState(view.pos());
        if (!state.is(GDBlocks.MIXING_BOWL)) return false;
        boolean mixed = state.getValue(MixingBowlBlock.MIXED);
        boolean ready = !mixed && state.getValue(MixingBowlBlock.FRUITS) >= 2 && filled(view, MixingBowlStation.SALT) && filled(view, MixingBowlStation.SPICE);
        this.moving = this.held || state.getValue(MixingBowlBlock.SPOONS) != 0;
        // Chưa đủ đồ thì vùng trộn tắt, bấm xuyên qua tới các ô quả
        view.node("work").ifPresent(node -> node.setEnabled(ready));
        BlockState wanted = (mixed ? state : GDBlocks.MIXING_BOWL.defaultBlockState()).setValue(MixingBowlBlock.SPOONS, MixingBowlBlock.NO_SPOONS);
        if (wanted != this.shown) {
            this.shown = wanted;
            view.node("bowl").ifPresent(node -> node.setVisual(Visual.ofBlock(wanted)));
        }
        return ready;
    }

    private static boolean filled(StationView view, String group) {
        return !view.state().getItem(SlotRef.of(group)).isEmpty();
    }

    @Override
    public void frame(StationView view, float deltaSeconds) {
        float step = Math.min(deltaSeconds, 0.1F);
        this.strength = this.moving ? Math.min(1.0F, this.strength + step * 5.0F) : Math.max(0.0F, this.strength - step * 4.0F);
        this.phase = this.strength > 0.0F ? (this.phase + step * BEATS_PER_SECOND * (float) (Math.PI * 2.0)) % (float) (Math.PI * 2.0) : 0.0F;
        this.spoon(view, "spoon_left", 1.0F, this.phase);
        this.spoon(view, "spoon_right", -1.0F, this.phase + (float) Math.PI);
        for (int i = 0; i < 4; i++) {
            // Quả bên nào nảy theo thìa bên đó, chậm hơn một chút
            float lift = this.strength * 3.0F * Math.max(0.0F, (float) Math.sin(this.phase - 0.5F + (i % 2 == 0 ? 0.0F : Math.PI)));
            view.node("fruit_" + i).ifPresent(node -> node.moveTo(0.0F, lift, 0.0F, 0.0F));
        }
    }

    /** side: 1 là thìa bên +x, -1 là bên kia. Thìa cắm xuống, múc vào giữa rồi hất lên, cán ngả ra ngoài. */
    private void spoon(StationView view, String id, float side, float at) {
        float up = this.strength * Math.max(0.0F, (float) Math.sin(at));
        float in = this.strength * Math.max(0.0F, (float) Math.sin(at + 0.7F));
        view.node(id).ifPresent(node -> {
            node.moveTo(-side * 1.8F * in, 5.0F * up, 0.0F, 0.0F);
            node.rotateTo(0.0F, 0.0F, -side * (REST_TILT + 22.0F * up), 0.0F);
        });
    }

    @Override
    public void onEvent(StationView view, SceneEvent event) {
        if (!(event instanceof SceneEvent.Stroke stroke) || !"work".equals(stroke.node())) return;
        if (stroke.phase() == SceneEvent.Stroke.Phase.START) {
            this.held = true;
            this.moving = true;
            this.send(view);
        } else if (stroke.phase() == SceneEvent.Stroke.Phase.END) {
            this.held = false;
        }
    }
}
