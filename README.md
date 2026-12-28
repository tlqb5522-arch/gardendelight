# Garden Delight (Fabric 26.3)

Addon cho Farmer's Delight Refabricated 26.3, thêm các cây còn thiếu trong bộ mod:
dứa, sắn, cải xoăn, dâu tây, chuối (cây cao 2 khối), rau muống, khoai môn, đậu xanh;
cây dại tương ứng, thùng/bao chứa và 15 món ăn (chè chuối, chè đậu xanh, xôi đậu xanh, canh khoai môn, rau muống xào tỏi, cơm chiên dứa...).

- Dữ liệu (công thức, loot, tag, worldgen, model) sinh bằng `tools/data.py`, tên hiển thị bằng `tools/lang.py`.
- Texture 16x16 sinh bằng `tools/tex_blocks.py`, `tools/tex_items.py` (một phần phối màu lại từ texture MIT của Farmer's Delight).
- Đợt 5 Overworld (ổi, hồ tiêu, nghệ, lá lốt): `tools/dot5_overworld.py` (dữ liệu, chạy lại được) và `tools/dot5_overworld_tex.py` (texture).
- Củ cải trắng: `tools/dot10_radish.py`, `tools/dot10_radish_tex.py`.
- Đợt 5 Nether (lựu, linh chi, hoa tiêu): `tools/dot5_nether.py`, `tools/dot5_nether_tex.py`; hàm dùng chung ở `tools/gdgen.py`.
- Đợt 6 (quả treo dưới tán, quả hỏng): `tools/dot6_hanging.py`, `tools/dot6_hanging_tex.py`, luôn chạy SAU các script đợt 5.
- Đợt 7 (quả xanh, chấm muối, gỏi): `tools/dot7_green.py`, `tools/dot7_green_tex.py`, chạy sau đợt 6. Mod khác thêm quả xanh vào thẻ `gardendelight:green_fruits`.
- Đợt 8 (muối tiêu, muối ớt, tô trộn, chanh vàng và bơ của Cultural): `tools/dot8_bowl.py`, `tools/dot8_bowl_tex.py`, chạy sau đợt 7.
- Trạm tô trộn kiểu Hands-on: `compat/diegesis` + `client/diegesis`, cần jar Diegesis trong `libs/` lúc build; không có thì bỏ qua phần này.
- Build: đặt `FarmersDelight-26.3-3.6.31+refabricated.jar` vào `libs/`, chạy `gradlew build`.
