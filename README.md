# Garden Delight (Fabric 26.3)

Addon cho Farmer's Delight Refabricated 26.3, thêm các cây còn thiếu trong bộ mod:
dứa, sắn, cải xoăn, dâu tây, chuối (cây cao 2 khối), rau muống, khoai môn, đậu xanh;
cây dại tương ứng, thùng/bao chứa và 15 món ăn (chè chuối, chè đậu xanh, xôi đậu xanh, canh khoai môn, rau muống xào tỏi, cơm chiên dứa...).

- Dữ liệu (công thức, loot, tag, worldgen, model) sinh bằng `tools/data.py`, tên hiển thị bằng `tools/lang.py`.
- Texture 16x16 sinh bằng `tools/tex_blocks.py`, `tools/tex_items.py` (một phần phối màu lại từ texture MIT của Farmer's Delight).
- Đợt 5 Overworld (ổi, hồ tiêu, nghệ, lá lốt): `tools/dot5_overworld.py` (dữ liệu, chạy lại được) và `tools/dot5_overworld_tex.py` (texture).
- Build: đặt `FarmersDelight-26.3-3.6.31+refabricated.jar` vào `libs/`, chạy `gradlew build`.
