import json, os, sys
R = '/tmp/fd/gardendelight/src/main/resources'
NS = 'gardendelight'
def w(path, obj):
    p = os.path.join(R, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False); f.write('\n')
def g(x): return f'{NS}:{x}'

# ---------------- định nghĩa ----------------
# cây thường: tên khối, vật phẩm thu hoạch, vật phẩm trồng (None = trồng bằng chính nông sản)
CROPS = {
  'pineapple_crop': ('pineapple', 'pineapple_crown'),
  'cassava_crop': ('cassava', None),
  'kale_crop': ('kale', 'kale_seeds'),
  'strawberry_crop': ('strawberry', 'strawberry_seeds'),
  'water_spinach_crop': ('water_spinach', 'water_spinach_seeds'),
  'taro_crop': ('taro', None),
  'mung_bean_crop': ('mung_beans', None),
  'coriander_crop': ('coriander', 'coriander_seeds'),
  'green_onion_crop': ('green_onion', None),
  'water_celery_crop': ('water_celery', None),
  'mustard_greens_crop': ('mustard_greens', 'mustard_seeds'),
  'perilla_crop': ('perilla', 'perilla_seeds'),
  'vietnamese_coriander_crop': ('vietnamese_coriander', None),
  'mint_crop': ('mint', None),
  'culantro_crop': ('culantro', 'culantro_seeds'),
  'sesame_crop': ('sesame_seeds', None),
  'luffa_crop': ('luffa', 'luffa_seeds'),
  'bottle_gourd_crop': ('bottle_gourd', 'bottle_gourd_seeds'),
  'yardlong_bean_crop': ('yardlong_beans', 'yardlong_bean_seeds'),
  'purple_sugarcane_crop': ('purple_sugarcane', None),
  'tea_crop': ('tea_leaves', 'tea_seeds'),
  'dragon_fruit_crop': ('dragon_fruit', 'dragon_fruit_cutting'),
}
VINES = ['luffa_crop', 'bottle_gourd_crop', 'yardlong_bean_crop', 'dragon_fruit_crop']
WILD = {  # cây dại: nông sản, hạt (None = nông sản tự trồng)
  'wild_pineapple': ('pineapple', 'pineapple_crown'),
  'wild_cassava': ('cassava', None),
  'wild_kale': ('kale', 'kale_seeds'),
  'wild_strawberries': ('strawberry', 'strawberry_seeds'),
  'wild_banana': ('banana', 'banana_shoot'),
  'wild_water_spinach': ('water_spinach', 'water_spinach_seeds'),
  'wild_taro': ('taro', None),
  'wild_mung_beans': ('mung_beans', None),
  'wild_coriander': ('coriander', 'coriander_seeds'),
  'wild_green_onion': ('green_onion', None),
  'wild_water_celery': ('water_celery', None),
  'wild_mustard_greens': ('mustard_greens', 'mustard_seeds'),
  'wild_perilla': ('perilla', 'perilla_seeds'),
  'wild_vietnamese_coriander': ('vietnamese_coriander', None),
  'wild_mint': ('mint', None),
  'wild_culantro': ('culantro', 'culantro_seeds'),
  'wild_sesame': ('sesame_seeds', None),
  'wild_luffa': ('luffa', 'luffa_seeds'),
  'wild_bottle_gourd': ('bottle_gourd', 'bottle_gourd_seeds'),
  'wild_yardlong_beans': ('yardlong_beans', 'yardlong_bean_seeds'),
  'wild_purple_sugarcane': ('purple_sugarcane', None),
  'wild_tea': ('tea_leaves', 'tea_seeds'),
  'wild_dragon_fruit': ('dragon_fruit', 'dragon_fruit_cutting'),
}
CRATES = {'pineapple_crate': 'pineapple', 'cassava_crate': 'cassava', 'kale_crate': 'kale',
          'strawberry_crate': 'strawberry', 'banana_crate': 'banana', 'taro_crate': 'taro', 'mung_bean_bag': 'mung_beans',
          'green_onion_crate': 'green_onion', 'mustard_greens_crate': 'mustard_greens', 'water_celery_crate': 'water_celery', 'sesame_bag': 'sesame_seeds',
          'luffa_crate': 'luffa', 'bottle_gourd_crate': 'bottle_gourd', 'yardlong_bean_crate': 'yardlong_beans',
          'purple_sugarcane_crate': 'purple_sugarcane', 'tea_leaf_bag': 'tea_leaves',
          'lychee_crate': 'lychee', 'longan_crate': 'longan', 'orange_crate': 'orange', 'tangerine_crate': 'tangerine'}
FLAT_ITEMS = ['pineapple','pineapple_slice','pineapple_crown','cassava','kale','kale_seeds','strawberry','strawberry_seeds',
  'banana','banana_shoot','water_spinach','water_spinach_seeds','taro','mung_beans',
  'boiled_cassava','cassava_cake','kale_chips','mung_bean_cake','fried_banana','strawberry_jam','fruit_smoothie',
  'pineapple_juice','kale_salad','stir_fried_water_spinach','taro_soup','sticky_rice_with_mung_beans',
  'pineapple_fried_rice','banana_che','mung_bean_che',
  'coriander','coriander_seeds','green_onion','water_celery','mustard_greens','mustard_seeds','perilla','perilla_seeds',
  'vietnamese_coriander','mint','sesame_seeds','culantro','culantro_seeds','canh_chua',
  'luffa','luffa_seeds','bottle_gourd','bottle_gourd_seeds','yardlong_beans','yardlong_bean_seeds',
  'luffa_soup','bottle_gourd_soup','stir_fried_bottle_gourd','stir_fried_yardlong_beans','bamboo_trellis',
  'purple_sugarcane','tea_leaves','tea_seeds','sugarcane_juice','green_tea','iced_tea',
  'lychee','longan','orange','tangerine','pomelo','pomelo_segment','jackfruit','jackfruit_pods',
  'dragon_fruit','dragon_fruit_cutting','lotus_seeds','lotus_flower','lotus_seed_pod','lotus_leaf','lotus_root','lotus_tea',
  'cup_of_lotus_tea','dragon_fruit_smoothie','lotus_seed_sweet_soup','stir_fried_lotus_root','lotus_leaf_rice',
  'orange_juice','dried_lychee','dried_jackfruit','longan_sweet_soup','pomelo_salad',
  'withered_tea_leaves','dried_green_tea','oolong_tea_leaves','black_tea_leaves','tea_cup','cup_of_green_tea','cup_of_oolong_tea','cup_of_black_tea',
  'mustard_greens_soup','beef_pho','chicken_herb_salad','stir_fried_water_celery','fresh_spring_rolls','green_onion_omelette','sesame_candy']

# ---------------- loot ----------------
def survive_self(b):
    return {"type":"minecraft:block","pools":[{"condition":{"type":"minecraft:survives_explosion"},
            "entries":[{"type":"minecraft:item","name":g(b)}],"rolls":1}]}
def fortune_bonus(item):
    return {"type":"minecraft:item","modifier":{"type":"minecraft:apply_bonus","enchantment":"minecraft:fortune",
            "formula":"minecraft:binomial_with_bonus_count","parameters":{"extra":3,"probability":0.5714286}},"name":g(item)}
def mature(b, age): return {"type":"minecraft:match_block","blocks":g(b),"state":{"age":str(age)}}

for b,(prod,seed) in CROPS.items():
    if seed is None:   # như khoai tây / hành: luôn rơi 1, chín thì thêm theo Gia tài
        t = {"type":"minecraft:block","modifier":{"type":"minecraft:explosion_decay"},"pools":[
            {"entries":[{"type":"minecraft:item","name":g(prod)}],"rolls":1},
            {"condition":mature(b,7),"entries":[fortune_bonus(prod)],"rolls":1}]}
    elif b == 'pineapple_crop':   # dứa: chín ra 1 quả, chưa chín trả lại ngọn dứa
        t = {"type":"minecraft:block","modifier":{"type":"minecraft:explosion_decay"},"pools":[
            {"entries":[{"type":"minecraft:alternatives","children":[
                {"type":"minecraft:item","condition":mature(b,7),"name":g(prod)},
                {"type":"minecraft:item","name":g(seed)}]}],"rolls":1}]}
    else:              # như bắp cải
        t = {"type":"minecraft:block","modifier":{"type":"minecraft:explosion_decay"},"pools":[
            {"entries":[{"type":"minecraft:alternatives","children":[
                {"type":"minecraft:item","condition":mature(b,7),"name":g(prod)},
                {"type":"minecraft:item","name":g(seed)}]}],"rolls":1},
            {"condition":mature(b,7),"entries":[fortune_bonus(seed)],"rolls":1}]}
    w(f'data/{NS}/loot_table/blocks/{b}.json', t)

w(f'data/{NS}/loot_table/blocks/banana_stalk.json', {"type":"minecraft:block","modifier":{"type":"minecraft:explosion_decay"},
  "pools":[{"entries":[{"type":"minecraft:item","name":g('banana_shoot')}],"rolls":1}]})
w(f'data/{NS}/loot_table/blocks/banana_canopy.json', {"type":"minecraft:block","modifier":{"type":"minecraft:explosion_decay"},
  "pools":[{"condition":mature('banana_canopy',3),"entries":[{"type":"minecraft:item",
      "modifier":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":3,"max":5}},
                  {"type":"minecraft:apply_bonus","enchantment":"minecraft:fortune","formula":"minecraft:uniform_bonus_count","parameters":{"bonusMultiplier":1}}],
      "name":g('banana')}],"rolls":1},
    {"condition":{"type":"minecraft:all_of","terms":[mature('banana_canopy',3),{"type":"minecraft:random_chance","chance":0.3}]},
     "entries":[{"type":"minecraft:item","name":g('banana_shoot')}],"rolls":1}]})

for b,(prod,seed) in WILD.items():
    second = seed or prod
    shears = {"type":"farmersdelight:can_item_perform_ability","ability":"shears_harvest"}
    pools = [{"entries":[{"type":"minecraft:alternatives","children":[
                {"type":"minecraft:item","condition":shears,"name":g(b)},
                {"type":"minecraft:item","modifier":[{"type":"minecraft:explosion_decay"},{"type":"minecraft:apply_bonus","enchantment":"minecraft:fortune","formula":"minecraft:uniform_bonus_count","parameters":{"bonusMultiplier":2}}],"name":g(second)}]}],"rolls":1}]
    if seed:
        pools.insert(0, {"condition":{"type":"minecraft:all_of","terms":[{"type":"minecraft:random_chance","chance":0.2},{"type":"minecraft:inverted","term":shears}]},
                         "entries":[{"type":"minecraft:item","name":g(prod)}],"rolls":1})
    w(f'data/{NS}/loot_table/blocks/{b}.json', {"type":"minecraft:block","pools":pools})
for b in CRATES: w(f'data/{NS}/loot_table/blocks/{b}.json', survive_self(b))

# ---------------- công thức ----------------
def shaped(name, key, pattern, result, count=1, cat='misc'):
    w(f'data/{NS}/recipe/{name}.json', {"type":"minecraft:crafting_shaped","category":cat,"key":key,"pattern":pattern,"result":{"id":result,"count":count}})
def shapeless(name, ings, result, count=1, cat='misc'):
    w(f'data/{NS}/recipe/{name}.json', {"type":"minecraft:crafting_shapeless","category":cat,"ingredients":ings,"result":{"id":result,"count":count}})
def cooking(name, ings, result, count=1, tab='meals', xp=1.0, time=200):
    w(f'data/{NS}/recipe/cooking/{name}.json', {"type":"farmersdelight:cooking","cookingtime":time,"experience":xp,"ingredients":ings,
       "recipe_book_tab":tab,"result":{"id":result,"count":count}})
def cutting(name, ing, results):
    w(f'data/{NS}/recipe/cutting/{name}.json', {"type":"farmersdelight:cutting","ingredients":[ing],
       "result":[{"item":{"count":c,"id":i}} if ch is None else {"item":{"count":c,"id":i},"chance":ch} for i,c,ch in results],"tool":"#c:tools/knife"})
def furnace(name, ing, result, xp=0.35):
    for t,time,sub in (('smelting',200,''),('smoking',100,'_from_smoking'),('campfire_cooking',600,'_from_campfire_cooking')):
        w(f'data/{NS}/recipe/{name}{sub}.json', {"type":f"minecraft:{t}","category":"food","cookingtime":time,"experience":xp,"ingredient":ing,"result":{"id":result}})

for b,item in CRATES.items():
    shaped(b, {"#":g(item)}, ["###","###","###"], g(b), cat='building')
    shapeless(f'{item}_from_{"bag" if b.endswith("bag") else "crate"}', [g(b)], g(item), 9)
shapeless('kale_seeds', [g('kale')], g('kale_seeds'))
shapeless('strawberry_seeds', [g('strawberry')], g('strawberry_seeds'))
shapeless('water_spinach_seeds', [g('water_spinach')], g('water_spinach_seeds'))
cutting('pineapple', g('pineapple'), [(g('pineapple_slice'),4,None),(g('pineapple_crown'),1,None)])
cutting('wild_pineapple', g('wild_pineapple'), [(g('pineapple_crown'),1,None),(g('pineapple_slice'),1,0.5)])
furnace('boiled_cassava', g('cassava'), g('boiled_cassava'))
furnace('kale_chips', g('kale'), g('kale_chips'))
cooking('cassava_cake', [g('cassava'), g('cassava'), "minecraft:sugar", "#c:drinks/milk"], g('cassava_cake'), 2, 'misc')
cooking('fried_banana', [g('banana'), g('banana'), "#c:foods/dough", "minecraft:sugar"], g('fried_banana'), 2, 'misc')
cooking('banana_che', [g('banana'), g('banana'), g('cassava'), "#c:drinks/milk", "minecraft:sugar"], g('banana_che'), 1, 'meals')
cooking('mung_bean_che', [g('mung_beans'), g('mung_beans'), "#c:drinks/milk", "minecraft:sugar"], g('mung_bean_che'), 1, 'meals')
cooking('mung_bean_cake', [g('mung_beans'), g('mung_beans'), "minecraft:sugar"], g('mung_bean_cake'), 4, 'misc')
cooking('sticky_rice_with_mung_beans', ["#c:crops/rice", "#c:crops/rice", g('mung_beans'), g('mung_beans')], g('sticky_rice_with_mung_beans'))
cooking('stir_fried_water_spinach', [g('water_spinach'), g('water_spinach'), f"#{NS}:garlic_or_onion"], g('stir_fried_water_spinach'))
cooking('taro_soup', [g('taro'), g('taro'), "#c:crops/onion", "#c:foods/leafy_green"], g('taro_soup'))
cooking('pineapple_fried_rice', [g('pineapple_slice'), g('pineapple_slice'), "#c:crops/rice", "#minecraft:eggs", "#c:crops/onion"], g('pineapple_fried_rice'))
cooking('strawberry_jam', [g('strawberry'), g('strawberry'), g('strawberry'), "minecraft:sugar"], g('strawberry_jam'), 1, 'drinks')
shapeless('fruit_smoothie', [g('strawberry'), g('strawberry'), g('banana'), "minecraft:sugar", "minecraft:glass_bottle"], g('fruit_smoothie'))
shapeless('pineapple_juice', [g('pineapple_slice'), g('pineapple_slice'), g('pineapple_slice'), g('pineapple_slice'), "minecraft:sugar", "minecraft:glass_bottle"], g('pineapple_juice'))
shapeless('coriander_seeds', [g('coriander')], g('coriander_seeds'))
shapeless('mustard_seeds', [g('mustard_greens')], g('mustard_seeds'))
shapeless('luffa_seeds', [g('luffa')], g('luffa_seeds'), 2)
shapeless('bottle_gourd_seeds', [g('bottle_gourd')], g('bottle_gourd_seeds'), 2)
shapeless('yardlong_bean_seeds', [g('yardlong_beans')], g('yardlong_bean_seeds'))
shaped('bamboo_trellis', {"B": "minecraft:bamboo"}, ["B B", "BBB", "B B"], g('bamboo_trellis'), 3, 'building')
cooking('luffa_soup', [g('luffa'), g('luffa'), "#c:foods/raw_fish", g('green_onion')], g('luffa_soup'))
cooking('bottle_gourd_soup', [g('bottle_gourd'), "#c:foods/raw_pork", g('green_onion'), g('coriander')], g('bottle_gourd_soup'))
cooking('stir_fried_bottle_gourd', [g('bottle_gourd'), "#minecraft:eggs", f"#{NS}:garlic_or_onion"], g('stir_fried_bottle_gourd'))
cooking('stir_fried_yardlong_beans', [g('yardlong_beans'), g('yardlong_beans'), "#c:foods/raw_beef", f"#{NS}:garlic_or_onion"], g('stir_fried_yardlong_beans'))
shapeless('sugar_from_purple_sugarcane', [g('purple_sugarcane')], "minecraft:sugar", 2)
shapeless('sugarcane_juice', [g('purple_sugarcane'), g('purple_sugarcane'), "minecraft:glass_bottle"], g('sugarcane_juice'))
shapeless('tea_seeds', [g('tea_leaves'), g('tea_leaves')], g('tea_seeds'))
cooking('green_tea', [g('tea_leaves'), g('tea_leaves')], g('green_tea'), 1, 'drinks')
furnace('dried_green_tea', g('tea_leaves'), g('dried_green_tea'))
furnace('oolong_tea_leaves', g('withered_tea_leaves'), g('oolong_tea_leaves'))
shaped('tea_drying_tray', {"B": "minecraft:bamboo", "S": "minecraft:string"}, ["BSB", "BBB"], g('tea_drying_tray'), 1, 'building')
shaped('teapot', {"B": "minecraft:brick"}, [" B ", "BBB", "BB "], g('teapot'))
shaped('tea_cup', {"B": "minecraft:brick"}, ["B B", " B "], g('tea_cup'), 4)
cutting('pomelo', g('pomelo'), [(g('pomelo_segment'),4,None)])
cutting('jackfruit', g('jackfruit'), [(g('jackfruit_pods'),4,None)])
shapeless('orange_juice', [g('orange'), g('orange'), "minecraft:glass_bottle"], g('orange_juice'))
furnace('dried_lychee', g('lychee'), g('dried_lychee'))
furnace('dried_jackfruit', g('jackfruit_pods'), g('dried_jackfruit'))
cooking('longan_sweet_soup', [g('longan'), g('longan'), "minecraft:sugar", g('mung_beans')], g('longan_sweet_soup'))
shapeless('pomelo_salad', [g('pomelo_segment'), g('pomelo_segment'), "#c:foods/cooked_pork", g('vietnamese_coriander'), "minecraft:bowl"], g('pomelo_salad'))
shapeless('dragon_fruit_smoothie', [g('dragon_fruit'), g('dragon_fruit'), "minecraft:sugar", "minecraft:glass_bottle"], g('dragon_fruit_smoothie'))
cutting('lotus_seed_pod', g('lotus_seed_pod'), [(g('lotus_seeds'),3,None)])
shapeless('lotus_tea', [g('dried_green_tea'), g('lotus_flower')], g('lotus_tea'))
cooking('lotus_seed_sweet_soup', [g('lotus_seeds'), g('lotus_seeds'), g('longan'), "minecraft:sugar"], g('lotus_seed_sweet_soup'))
cooking('stir_fried_lotus_root', [g('lotus_root'), g('lotus_root'), "#c:foods/raw_pork", f"#{NS}:garlic_or_onion"], g('stir_fried_lotus_root'))
cooking('lotus_leaf_rice', ["#c:crops/rice", g('lotus_leaf'), g('lotus_seeds'), g('mung_beans'), "#c:foods/raw_pork"], g('lotus_leaf_rice'), 1, 'meals')
shapeless('iced_tea', [g('green_tea'), "minecraft:ice"], g('iced_tea'))
shapeless('culantro_seeds', [g('culantro')], g('culantro_seeds'))
cooking('canh_chua', ["#c:foods/raw_fish", "#c:crops/tomato", g('pineapple_slice'), g('culantro'), g('vietnamese_coriander')], g('canh_chua'))
shapeless('perilla_seeds', [g('perilla')], g('perilla_seeds'))
cooking('mustard_greens_soup', [g('mustard_greens'), g('mustard_greens'), "#c:foods/raw_pork", g('green_onion')], g('mustard_greens_soup'))
cooking('beef_pho', ["#c:foods/pasta", "#c:foods/raw_beef", g('green_onion'), g('coriander'), "#c:crops/onion"], g('beef_pho'))
cooking('stir_fried_water_celery', [g('water_celery'), g('water_celery'), f"#{NS}:garlic_or_onion"], g('stir_fried_water_celery'))
cooking('green_onion_omelette', ["#minecraft:eggs", "#minecraft:eggs", g('green_onion')], g('green_onion_omelette'), 1, 'misc')
cooking('sesame_candy', [g('sesame_seeds'), g('sesame_seeds'), g('sesame_seeds'), "minecraft:sugar"], g('sesame_candy'), 3, 'misc')
shapeless('chicken_herb_salad', ["#c:foods/cooked_chicken", g('vietnamese_coriander'), g('vietnamese_coriander'), "#c:crops/onion", "minecraft:bowl"], g('chicken_herb_salad'))
shapeless('fresh_spring_rolls', ["farmersdelight:cooked_rice", g('mint'), g('perilla'), "#c:foods/leafy_green", "#c:foods/cooked_pork"], g('fresh_spring_rolls'), 2)
shapeless('kale_salad', [g('kale'), g('kale'), "#c:crops/tomato", "#c:crops/onion", "minecraft:bowl"], g('kale_salad'))

# ---------------- tag ----------------
def tag(path, values): w(f'data/{path}.json', {"values": values})
def opt(x): return {"id": x, "required": False}
tag(f'{NS}/tags/item/garlic_or_onion', [opt("#c:crops/garlic"), "#c:crops/onion"])
CTAG = ['pineapple','cassava','kale','strawberry','banana','water_spinach','taro','coriander','green_onion','water_celery','mustard_greens','perilla','vietnamese_coriander','mint','culantro','luffa','bottle_gourd','yardlong_beans','tea']
for prod in CTAG:
    if prod == 'tea': tag('c/tags/item/crops/tea', [g('tea_leaves')]); continue
    tag(f'c/tags/item/crops/{prod}', [g(prod)])
tag('c/tags/item/crops/mung_bean', [g('mung_beans')])
tag('c/tags/item/crops/sesame', [g('sesame_seeds')])
tag('c/tags/item/crops/sugar_cane', [g('purple_sugarcane')])
tag('c/tags/item/crops', ["#c:crops/" + x for x in CTAG + ['mung_bean','sesame','sugar_cane']])
tag('c/tags/item/foods/leafy_green', [g('kale'), g('water_spinach'), g('mustard_greens')])
tag('c/tags/item/foods/vegetable', [g('luffa'), g('bottle_gourd'), g('yardlong_beans'), g('kale'), g('water_spinach'), g('cassava'), g('taro'), g('mustard_greens'), g('green_onion'), g('water_celery')])
tag(f'{NS}/tags/item/herbs', [g(x) for x in ['culantro','coriander','perilla','vietnamese_coriander','mint','green_onion']])
tag('c/tags/item/foods/berry', [g('strawberry')])
tag('c/tags/item/foods', ["#c:foods/fruit"])
tag('c/tags/item/seeds', [g('kale_seeds'), g('strawberry_seeds'), g('water_spinach_seeds'), g('pineapple_crown'), g('banana_shoot'),
    g('coriander_seeds'), g('mustard_seeds'), g('perilla_seeds'), g('sesame_seeds'), g('culantro_seeds'), g('luffa_seeds'), g('bottle_gourd_seeds'), g('yardlong_bean_seeds'), g('tea_seeds')])
tag('c/tags/item/storage_blocks', [g(b) for b in CRATES])
tag('farmersdelight/tags/item/wild_crops', [g(b) for b in WILD])
tag('farmersdelight/tags/block/wild_crops', [g(b) for b in WILD])
tag('farmersdelight/tags/item/meals', [g(x) for x in ['kale_salad','stir_fried_water_spinach','taro_soup','sticky_rice_with_mung_beans','pineapple_fried_rice',
    'mustard_greens_soup','beef_pho','chicken_herb_salad','stir_fried_water_celery','canh_chua','luffa_soup','bottle_gourd_soup','stir_fried_bottle_gourd','stir_fried_yardlong_beans']])
tag('farmersdelight/tags/item/sweets', [g(x) for x in ['cassava_cake','mung_bean_cake','fried_banana','banana_che','mung_bean_che','strawberry_jam','sesame_candy']])
tag('farmersdelight/tags/item/drinks', [g('fruit_smoothie'), g('pineapple_juice'), g('sugarcane_juice'), g('green_tea'), g('iced_tea'), g('cup_of_green_tea'), g('cup_of_oolong_tea'), g('cup_of_black_tea'), g('cup_of_lotus_tea'), g('dragon_fruit_smoothie')])
tag('farmersdelight/tags/item/snacks', [g('kale_chips'), g('boiled_cassava'), g('fresh_spring_rolls'), g('green_onion_omelette')])
tag('minecraft/tags/block/crops', [g(b) for b in list(CROPS)+['banana_stalk','banana_canopy']])
tag('minecraft/tags/block/maintains_farmland', [g(b) for b in list(CROPS)+['banana_stalk']])
tag('minecraft/tags/block/climbable', [g('bamboo_trellis')])
tag('minecraft/tags/block/mineable/axe', [g(b) for b in CRATES if b.endswith('crate')] + [g('bamboo_trellis'), g('tea_drying_tray')])
tag('minecraft/tags/block/bee_attractive', [g(x) for x in ['luffa_crop','bottle_gourd_crop','yardlong_bean_crop','strawberry_crop','mung_bean_crop','coriander_crop','mustard_greens_crop','perilla_crop','mint_crop','sesame_crop']])
tag('minecraft/tags/block/sword_efficient', [g(b) for b in WILD])
tag('minecraft/tags/item/villager_plantable_seeds', [g(x) for x in ['kale_seeds','strawberry_seeds','water_spinach_seeds','cassava','taro','mung_beans',
    'coriander_seeds','mustard_seeds','perilla_seeds','green_onion','water_celery','vietnamese_coriander','mint','sesame_seeds','culantro_seeds','luffa_seeds','bottle_gourd_seeds','yardlong_bean_seeds','purple_sugarcane','tea_seeds']])

# ---------------- worldgen ----------------
def patch(block, secondary, ground_tag):
    def pl(state, spread):
        return {"feature":{"type":"minecraft:simple_block","to_place":{"type":"minecraft:simple","state":{"id":state}}},
                "placement":[{"type":"minecraft:offset","x":{"type":"minecraft:trapezoid","max":spread,"min":-spread,"plateau":0},
                              "y":{"type":"minecraft:trapezoid","max":3,"min":-3,"plateau":0},
                              "z":{"type":"minecraft:trapezoid","max":spread,"min":-spread,"plateau":0}},
                             {"type":"minecraft:block_predicate_filter","predicate":{"type":"minecraft:all_of","predicates":[
                                 {"type":"minecraft:matching_blocks","blocks":"minecraft:air"},
                                 {"type":"minecraft:matching_block_tag","tag":ground_tag,"offset":[0,-1,0]}]}}]}
    return {"type":"farmersdelight:in_order","features":[pl(g(block),4), pl(secondary,6)]}
GEN = {  # placed id: (block, cây đi kèm, đất, độ hiếm)
  'wild_pineapple': ('wild_pineapple','minecraft:short_grass','minecraft:substrate_overworld',60),
  'wild_cassava': ('wild_cassava','minecraft:fern','minecraft:substrate_overworld',60),
  'wild_banana': ('wild_banana','minecraft:fern','minecraft:substrate_overworld',50),
  'wild_kale': ('wild_kale','minecraft:fern','minecraft:substrate_overworld',60),
  'wild_strawberries': ('wild_strawberries','minecraft:short_grass','minecraft:substrate_overworld',70),
  'wild_water_spinach': ('wild_water_spinach','minecraft:short_grass','minecraft:substrate_overworld',40),
  'wild_taro': ('wild_taro','minecraft:fern','minecraft:substrate_overworld',50),
  'wild_mung_beans': ('wild_mung_beans','minecraft:short_grass','minecraft:substrate_overworld',80),
  'wild_coriander': ('wild_coriander','minecraft:short_grass','minecraft:substrate_overworld',70),
  'wild_green_onion': ('wild_green_onion','minecraft:short_grass','minecraft:substrate_overworld',70),
  'wild_water_celery': ('wild_water_celery','minecraft:short_grass','minecraft:substrate_overworld',40),
  'wild_mustard_greens': ('wild_mustard_greens','minecraft:fern','minecraft:substrate_overworld',70),
  'wild_perilla': ('wild_perilla','minecraft:fern','minecraft:substrate_overworld',70),
  'wild_vietnamese_coriander': ('wild_vietnamese_coriander','minecraft:fern','minecraft:substrate_overworld',50),
  'wild_mint': ('wild_mint','minecraft:short_grass','minecraft:substrate_overworld',35),
  'wild_culantro': ('wild_culantro','minecraft:fern','minecraft:substrate_overworld',50),
  'wild_luffa': ('wild_luffa','minecraft:fern','minecraft:substrate_overworld',60),
  'wild_bottle_gourd': ('wild_bottle_gourd','minecraft:short_grass','minecraft:substrate_overworld',50),
  'wild_yardlong_beans': ('wild_yardlong_beans','minecraft:short_grass','minecraft:substrate_overworld',70),
  'wild_purple_sugarcane': ('wild_purple_sugarcane','minecraft:short_grass','minecraft:substrate_overworld',50),
  'wild_tea': ('wild_tea','minecraft:fern','minecraft:substrate_overworld',60),
  'wild_dragon_fruit': ('wild_dragon_fruit','minecraft:short_grass','minecraft:substrate_overworld',40),
  'wild_sesame': ('wild_sesame','minecraft:short_grass','minecraft:substrate_overworld',60),
}
for pid,(block,sec,ground,chance) in GEN.items():
    w(f'data/{NS}/worldgen/feature/{pid}.json', patch(block, sec, ground))
    placed = {"feature":g(pid),"placement":[{"type":"minecraft:rarity_filter","chance":chance},{"type":"minecraft:in_square"},
              {"type":"minecraft:count","count":64},{"type":"minecraft:heightmap","heightmap":"MOTION_BLOCKING"},{"type":"minecraft:biome"}]}
    w(f'data/{NS}/worldgen/placed_feature/patch_{pid}.json', placed)
    if pid in ('wild_water_spinach', 'wild_water_celery'):
        w(f'data/{NS}/worldgen/placed_feature/patch_{pid}_river.json', dict(placed, placement=[{"type":"minecraft:rarity_filter","chance":30}]+placed["placement"][1:]))

# ---------------- assets ----------------
A = f'assets/{NS}'
def model(name, obj): w(f'{A}/models/{name}.json', obj)
def bstate(name, variants): w(f'{A}/blockstates/{name}.json', {"variants": variants})
def itemdef(name, model_id): w(f'{A}/items/{name}.json', {"model":{"type":"minecraft:model","model":model_id}})

STAGE = [0,0,1,1,2,2,2,3]
for b in CROPS:
    base = b.replace('_crop','')
    if b in VINES:
        for s in range(4):
            model(f'block/{base}_stage{s}', {"parent":"minecraft:block/cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/{base}_stage{s}"}})
            model(f'block/{base}_stage{s}_trellis', {"parent":f"{NS}:block/template_trellis_vine","render_type":"minecraft:cutout",
                "textures":{"lattice":f"{NS}:block/bamboo_trellis","cross":f"{NS}:block/{base}_stage{s}","particle":f"{NS}:block/{base}_stage{s}"}})
        v={}
        for a in range(8):
            v[f"age={a},trellis=false"]={"model":f"{NS}:block/{base}_stage{STAGE[a]}"}
            v[f"age={a},trellis=true"]={"model":f"{NS}:block/{base}_stage{STAGE[a]}_trellis"}
        bstate(b, v)
        continue
    if b == 'water_spinach_crop':
        bstate(b, {f"age={a}": {"model": f"{NS}:block/{base}_stage{STAGE[a]}"} for a in range(8)})
        continue
    for s in range(4):
        model(f'block/{base}_stage{s}', {"parent":"farmersdelight:block/template_crop_cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/{base}_stage{s}"}})
    bstate(b, {f"age={a}": {"model": f"{NS}:block/{base}_stage{STAGE[a]}"} for a in range(8)})
for s in range(4):
    model(f'block/banana_stalk_stage{s}', {"parent":"minecraft:block/cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/banana_stalk_stage{s}"}})
    model(f'block/banana_canopy_stage{s}', {"parent":"minecraft:block/cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/banana_canopy_stage{s}"}})
bstate('banana_stalk', {f"age={a}": {"model": f"{NS}:block/banana_stalk_stage{a}"} for a in range(4)})
bstate('banana_canopy', {f"age={a}": {"model": f"{NS}:block/banana_canopy_stage{a}"} for a in range(4)})
PLANE=lambda f,t,faces: {"from":f,"to":t,"shade_direction_override":"up","faces":{k:{"uv":[0,0,16,16],"texture":tex} for k,tex in faces}}
CROSS=[{"from":[0.8,0,8],"to":[15.2,16,8],"rotation":{"origin":[8,8,8],"axis":"y","angle":45,"rescale":True},"shade_direction_override":"up",
        "faces":{"north":{"uv":[0,0,16,16],"texture":"#cross"},"south":{"uv":[0,0,16,16],"texture":"#cross"}}},
       {"from":[8,0,0.8],"to":[8,16,15.2],"rotation":{"origin":[8,8,8],"axis":"y","angle":45,"rescale":True},"shade_direction_override":"up",
        "faces":{"west":{"uv":[0,0,16,16],"texture":"#cross"},"east":{"uv":[0,0,16,16],"texture":"#cross"}}}]
LATTICE=[PLANE([0,0,8],[16,16,8],[("north","#lattice"),("south","#lattice")]), PLANE([8,0,0],[8,16,16],[("west","#lattice"),("east","#lattice")])]
model('block/template_trellis', {"ambientocclusion":False,"textures":{"particle":"#lattice"},"elements":LATTICE})
model('block/template_trellis_vine', {"ambientocclusion":False,"elements":LATTICE+CROSS})
model('block/bamboo_trellis', {"parent":f"{NS}:block/template_trellis","render_type":"minecraft:cutout","textures":{"lattice":f"{NS}:block/bamboo_trellis"}})
bstate('bamboo_trellis', {"": {"model": f"{NS}:block/bamboo_trellis"}})
# nia phơi chè
def box(f, t, tex, faces=('up','down','north','south','west','east'), uvs=None):
    return {"from": f, "to": t, "faces": {k: ({"texture": tex} if not uvs or k not in uvs else {"texture": tex, "uv": uvs[k]}) for k in faces}}
TRAY = [box([0,0,0],[16,1,16],"#tray"), box([0,1,0],[16,2,1],"#rim"), box([0,1,15],[16,2,16],"#rim"), box([0,1,1],[1,2,15],"#rim"), box([15,1,1],[16,2,15],"#rim")]
model('block/tea_drying_tray', {"parent":"minecraft:block/block","textures":{"particle":f"{NS}:block/tea_drying_tray","tray":f"{NS}:block/tea_drying_tray","rim":f"{NS}:block/tea_drying_tray_rim"},"elements":TRAY})
for st in ['fresh','withered','black']:
    model(f'block/tea_drying_tray_{st}', {"parent":"minecraft:block/block","render_type":"minecraft:cutout",
        "textures":{"particle":f"{NS}:block/tea_drying_tray","tray":f"{NS}:block/tea_drying_tray","rim":f"{NS}:block/tea_drying_tray_rim","leaves":f"{NS}:block/tea_drying_tray_{st}"},
        "elements":TRAY+[{"from":[1,1.1,1],"to":[15,1.1,15],"faces":{"up":{"texture":"#leaves","uv":[1,1,15,15]}}}]})
bstate('tea_drying_tray', {"stage=empty":{"model":f"{NS}:block/tea_drying_tray"}, **{f"stage={st}":{"model":f"{NS}:block/tea_drying_tray_{st}"} for st in ['fresh','withered','black']}})
itemdef('tea_drying_tray', f"{NS}:block/tea_drying_tray")
w(f'data/{NS}/loot_table/blocks/tea_drying_tray.json', survive_self('tea_drying_tray'))
# ấm trà (vòi quay về hướng FACING; mô hình gốc quay về bắc)
POT = [box([5,0,5],[11,6,11],"#pot",uvs={"up":[5,5,11,11],"down":[5,5,11,11],"north":[5,10,11,16],"south":[5,10,11,16],"west":[5,10,11,16],"east":[5,10,11,16]}),
       box([6,6,6],[10,7,10],"#pot",uvs={"up":[0,0,4,4],"north":[0,4,4,5],"south":[0,4,4,5],"west":[0,4,4,5],"east":[0,4,4,5]}),
       box([7.5,7,7.5],[8.5,8,8.5],"#pot",uvs={k:[12,0,13,1] for k in ['up','north','south','west','east']}),
       box([7,2,3],[9,4,5],"#pot",uvs={k:[12,4,14,6] for k in ['up','down','north','south','west','east']}),
       box([7.25,4,2],[8.75,5.5,3.5],"#pot",uvs={k:[12,4,14,6] for k in ['up','down','north','south','west','east']}),
       box([7.5,2,11],[8.5,5,12.5],"#pot",uvs={k:[14,0,16,3] for k in ['up','down','north','south','west','east']})]
model('block/teapot', {"parent":"minecraft:block/block","textures":{"particle":f"{NS}:block/teapot","pot":f"{NS}:block/teapot"},"elements":POT,
    "display":{"gui":{"rotation":[30,225,0],"translation":[0,2,0],"scale":[1.2,1.2,1.2]},"ground":{"translation":[0,3,0],"scale":[0.5,0.5,0.5]},
               "fixed":{"scale":[1,1,1]},"thirdperson_righthand":{"rotation":[75,45,0],"translation":[0,2.5,0],"scale":[0.6,0.6,0.6]},
               "firstperson_righthand":{"rotation":[0,45,0],"translation":[0,2,0],"scale":[0.7,0.7,0.7]}}})
bstate('teapot', {f"facing={f}": ({"model":f"{NS}:block/teapot","y":r} if r else {"model":f"{NS}:block/teapot"}) for f,r in [('north',0),('east',90),('south',180),('west',270)]})
itemdef('teapot', f"{NS}:block/teapot")
# chén trà đặt xuống
for tea in ['none','green','oolong','black','lotus']:
    model(f'block/tea_cup_{tea}', {"parent":"minecraft:block/block","textures":{"particle":f"{NS}:block/tea_cup","side":f"{NS}:block/tea_cup","top":f"{NS}:block/tea_cup_top_{tea}"},
        "elements":[box([5,0,5],[11,4,11],"#side",uvs={k:[5,12,11,16] for k in ['north','south','west','east']} | {"down":[5,5,11,11]}),
                    {"from":[5,4,5],"to":[11,4,11],"faces":{"up":{"texture":"#top","uv":[5,5,11,11]}}}]})
bstate('tea_cup', {f"tea={t}": {"model": f"{NS}:block/tea_cup_{t}"} for t in ['none','green','oolong','black','lotus']})
w(f'data/{NS}/loot_table/blocks/tea_cup.json', {"type":"minecraft:block","pools":[{"rolls":1,"entries":[{"type":"minecraft:alternatives","children":[
    {"type":"minecraft:item","name":g(f'cup_of_{t}_tea'),"condition":{"type":"minecraft:match_block","blocks":g('tea_cup'),"state":{"tea":t}}} for t in ['green','oolong','black','lotus']]
    +[{"type":"minecraft:item","name":g('tea_cup')}]}],"condition":{"type":"minecraft:survives_explosion"}}],"random_sequence":f"{NS}:blocks/tea_cup"})
tag('minecraft/tags/block/mineable/pickaxe', [g('teapot'), g('tea_cup')])
w(f'data/{NS}/loot_table/blocks/teapot.json', survive_self('teapot'))
w(f'data/{NS}/loot_table/blocks/bamboo_trellis.json', survive_self('bamboo_trellis'))
for b in WILD:
    if b != 'wild_water_spinach': model(f'block/{b}', {"parent":"minecraft:block/cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/{b}"}})
    bstate(b, {"": {"model": f"{NS}:block/{b}"}})
    model(f'item/{b}', {"parent":"minecraft:item/generated","textures":{"layer0":f"{NS}:block/{b}"}})
    itemdef(b, f"{NS}:item/{b}")
for b in CRATES:
    if b.endswith('bag'):
        model(f'block/{b}', {"parent":"minecraft:block/cube","textures":{"down":"farmersdelight:block/rice_bag_bottom","east":"farmersdelight:block/rice_bag_side",
            "north":"farmersdelight:block/rice_bag_side_tied","particle":f"{NS}:block/{b}_top","south":"farmersdelight:block/rice_bag_side_tied",
            "up":f"{NS}:block/{b}_top","west":"farmersdelight:block/rice_bag_side"}})
    else:
        model(f'block/{b}', {"parent":"minecraft:block/cube_bottom_top","textures":{"bottom":"farmersdelight:block/crate_bottom",
            "side":f"{NS}:block/{b}_side","top":f"{NS}:block/{b}_top"}})
    bstate(b, {"": {"model": f"{NS}:block/{b}"}})
    itemdef(b, f"{NS}:block/{b}")
# ---------------- cây ăn quả ----------------
FRUIT_TREES = {  # loại: (gỗ thân, quả, kiểu quả, thân cao, ngẫu nhiên, bán kính tán, cao tán, tán ngẫu nhiên tag sinh tự nhiên, độ hiếm)
  'lychee':    ('minecraft:oak_log', 'lychee', 'none', 4, 2, 3, 3, 12),
  'longan':    ('minecraft:oak_log', 'longan', 'none', 4, 2, 3, 3, 14),
  'orange':    ('minecraft:oak_log', 'orange', 'none', 3, 1, 2, 3, 16),
  'tangerine': ('minecraft:oak_log', 'tangerine', 'none', 2, 1, 2, 2, 20),
  'pomelo':    ('minecraft:oak_log', 'pomelo', 'below', 4, 1, 2, 3, 16),
  'jackfruit': ('minecraft:jungle_log', 'jackfruit', 'trunk', 5, 2, 2, 3, 12),
}
CUTOUT = "minecraft:cutout"
for kind,(log,fruit,hang,bh,ra,rad,fh,rar) in FRUIT_TREES.items():
    leaves = f'{kind}_leaves'; sap = f'{kind}_sapling'
    deco = []
    if hang == 'below':
        deco = [{"type":"minecraft:attached_to_leaves","block_provider":{"id":g('hanging_pomelo'),"properties":{"age":"2"}},"directions":["down"],
                 "exclusion_radius_xz":1,"exclusion_radius_y":0,"probability":0.12,"required_empty_blocks":1}]
    elif hang == 'trunk':
        deco = [{"type":"minecraft:attached_to_logs","block_provider":{"id":g('hanging_jackfruit'),"properties":{"age":"2"}},
                 "directions":["north","south","east","west"],"probability":0.18}]
    w(f'data/{NS}/worldgen/feature/{kind}_tree.json', {"type":"minecraft:tree","below_trunk_provider":"minecraft:soil_beneath_tree","decorators":deco,
        "foliage_placer":{"type":"minecraft:blob_foliage_placer","height":fh,"offset":0,"radius":rad},
        "foliage_provider":{"id":g(leaves),"properties":{"age":"0","distance":"7","persistent":"false","waterlogged":"false"}},
        "ignore_vines":True,"minimum_size":{"type":"minecraft:two_layers_feature_size"},
        "trunk_placer":{"type":"minecraft:straight_trunk_placer","base_height":bh,"height_rand_a":ra,"height_rand_b":0},
        "trunk_provider":{"id":log,"properties":{"axis":"y"}}})
    w(f'data/{NS}/worldgen/placed_feature/trees_{kind}.json', {"feature":f"{NS}:{kind}_tree","placement":[
        {"type":"minecraft:rarity_filter","chance":rar},{"type":"minecraft:in_square"},
        {"type":"minecraft:surface_water_depth_filter","max_water_depth":0},{"type":"minecraft:heightmap","heightmap":"OCEAN_FLOOR"},
        {"type":"minecraft:biome"},{"type":"minecraft:block_predicate_filter","predicate":{"type":"minecraft:would_survive","state":g(sap)}}]})
    # lá: 4 giai đoạn (quả to thì giai đoạn 2-3 dùng hình ra hoa)
    for a in range(4):
        st = a if hang == 'none' else min(a, 1)
        model(f'block/{leaves}_age{a}', {"parent":"minecraft:block/leaves","render_type":CUTOUT,"textures":{"all":f"{NS}:block/{leaves}_stage{st}"}})
    bstate(leaves, {f"age={a}": {"model": f"{NS}:block/{leaves}_age{a}"} for a in range(4)})
    itemdef(leaves, f"{NS}:block/{leaves}_age0")
    model(f'block/{sap}', {"parent":"minecraft:block/cross","render_type":CUTOUT,"textures":{"cross":f"{NS}:block/{sap}"}})
    bstate(sap, {"stage=0": {"model": f"{NS}:block/{sap}"}, "stage=1": {"model": f"{NS}:block/{sap}"}})
    model(f'item/{sap}', {"parent":"minecraft:item/generated","textures":{"layer0":f"{NS}:block/{sap}"}})
    itemdef(sap, f"{NS}:item/{sap}")
    w(f'data/{NS}/loot_table/blocks/{sap}.json', survive_self(sap))
    shear = {"type":"minecraft:any_of","terms":["minecraft:tool/can_shear","minecraft:tool/can_silk_touch"]}
    pools = [{"entries":[{"type":"minecraft:alternatives","children":[
                {"type":"minecraft:item","condition":shear,"name":g(leaves)},
                {"type":"minecraft:item","condition":{"type":"minecraft:all_of","terms":[{"type":"minecraft:survives_explosion"},
                    {"type":"minecraft:table_bonus","chances":[0.05,0.0625,0.083333336,0.1],"enchantment":"minecraft:fortune"}]},"name":g(sap)}]}],"rolls":1},
             {"condition":{"type":"minecraft:inverted","term":shear},"entries":[{"type":"minecraft:item","condition":{"type":"minecraft:table_bonus",
                "chances":[0.02,0.022222223,0.025,0.033333335,0.1],"enchantment":"minecraft:fortune"},
                "modifier":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","max":2,"min":1}},{"type":"minecraft:explosion_decay"}],"name":"minecraft:stick"}],"rolls":1}]
    if hang == 'none':
        pools.append({"condition":{"type":"minecraft:match_block","blocks":g(leaves),"state":{"age":"3"}},"entries":[{"type":"minecraft:item","name":g(fruit),
            "modifier":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","max":2,"min":1}}]}],"rolls":1})
    w(f'data/{NS}/loot_table/blocks/{leaves}.json', {"type":"minecraft:block","pools":pools})
# quả to treo
for hb,fruit,boxes in [('hanging_pomelo','pomelo',[([6,10,6],[10,16,10]),([5,7,5],[11,16,11]),([4,5,4],[12,16,12])]),
                       ('hanging_jackfruit','jackfruit',[([5,6,5],[11,13,11]),([4,3,4],[12,14,12]),([3,1,3],[13,15,13])])]:
    for a,(f,t) in enumerate(boxes):
        model(f'block/{hb}_age{a}', {"parent":"minecraft:block/block","textures":{"particle":f"{NS}:block/{hb}_stage{a}","fruit":f"{NS}:block/{hb}_stage{a}"},
            "elements":[box(f,t,"#fruit",uvs={"up":[f[0],f[2],t[0],t[2]],"down":[f[0],f[2],t[0],t[2]],
                **{k:[f[0],16-t[1],t[0],16-f[1]] for k in ['north','south','west','east']}})]})
    bstate(hb, {f"age={a}": {"model": f"{NS}:block/{hb}_age{a}"} for a in range(3)})
    w(f'data/{NS}/loot_table/blocks/{hb}.json', {"type":"minecraft:block","pools":[{"condition":{"type":"minecraft:match_block","blocks":g(hb),"state":{"age":"2"}},
        "entries":[{"type":"minecraft:item","name":g(fruit)}],"rolls":1}]})
LEAVES = [f'{k}_leaves' for k in FRUIT_TREES]; SAPS = [f'{k}_sapling' for k in FRUIT_TREES]
for p in ['minecraft/tags/block/leaves','minecraft/tags/item/leaves']: tag(p, [g(x) for x in LEAVES])
tag('minecraft/tags/block/mineable/hoe', [g(x) for x in LEAVES])
for p in ['minecraft/tags/block/saplings','minecraft/tags/item/saplings']: tag(p, [g(x) for x in SAPS])
for fr in ['lychee','longan','orange','tangerine','pomelo','jackfruit']: tag(f'c/tags/item/crops/{fr}', [g(fr)])
tag('c/tags/item/foods/fruit', [g(x) for x in ['pineapple_slice','strawberry','banana','lychee','longan','orange','tangerine','pomelo_segment','jackfruit_pods']])

# ---------------- sen ----------------
PAD = {"from":[0,0.25,0],"to":[16,0.25,16],"faces":{"up":{"uv":[0,0,16,16],"texture":"#pad"},"down":{"uv":[0,16,16,0],"texture":"#pad"}}}
for a in range(4):
    els = [PAD] + (CROSS if a else [])
    tex = {"particle":f"{NS}:block/lotus_pad","pad":f"{NS}:block/lotus_pad"}
    if a: tex["cross"] = f"{NS}:block/lotus_stage{a}"
    model(f'block/lotus_age{a}', {"ambientocclusion":False,"render_type":CUTOUT,"textures":tex,"elements":els})
bstate('lotus', {f"age={a}": {"model": f"{NS}:block/lotus_age{a}"} for a in range(4)})
w(f'data/{NS}/loot_table/blocks/lotus.json', {"type":"minecraft:block","pools":[
    {"entries":[{"type":"minecraft:item","name":g('lotus_leaf')}],"rolls":1},
    {"entries":[{"type":"minecraft:item","name":g('lotus_seeds')}],"rolls":1},
    {"condition":{"type":"minecraft:any_of","terms":[{"type":"minecraft:match_block","blocks":g('lotus'),"state":{"age":"2"}},{"type":"minecraft:match_block","blocks":g('lotus'),"state":{"age":"3"}}]},
     "entries":[{"type":"minecraft:item","name":g('lotus_root'),"modifier":[{"type":"minecraft:set_count","count":{"type":"minecraft:uniform","min":1,"max":2}}]}],"rolls":1}]})
# sen mọc tự nhiên trên mặt nước đầm lầy, sông
w(f'data/{NS}/worldgen/feature/patch_lotus.json', {"type":"minecraft:simple_block","to_place":{"id":g('lotus'),"properties":{"age":"2"}}})
tz=lambda m:{"type":"minecraft:trapezoid","max":m,"min":-m,"plateau":0}
for pid,rar in [('patch_lotus',4),('patch_lotus_river',8)]:
    w(f'data/{NS}/worldgen/placed_feature/{pid}.json', {"feature":f"{NS}:patch_lotus","placement":[
        {"type":"minecraft:rarity_filter","chance":rar},{"type":"minecraft:in_square"},{"type":"minecraft:heightmap","heightmap":"WORLD_SURFACE_WG"},
        {"type":"minecraft:biome"},{"type":"minecraft:count","count":8},{"type":"minecraft:offset","x":tz(6),"y":tz(2),"z":tz(6)},
        {"type":"minecraft:block_predicate_filter","predicate":{"type":"minecraft:all_of","predicates":[
            {"type":"minecraft:matching_blocks","blocks":"minecraft:air"},
            {"type":"minecraft:matching_fluids","offset":[0,-1,0],"fluids":"minecraft:water"}]}}]})

for it in FLAT_ITEMS:
    model(f'item/{it}', {"parent":"minecraft:item/generated","textures":{"layer0":f"{NS}:item/{it}"}})
    itemdef(it, f"{NS}:item/{it}")

json.dump({'crops':list(CROPS),'wild':list(WILD),'crates':list(CRATES),'items':FLAT_ITEMS}, open('/tmp/gdgen/ids.json','w'))
print('ok')
