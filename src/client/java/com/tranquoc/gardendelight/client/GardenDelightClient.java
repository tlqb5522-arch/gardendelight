package com.tranquoc.gardendelight.client;

import net.fabricmc.api.ClientModInitializer;

// Lớp cắt (cutout) của cây khai báo trong model JSON ("render_type"), client không cần đăng ký gì thêm.
public class GardenDelightClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        com.tranquoc.gardendelight.GardenDelight.initDiegesis("com.tranquoc.gardendelight.client.diegesis.MixingBowlBehavior");
    }
}
