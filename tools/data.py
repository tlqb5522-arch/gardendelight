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
}
WILD = {  # cây dại: nông sản, hạt (None = nông sản tự trồng)
  'wild_pineapple': ('pineapple', 'pineapple_crown'),
  'wild_cassava': ('cassava', None),
  'wild_kale': ('kale', 'kale_seeds'),
  'wild_strawberries': ('strawberry', 'strawberry_seeds'),
  'wild_banana': ('banana', 'banana_shoot'),
  'wild_water_spinach': ('water_spinach', 'water_spinach_seeds'),
  'wild_taro': ('taro', None),
  'wild_mung_beans': ('mung_beans', None),
}
CRATES = {'pineapple_crate': 'pineapple', 'cassava_crate': 'cassava', 'kale_crate': 'kale',
          'strawberry_crate': 'strawberry', 'banana_crate': 'banana', 'taro_crate': 'taro', 'mung_bean_bag': 'mung_beans'}
FLAT_ITEMS = ['pineapple','pineapple_slice','pineapple_crown','cassava','kale','kale_seeds','strawberry','strawberry_seeds',
  'banana','banana_shoot','water_spinach','water_spinach_seeds','taro','mung_beans',
  'boiled_cassava','cassava_cake','kale_chips','mung_bean_cake','fried_banana','strawberry_jam','fruit_smoothie',
  'pineapple_juice','kale_salad','stir_fried_water_spinach','taro_soup','sticky_rice_with_mung_beans',
  'pineapple_fried_rice','banana_che','mung_bean_che']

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
shapeless('kale_salad', [g('kale'), g('kale'), "#c:crops/tomato", "#c:crops/onion", "minecraft:bowl"], g('kale_salad'))

# ---------------- tag ----------------
def tag(path, values): w(f'data/{path}.json', {"values": values})
def opt(x): return {"id": x, "required": False}
tag(f'{NS}/tags/item/garlic_or_onion', [opt("#c:crops/garlic"), "#c:crops/onion"])
for prod in ['pineapple','cassava','kale','strawberry','banana','water_spinach','taro']:
    tag(f'c/tags/item/crops/{prod}', [g(prod)])
tag('c/tags/item/crops/mung_bean', [g('mung_beans')])
tag('c/tags/item/crops', ["#c:crops/" + x for x in ['pineapple','cassava','kale','strawberry','banana','water_spinach','taro','mung_bean']])
tag('c/tags/item/foods/leafy_green', [g('kale'), g('water_spinach')])
tag('c/tags/item/foods/vegetable', [g('kale'), g('water_spinach'), g('cassava'), g('taro')])
tag('c/tags/item/foods/fruit', [g('pineapple_slice'), g('strawberry'), g('banana')])
tag('c/tags/item/foods/berry', [g('strawberry')])
tag('c/tags/item/foods', ["#c:foods/fruit"])
tag('c/tags/item/seeds', [g('kale_seeds'), g('strawberry_seeds'), g('water_spinach_seeds'), g('pineapple_crown'), g('banana_shoot')])
tag('c/tags/item/storage_blocks', [g(b) for b in CRATES])
tag('farmersdelight/tags/item/wild_crops', [g(b) for b in WILD])
tag('farmersdelight/tags/block/wild_crops', [g(b) for b in WILD])
tag('farmersdelight/tags/item/meals', [g(x) for x in ['kale_salad','stir_fried_water_spinach','taro_soup','sticky_rice_with_mung_beans','pineapple_fried_rice']])
tag('farmersdelight/tags/item/sweets', [g(x) for x in ['cassava_cake','mung_bean_cake','fried_banana','banana_che','mung_bean_che','strawberry_jam']])
tag('farmersdelight/tags/item/drinks', [g('fruit_smoothie'), g('pineapple_juice')])
tag('farmersdelight/tags/item/snacks', [g('kale_chips'), g('boiled_cassava')])
tag('minecraft/tags/block/crops', [g(b) for b in list(CROPS)+['banana_stalk','banana_canopy']])
tag('minecraft/tags/block/maintains_farmland', [g(b) for b in list(CROPS)+['banana_stalk']])
tag('minecraft/tags/block/bee_attractive', [g('strawberry_crop'), g('mung_bean_crop')])
tag('minecraft/tags/block/sword_efficient', [g(b) for b in WILD])
tag('minecraft/tags/block/mineable/axe', [g(b) for b in CRATES if b.endswith('crate')])
tag('minecraft/tags/item/villager_plantable_seeds', [g('kale_seeds'), g('strawberry_seeds'), g('water_spinach_seeds'), g('cassava'), g('taro'), g('mung_beans')])
tag('minecraft/tags/block/villager_plantable_seeds', [])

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
}
for pid,(block,sec,ground,chance) in GEN.items():
    w(f'data/{NS}/worldgen/feature/{pid}.json', patch(block, sec, ground))
    placed = {"feature":g(pid),"placement":[{"type":"minecraft:rarity_filter","chance":chance},{"type":"minecraft:in_square"},
              {"type":"minecraft:count","count":64},{"type":"minecraft:heightmap","heightmap":"MOTION_BLOCKING"},{"type":"minecraft:biome"}]}
    w(f'data/{NS}/worldgen/placed_feature/patch_{pid}.json', placed)
    if pid == 'wild_water_spinach':
        w(f'data/{NS}/worldgen/placed_feature/patch_wild_water_spinach_river.json', dict(placed, placement=[{"type":"minecraft:rarity_filter","chance":30}]+placed["placement"][1:]))

# ---------------- assets ----------------
A = f'assets/{NS}'
def model(name, obj): w(f'{A}/models/{name}.json', obj)
def bstate(name, variants): w(f'{A}/blockstates/{name}.json', {"variants": variants})
def itemdef(name, model_id): w(f'{A}/items/{name}.json', {"model":{"type":"minecraft:model","model":model_id}})

STAGE = [0,0,1,1,2,2,2,3]
for b in CROPS:
    base = b.replace('_crop','')
    for s in range(4):
        model(f'block/{base}_stage{s}', {"parent":"farmersdelight:block/template_crop_cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/{base}_stage{s}"}})
    bstate(b, {f"age={a}": {"model": f"{NS}:block/{base}_stage{STAGE[a]}"} for a in range(8)})
for s in range(4):
    model(f'block/banana_stalk_stage{s}', {"parent":"minecraft:block/cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/banana_stalk_stage{s}"}})
    model(f'block/banana_canopy_stage{s}', {"parent":"minecraft:block/cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/banana_canopy_stage{s}"}})
bstate('banana_stalk', {f"age={a}": {"model": f"{NS}:block/banana_stalk_stage{a}"} for a in range(4)})
bstate('banana_canopy', {f"age={a}": {"model": f"{NS}:block/banana_canopy_stage{a}"} for a in range(4)})
for b in WILD:
    model(f'block/{b}', {"parent":"minecraft:block/cross","render_type":"minecraft:cutout","textures":{"cross":f"{NS}:block/{b}"}})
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
for it in FLAT_ITEMS:
    model(f'item/{it}', {"parent":"minecraft:item/generated","textures":{"layer0":f"{NS}:item/{it}"}})
    itemdef(it, f"{NS}:item/{it}")

json.dump({'crops':list(CROPS),'wild':list(WILD),'crates':list(CRATES),'items':FLAT_ITEMS}, open('/tmp/gdgen/ids.json','w'))
print('ok')
