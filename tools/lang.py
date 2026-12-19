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
 ('mung_bean_bag','Bag of Mung Beans','Bao đậu xanh'),
 ('coriander_crop','Coriander','Rau mùi'),('green_onion_crop','Green Onions','Hành lá'),('water_celery_crop','Water Celery','Rau cần'),
 ('mustard_greens_crop','Mustard Greens','Cải xanh'),('perilla_crop','Perilla','Tía tô'),('vietnamese_coriander_crop','Vietnamese Coriander','Rau răm'),
 ('mint_crop','Mint','Húng lủi'),('sesame_crop','Sesame','Vừng'),
 ('wild_coriander','Wild Coriander','Rau mùi dại'),('wild_green_onion','Wild Green Onions','Hành lá dại'),('wild_water_celery','Wild Water Celery','Rau cần dại'),
 ('wild_mustard_greens','Wild Mustard Greens','Cải xanh dại'),('wild_perilla','Wild Perilla','Tía tô dại'),('wild_vietnamese_coriander','Wild Vietnamese Coriander','Rau răm dại'),
 ('wild_mint','Wild Mint','Húng lủi dại'),('wild_sesame','Wild Sesame','Vừng dại'),('culantro_crop','Culantro','Ngò gai'),('wild_culantro','Wild Culantro','Ngò gai dại'),
 ('bamboo_trellis','Bamboo Trellis','Giàn tre'),('luffa_crop','Luffa','Mướp'),('bottle_gourd_crop','Bottle Gourd','Bầu'),('yardlong_bean_crop','Yardlong Beans','Đậu đũa'),
 ('wild_luffa','Wild Luffa','Mướp dại'),('wild_bottle_gourd','Wild Bottle Gourd','Bầu dại'),('wild_yardlong_beans','Wild Yardlong Beans','Đậu đũa dại'),
 ('purple_sugarcane_crop','Purple Sugarcane','Mía tím'),('tea_crop','Tea Bush','Cây chè'),('wild_purple_sugarcane','Wild Purple Sugarcane','Mía tím dại'),('wild_tea','Wild Tea Bush','Chè dại'),
 ('purple_sugarcane_crate','Purple Sugarcane Crate','Thùng mía tím'),('tea_drying_tray','Tea Drying Tray','Nia phơi chè'),
 ('lychee_leaves','Lychee Leaves','Lá vải'),('longan_leaves','Longan Leaves','Lá nhãn'),('orange_leaves','Orange Leaves','Lá cam'),
 ('tangerine_leaves','Tangerine Leaves','Lá quýt'),('pomelo_leaves','Pomelo Leaves','Lá bưởi'),('jackfruit_leaves','Jackfruit Leaves','Lá mít'),
 ('lychee_sapling','Lychee Sapling','Cây vải non'),('longan_sapling','Longan Sapling','Cây nhãn non'),('orange_sapling','Orange Sapling','Cây cam non'),
 ('tangerine_sapling','Tangerine Sapling','Cây quýt non'),('pomelo_sapling','Pomelo Sapling','Cây bưởi non'),('jackfruit_sapling','Jackfruit Sapling','Cây mít non'),
 ('hanging_pomelo','Pomelo','Quả bưởi'),('dragon_fruit_crop','Dragon Fruit','Thanh long'),('wild_dragon_fruit','Wild Dragon Fruit','Thanh long dại'),('lotus','Lotus','Sen'),('hanging_jackfruit','Jackfruit','Quả mít'),
 ('lychee_crate','Lychee Crate','Thùng vải'),('longan_crate','Longan Crate','Thùng nhãn'),('orange_crate','Orange Crate','Thùng cam'),('tangerine_crate','Tangerine Crate','Thùng quýt'),('teapot','Teapot','Ấm trà'),('tea_cup','Tea Cup','Chén trà'),('tea_leaf_bag','Bag of Tea Leaves','Bao lá chè'),
 ('luffa_crate','Luffa Crate','Thùng mướp'),('bottle_gourd_crate','Bottle Gourd Crate','Thùng bầu'),('yardlong_bean_crate','Yardlong Bean Crate','Thùng đậu đũa'),
 ('green_onion_crate','Green Onion Crate','Thùng hành lá'),('mustard_greens_crate','Mustard Greens Crate','Thùng cải xanh'),
 ('water_celery_crate','Water Celery Crate','Thùng rau cần'),('sesame_bag','Bag of Sesame Seeds','Bao vừng')]
I=[('pineapple','Pineapple','Quả dứa'),('pineapple_slice','Pineapple Slice','Miếng dứa'),('pineapple_crown','Pineapple Crown','Ngọn dứa'),
 ('cassava','Cassava','Củ sắn'),('kale','Kale','Cải xoăn'),('kale_seeds','Kale Seeds','Hạt cải xoăn'),('strawberry','Strawberry','Quả dâu tây'),
 ('strawberry_seeds','Strawberry Seeds','Hạt dâu tây'),('banana','Banana','Quả chuối'),('banana_shoot','Banana Shoot','Chồi chuối'),
 ('water_spinach','Water Spinach','Rau muống'),('water_spinach_seeds','Water Spinach Seeds','Hạt rau muống'),('taro','Taro','Củ khoai môn'),
 ('mung_beans','Mung Beans','Hạt đậu xanh'),('boiled_cassava','Boiled Cassava','Sắn luộc'),('cassava_cake','Cassava Cake','Bánh khoai mì'),
 ('kale_chips','Kale Chips','Cải xoăn sấy giòn'),('mung_bean_cake','Mung Bean Cake','Bánh đậu xanh'),('fried_banana','Fried Banana','Chuối chiên'),
 ('strawberry_jam','Strawberry Jam','Mứt dâu tây'),('fruit_smoothie','Strawberry Banana Smoothie','Sinh tố dâu chuối'),('pineapple_juice','Pineapple Juice','Nước dứa'),
 ('kale_salad','Kale Salad','Salad cải xoăn'),('stir_fried_water_spinach','Stir-Fried Water Spinach','Rau muống xào tỏi'),('taro_soup','Taro Soup','Canh khoai môn'),
 ('sticky_rice_with_mung_beans','Sticky Rice with Mung Beans','Xôi đậu xanh'),('pineapple_fried_rice','Pineapple Fried Rice','Cơm chiên dứa'),
 ('banana_che','Banana Tapioca Pudding','Chè chuối'),('mung_bean_che','Mung Bean Sweet Soup','Chè đậu xanh'),
 ('coriander','Coriander','Rau mùi'),('coriander_seeds','Coriander Seeds','Hạt rau mùi'),('green_onion','Green Onion','Hành lá'),
 ('water_celery','Water Celery','Rau cần'),('mustard_greens','Mustard Greens','Cải xanh'),('mustard_seeds','Mustard Seeds','Hạt cải xanh'),
 ('perilla','Perilla','Tía tô'),('perilla_seeds','Perilla Seeds','Hạt tía tô'),('vietnamese_coriander','Vietnamese Coriander','Rau răm'),
 ('mint','Mint','Húng lủi'),('sesame_seeds','Sesame Seeds','Hạt vừng'),
 ('mustard_greens_soup','Mustard Greens Soup','Canh cải'),('beef_pho','Beef Pho','Phở bò'),('chicken_herb_salad','Chicken Salad with Vietnamese Coriander','Gỏi gà rau răm'),
 ('stir_fried_water_celery','Stir-Fried Water Celery','Rau cần xào'),('fresh_spring_rolls','Fresh Spring Rolls','Gỏi cuốn'),
 ('green_onion_omelette','Green Onion Omelette','Trứng chiên hành'),('sesame_candy','Sesame Candy','Kẹo vừng'),('culantro','Culantro','Ngò gai'),('culantro_seeds','Culantro Seeds','Hạt ngò gai'),('canh_chua','Vietnamese Sour Soup','Canh chua'),
 ('luffa','Luffa','Quả mướp'),('luffa_seeds','Luffa Seeds','Hạt mướp'),('bottle_gourd','Bottle Gourd','Quả bầu'),('bottle_gourd_seeds','Bottle Gourd Seeds','Hạt bầu'),
 ('yardlong_beans','Yardlong Beans','Đậu đũa'),('yardlong_bean_seeds','Yardlong Bean Seeds','Hạt đậu đũa'),
 ('luffa_soup','Luffa Soup','Canh mướp'),('bottle_gourd_soup','Bottle Gourd Soup','Canh bầu'),('stir_fried_bottle_gourd','Stir-Fried Bottle Gourd with Egg','Bầu xào trứng'),
 ('stir_fried_yardlong_beans','Stir-Fried Yardlong Beans with Beef','Đậu đũa xào thịt bò'),
 ('purple_sugarcane','Purple Sugarcane','Mía tím'),('tea_leaves','Tea Leaves','Lá chè'),('tea_seeds','Tea Seeds','Hạt chè'),
 ('sugarcane_juice','Sugarcane Juice','Nước mía'),('green_tea','Green Tea','Trà xanh'),('iced_tea','Iced Tea','Trà đá'),
 ('withered_tea_leaves','Withered Tea Leaves','Chè héo'),
 ('lychee','Lychee','Quả vải'),('longan','Longan','Quả nhãn'),('orange','Orange','Quả cam'),('tangerine','Tangerine','Quả quýt'),
 ('pomelo','Pomelo','Quả bưởi'),('pomelo_segment','Pomelo Segment','Múi bưởi'),('jackfruit','Jackfruit','Quả mít'),('jackfruit_pods','Jackfruit Pods','Múi mít'),
 ('orange_juice','Orange Juice','Nước cam'),
 ('dragon_fruit','Dragon Fruit','Quả thanh long'),('dragon_fruit_cutting','Dragon Fruit Cutting','Hom thanh long'),('dragon_fruit_smoothie','Dragon Fruit Smoothie','Sinh tố thanh long'),
 ('lotus_seeds','Lotus Seeds','Hạt sen'),('lotus_flower','Lotus Flower','Hoa sen'),('lotus_seed_pod','Lotus Seed Pod','Đài sen'),('lotus_leaf','Lotus Leaf','Lá sen'),
 ('lotus_root','Lotus Root','Ngó sen'),('lotus_tea','Lotus Tea','Chè ướp sen'),('cup_of_lotus_tea','Cup of Lotus Tea','Chén trà sen'),
 ('lotus_seed_sweet_soup','Lotus Seed Sweet Soup','Chè hạt sen long nhãn'),('stir_fried_lotus_root','Stir-Fried Lotus Root','Ngó sen xào'),('lotus_leaf_rice','Rice Wrapped in Lotus Leaf','Cơm gói lá sen'),('dried_lychee','Dried Lychee','Vải sấy'),('dried_jackfruit','Dried Jackfruit','Mít sấy'),
 ('longan_sweet_soup','Longan Sweet Soup','Chè long nhãn'),('pomelo_salad','Pomelo Salad','Gỏi bưởi'),('dried_green_tea','Dried Green Tea','Chè xanh khô'),('oolong_tea_leaves','Oolong Tea Leaves','Chè ô long'),
 ('black_tea_leaves','Black Tea Leaves','Hồng trà'),('cup_of_green_tea','Cup of Green Tea','Chén trà xanh'),
 ('cup_of_oolong_tea','Cup of Oolong Tea','Chén trà ô long'),('cup_of_black_tea','Cup of Black Tea','Chén hồng trà')]
en={'itemGroup.gardendelight':'Garden Delight'}; vi={'itemGroup.gardendelight':'Garden Delight'}
for k,e,v in B: en[f'block.gardendelight.{k}']=e; vi[f'block.gardendelight.{k}']=v
for k,e,v in I: en[f'item.gardendelight.{k}']=e; vi[f'item.gardendelight.{k}']=v
import sys; sys.path.insert(0,'/tmp/fd/gardendelight/tools'); import adv
ae,av=adv.build(); en.update(ae); vi.update(av)
json.dump(en,open(R+'en_us.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
json.dump(vi,open(R+'vi_vn.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
print(len(en))
