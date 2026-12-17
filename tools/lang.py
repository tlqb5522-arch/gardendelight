import json
R='/tmp/fd/gardendelight/src/main/resources/assets/gardendelight/lang/'
import os; os.makedirs(R, exist_ok=True)
# (khoá, en, vi)
B=[('pineapple_crop','Pineapples','Dứa'),('cassava_crop','Cassava','Sắn'),('kale_crop','Kale','Cải xoăn'),
 ('strawberry_crop','Strawberries','Dâu tây'),('water_spinach_crop','Water Spinach','Rau muống'),('taro_crop','Taro','Khoai môn'),
 ('mung_bean_crop','Mung Beans','Đậu xanh'),('banana_stalk','Banana Stalk','Thân chuối'),('banana_canopy','Banana Leaves','Tán lá chuối'),
 ('wild_pineapple','Wild Pineapple','Dứa dại'),('wild_cassava','Wild Cassava','Sắn dại'),('wild_kale','Wild Kale','Cải xoăn dại'),
 ('wild_strawberries','Wild Strawberries','Dâu tây dại'),('wild_banana','Wild Banana','Chuối dại'),('wild_water_spinach','Wild Water Spinach','Rau muống dại'),
 ('wild_taro','Wild Taro','Khoai môn dại'),('wild_mung_beans','Wild Mung Beans','Đậu xanh dại'),
 ('pineapple_crate','Pineapple Crate','Thùng dứa'),('cassava_crate','Cassava Crate','Thùng sắn'),('kale_crate','Kale Crate','Thùng cải xoăn'),
 ('strawberry_crate','Strawberry Crate','Thùng dâu tây'),('banana_crate','Banana Crate','Thùng chuối'),('taro_crate','Taro Crate','Thùng khoai môn'),
 ('mung_bean_bag','Bag of Mung Beans','Bao đậu xanh')]
I=[('pineapple','Pineapple','Quả dứa'),('pineapple_slice','Pineapple Slice','Miếng dứa'),('pineapple_crown','Pineapple Crown','Ngọn dứa'),
 ('cassava','Cassava','Củ sắn'),('kale','Kale','Cải xoăn'),('kale_seeds','Kale Seeds','Hạt cải xoăn'),('strawberry','Strawberry','Quả dâu tây'),
 ('strawberry_seeds','Strawberry Seeds','Hạt dâu tây'),('banana','Banana','Quả chuối'),('banana_shoot','Banana Shoot','Chồi chuối'),
 ('water_spinach','Water Spinach','Rau muống'),('water_spinach_seeds','Water Spinach Seeds','Hạt rau muống'),('taro','Taro','Củ khoai môn'),
 ('mung_beans','Mung Beans','Hạt đậu xanh'),('boiled_cassava','Boiled Cassava','Sắn luộc'),('cassava_cake','Cassava Cake','Bánh khoai mì'),
 ('kale_chips','Kale Chips','Cải xoăn sấy giòn'),('mung_bean_cake','Mung Bean Cake','Bánh đậu xanh'),('fried_banana','Fried Banana','Chuối chiên'),
 ('strawberry_jam','Strawberry Jam','Mứt dâu tây'),('fruit_smoothie','Strawberry Banana Smoothie','Sinh tố dâu chuối'),('pineapple_juice','Pineapple Juice','Nước dứa'),
 ('kale_salad','Kale Salad','Salad cải xoăn'),('stir_fried_water_spinach','Stir-Fried Water Spinach','Rau muống xào tỏi'),('taro_soup','Taro Soup','Canh khoai môn'),
 ('sticky_rice_with_mung_beans','Sticky Rice with Mung Beans','Xôi đậu xanh'),('pineapple_fried_rice','Pineapple Fried Rice','Cơm chiên dứa'),
 ('banana_che','Banana Tapioca Pudding','Chè chuối'),('mung_bean_che','Mung Bean Sweet Soup','Chè đậu xanh')]
en={'itemGroup.gardendelight':'Garden Delight'}; vi={'itemGroup.gardendelight':'Garden Delight'}
for k,e,v in B: en[f'block.gardendelight.{k}']=e; vi[f'block.gardendelight.{k}']=v
for k,e,v in I: en[f'item.gardendelight.{k}']=e; vi[f'item.gardendelight.{k}']=v
json.dump(en,open(R+'en_us.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
json.dump(vi,open(R+'vi_vn.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
print(len(en))
