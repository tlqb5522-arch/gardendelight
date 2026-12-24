"""Đợt 5 gói Overworld (ổi, hồ tiêu, nghệ, lá lốt): sinh dữ liệu, mô hình, thẻ, ngôn ngữ.
Chạy lại được nhiều lần: file riêng thì ghi đè, thẻ dùng chung thì chỉ thêm mục còn thiếu."""
import json, os, copy
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources')
A, D = 'assets/gardendelight/', 'data/gardendelight/'
G = lambda n: n if ':' in n else 'gardendelight:' + n
FD = lambda n: 'farmersdelight:' + n

def w(p, o):
    p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(json.dumps(o, indent=2, ensure_ascii=False) + '\n')
def r(p):
    with open(os.path.join(R, p), encoding='utf-8') as f: return json.load(f)
def tag(p, *vals):
    try: o = r(p)
    except FileNotFoundError: o = {'values': []}
    for v in vals:
        if v not in o['values']: o['values'].append(v)
    w(p, o)
def clone(src, dst, a, b):
    """Chép file của một cây có sẵn, đổi tên a thành b."""
    s = json.dumps(r(src)).replace(a, b); w(dst, json.loads(s))

# ---- Mô hình ----
def item(n, tex=None):
    w(A + f'items/{n}.json', {'model': {'type': 'minecraft:model', 'model': f'gardendelight:item/{n}'}})
    w(A + f'models/item/{n}.json', {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'gardendelight:' + (tex or f'item/{n}')}})
def block_item(n, model=None):
    w(A + f'items/{n}.json', {'model': {'type': 'minecraft:model', 'model': f'gardendelight:block/{model or n}'}})
def drop_self(n):
    w(D + f'loot_table/blocks/{n}.json', {'type': 'minecraft:block', 'pools': [{'condition': {'type': 'minecraft:survives_explosion'}, 'entries': [{'type': 'minecraft:item', 'name': G(n)}], 'rolls': 1}]})
def crate(n, of):
    for p in ('blockstates', 'models/block'): clone(A + f'{p}/taro_crate.json', A + f'{p}/{n}.json', 'taro_crate', n)
    block_item(n); drop_self(n); pack(n, of, f'{of}_from_crate')
def pack(n, of, back):
    w(D + f'recipe/{n}.json', {'type': 'minecraft:crafting_shaped', 'category': 'building', 'key': {'#': G(of)}, 'pattern': ['###'] * 3, 'result': {'id': G(n), 'count': 1}})
    w(D + f'recipe/{back}.json', {'type': 'minecraft:crafting_shapeless', 'category': 'misc', 'ingredients': [G(n)], 'result': {'id': G(of), 'count': 9}})

for f in ['blockstates/longan_leaves', 'blockstates/longan_sapling', 'items/longan_leaves', 'items/longan_sapling', 'models/block/longan_sapling', 'models/item/longan_sapling'] + [f'models/block/longan_leaves_age{i}' for i in range(4)]:
    clone(A + f + '.json', A + f.replace('longan', 'guava') + '.json', 'longan', 'guava')
for f in ['loot_table/blocks/longan_leaves', 'loot_table/blocks/longan_sapling', 'worldgen/feature/longan_tree', 'worldgen/feature/sapling/longan_tree', 'worldgen/placed_feature/trees_longan']:
    clone(D + f + '.json', D + f.replace('longan', 'guava') + '.json', 'longan', 'guava')
o = r(D + 'worldgen/placed_feature/trees_guava.json'); o['placement'][0]['chance'] = 8; w(D + 'worldgen/placed_feature/trees_guava.json', o)

for crop, plant, src in (('turmeric', 'turmeric', 'taro'), ('lolot', 'lolot_leaf', 'green_onion')):
    clone(A + f'blockstates/{src}_crop.json', A + f'blockstates/{crop}_crop.json', src, crop)
    for i in range(4): clone(A + f'models/block/{src}_stage{i}.json', A + f'models/block/{crop}_stage{i}.json', src, crop)
    o = json.dumps(r(D + f'loot_table/blocks/{src}_crop.json')).replace(f'{src}_crop', '@').replace(f'gardendelight:{src}', G(plant)).replace('@', f'{crop}_crop')
    w(D + f'loot_table/blocks/{crop}_crop.json', json.loads(o))
    clone(A + 'blockstates/wild_taro.json', A + f'blockstates/wild_{crop}.json', 'taro', crop)
    clone(A + 'models/block/wild_taro.json', A + f'models/block/wild_{crop}.json', 'taro', crop)
    item(f'wild_{crop}', f'block/wild_{crop}')
    o = json.dumps(r(D + 'loot_table/blocks/wild_taro.json')).replace('wild_taro', f'wild_{crop}').replace('"gardendelight:taro"', f'"{G(plant)}"')
    w(D + f'loot_table/blocks/wild_{crop}.json', json.loads(o))
    clone(D + 'worldgen/feature/wild_taro.json', D + f'worldgen/feature/wild_{crop}.json', 'taro', crop)
    clone(D + 'worldgen/placed_feature/patch_wild_taro.json', D + f'worldgen/placed_feature/patch_wild_{crop}.json', 'taro', crop)

# Hồ tiêu: tấm phẳng áp vào thân cây (facing = hướng có thân), vẽ cả hai mặt
for i in range(4):
    w(A + f'models/block/pepper_vine_stage{i}.json', {
        'ambientocclusion': False, 'render_type': 'minecraft:cutout',
        'textures': {'particle': f'gardendelight:block/pepper_vine_stage{i}', 'vine': f'gardendelight:block/pepper_vine_stage{i}'},
        'elements': [
            {'from': [0, 0, 0.6], 'to': [16, 16, 0.6], 'shade': False, 'faces': {
                'north': {'uv': [16, 0, 0, 16], 'texture': '#vine'}, 'south': {'uv': [0, 0, 16, 16], 'texture': '#vine'}}},
            {'from': [0, 0, 1.6], 'to': [16, 16, 1.6], 'shade': False, 'faces': {
                'north': {'uv': [0, 0, 16, 16], 'texture': '#vine'}, 'south': {'uv': [16, 0, 0, 16], 'texture': '#vine'}}}]})
ROT = {'north': 0, 'east': 90, 'south': 180, 'west': 270}
w(A + 'blockstates/pepper_vine.json', {'variants': {f'age={i},facing={d}': ({'model': f'gardendelight:block/pepper_vine_stage{i}', 'y': y} if y else {'model': f'gardendelight:block/pepper_vine_stage{i}'}) for i in range(4) for d, y in ROT.items()}})
w(D + 'loot_table/blocks/pepper_vine.json', {'type': 'minecraft:block', 'modifier': {'type': 'minecraft:explosion_decay'}, 'pools': [
    {'entries': [{'type': 'minecraft:item', 'name': G('fresh_peppercorns')}], 'rolls': 1},
    {'condition': {'type': 'minecraft:match_block', 'blocks': G('pepper_vine'), 'state': {'age': '3'}}, 'entries': [{'type': 'minecraft:item', 'name': G('fresh_peppercorns'),
     'modifier': [{'type': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': 1, 'max': 2}}, {'type': 'minecraft:apply_bonus', 'enchantment': 'minecraft:fortune', 'formula': 'minecraft:uniform_bonus_count', 'parameters': {'bonusMultiplier': 1}}]}], 'rolls': 1}]})
OFF = {'north': [0, 0, -1], 'south': [0, 0, 1], 'west': [-1, 0, 0], 'east': [1, 0, 0]}
tri = lambda n: {'type': 'minecraft:trapezoid', 'max': n, 'min': -n, 'plateau': 0}
w(D + 'worldgen/feature/pepper_vine.json', {'type': 'farmersdelight:in_order', 'features': [
    {'feature': {'type': 'minecraft:simple_block', 'to_place': {'type': 'minecraft:simple', 'state': {'id': G('pepper_vine'), 'properties': {'age': '3' if k % 2 else '2', 'facing': d}}}},
     'placement': [{'type': 'minecraft:offset', 'x': tri(3), 'y': {'type': 'minecraft:uniform', 'min_inclusive': 0, 'max_inclusive': 6}, 'z': tri(3)},
                   {'type': 'minecraft:block_predicate_filter', 'predicate': {'type': 'minecraft:all_of', 'predicates': [
                       {'type': 'minecraft:matching_blocks', 'blocks': 'minecraft:air'},
                       {'type': 'minecraft:matching_block_tag', 'tag': 'minecraft:logs', 'offset': OFF[d]}]}}]}
    for k, d in enumerate(['north', 'south', 'west', 'east'])]})
w(D + 'worldgen/placed_feature/patch_pepper_vine.json', {'feature': G('pepper_vine'), 'placement': [
    {'type': 'minecraft:rarity_filter', 'chance': 3}, {'type': 'minecraft:in_square'}, {'type': 'minecraft:count', 'count': 64},
    {'type': 'minecraft:heightmap', 'heightmap': 'MOTION_BLOCKING_NO_LEAVES'}, {'type': 'minecraft:biome'}]})
for p in ('blockstates', 'models/block'): clone(A + f'{p}/tea_leaf_bag.json', A + f'{p}/black_pepper_bag.json', 'tea_leaf_bag', 'black_pepper_bag')
block_item('black_pepper_bag'); drop_self('black_pepper_bag'); pack('black_pepper_bag', 'black_pepper', 'black_pepper_from_bag')
crate('guava_crate', 'guava'); crate('turmeric_crate', 'turmeric'); crate('lolot_crate', 'lolot_leaf')

ITEMS = {  # id: (tiếng Việt, tiếng Anh)
 'guava': ('Ổi', 'Guava'), 'guava_slices': ('Ổi cắt miếng', 'Guava Slices'), 'guava_with_pepper_salt': ('Ổi chấm muối tiêu', 'Guava with Pepper Salt'),
 'dried_guava': ('Ổi sấy dẻo', 'Dried Guava'), 'guava_tart': ('Bánh nhân ổi', 'Guava Tart'), 'guava_popsicle': ('Kem que ổi', 'Guava Popsicle'),
 'guava_jam': ('Mứt ổi', 'Guava Jam'), 'guava_juice': ('Nước ép ổi', 'Guava Juice'), 'guava_smoothie': ('Sinh tố ổi', 'Guava Smoothie'),
 'guava_leaf_tea': ('Trà lá ổi', 'Guava Leaf Tea'), 'guava_salad': ('Gỏi ổi', 'Guava Salad'), 'guava_glazed_chicken': ('Gà sốt ổi', 'Guava Glazed Chicken'),
 'turmeric': ('Nghệ', 'Turmeric'), 'turmeric_powder': ('Bột nghệ', 'Turmeric Powder'), 'turmeric_chicken_curry': ('Cà ri gà nghệ', 'Turmeric Chicken Curry'),
 'banh_xeo': ('Bánh xèo', 'Bánh Xèo'), 'golden_milk': ('Sữa nghệ mật ong', 'Golden Milk'),
 'fresh_peppercorns': ('Tiêu xanh', 'Fresh Peppercorns'), 'black_pepper': ('Tiêu đen', 'Black Pepper'), 'black_pepper_beef': ('Bò xào tiêu đen', 'Black Pepper Beef'),
 'braised_pepper_fish': ('Cá kho tiêu', 'Braised Pepper Fish'), 'lolot_leaf': ('Lá lốt', 'Lolot Leaf'), 'raw_beef_in_lolot': ('Bò lá lốt sống', 'Raw Beef in Lolot Leaf'),
 'beef_in_lolot': ('Bò lá lốt', 'Grilled Beef in Lolot Leaf'), 'lolot_soup': ('Canh lá lốt', 'Lolot Soup'), 'lolot_omelette': ('Trứng rán lá lốt', 'Lolot Omelette')}
BLOCKS = {'guava_leaves': ('Lá ổi', 'Guava Leaves'), 'guava_sapling': ('Cây ổi non', 'Guava Sapling'), 'guava_crate': ('Thùng ổi', 'Guava Crate'),
 'pepper_vine': ('Dây hồ tiêu', 'Pepper Vine'), 'black_pepper_bag': ('Bao tiêu đen', 'Bag of Black Pepper'), 'turmeric_crop': ('Cây nghệ', 'Turmeric Crop'),
 'wild_turmeric': ('Nghệ dại', 'Wild Turmeric'), 'turmeric_crate': ('Thùng nghệ', 'Turmeric Crate'), 'lolot_crop': ('Cây lá lốt', 'Lolot Crop'),
 'wild_lolot': ('Lá lốt dại', 'Wild Lolot'), 'lolot_crate': ('Thùng lá lốt', 'Lolot Crate')}
MISC = {'tooltip.gardendelight.fresh_peppercorns': ('Trồng vào mặt bên thân cây gỗ', 'Plant on the side of a log'),
 'tooltip.gardendelight.lolot_leaf': ('Trồng trên đất canh tác, chỉ lớn ở chỗ râm', 'Plant on farmland, only grows in the shade'),
 'advancements.gardendelight.black_pepper.title': ('Cay mà thơm', 'Spice Trade'), 'advancements.gardendelight.black_pepper.description': ('Phơi sấy tiêu xanh thành tiêu đen', 'Dry fresh peppercorns into black pepper'),
 'advancements.gardendelight.guava_feast.title': ('Mê ổi', 'Going Guava'), 'advancements.gardendelight.guava_feast.description': ('Có cùng lúc ổi chấm muối tiêu, bánh nhân ổi, gỏi ổi và gà sốt ổi', 'Hold guava with pepper salt, a guava tart, guava salad and guava glazed chicken at once'),
 'advancements.gardendelight.all_fruits.description': ('Có cùng lúc vải, nhãn, cam, quýt, bưởi, mít, chuối, dứa, thanh long và ổi', None)}
for i in ITEMS: item(i)

# ---- Công thức ----
def craft(n, *ing, count=1, cat='misc', name=None):
    w(D + f'recipe/{name or n}.json', {'type': 'minecraft:crafting_shapeless', 'category': cat, 'ingredients': [x if x[0] == '#' else G(x) for x in ing], 'result': {'id': G(n), 'count': count}})
def cook(n, *ing, tab='meals', count=1):
    w(D + f'recipe/cooking/{n}.json', {'type': 'farmersdelight:cooking', 'cookingtime': 200, 'experience': 1.0, 'ingredients': [x if x[0] == '#' else G(x) for x in ing], 'recipe_book_tab': tab, 'result': {'id': G(n), 'count': count}})
def cut(src, n, count, name=None):
    w(D + f'recipe/cutting/{name or src}.json', {'type': 'farmersdelight:cutting', 'ingredients': [G(src)], 'result': [{'item': {'count': count, 'id': G(n)}}], 'tool': '#c:tools/knife'})
def heat(n, src, cat='food'):
    for t, s, time in (('smelting', '', 200), ('smoking', '_from_smoking', 100), ('campfire_cooking', '_from_campfire_cooking', 600)):
        w(D + f'recipe/{n}{s}.json', {'type': 'minecraft:' + t, 'category': cat, 'cookingtime': time, 'experience': 0.35, 'ingredient': G(src), 'result': {'id': G(n)}})
SUGAR, BOTTLE, BOWL = 'minecraft:sugar', 'minecraft:glass_bottle', 'minecraft:bowl'
# Ổi: 11 công thức
cut('guava', 'guava_slices', 3)
craft('guava_with_pepper_salt', 'guava_slices', 'guava_slices', 'black_pepper')
heat('dried_guava', 'guava_slices')
craft('guava_tart', FD('pie_crust'), 'guava', 'guava', SUGAR)
craft('guava_popsicle', 'guava', 'guava', 'minecraft:ice', 'minecraft:stick')
craft('guava_juice', 'guava', 'guava', BOTTLE)
craft('guava_smoothie', 'guava', 'guava', '#c:drinks/milk', SUGAR, BOTTLE)
craft('guava_salad', 'guava_slices', 'guava_slices', '#c:foods/cooked_chicken', 'vietnamese_coriander', BOWL)
cook('guava_jam', 'guava', 'guava', 'guava', SUGAR, tab='drinks')
cook('guava_leaf_tea', 'guava_leaves', 'guava_leaves', tab='drinks')
cook('guava_glazed_chicken', '#c:foods/raw_chicken', 'guava', 'guava', '#c:crops/onion', 'black_pepper')
# Hồ tiêu
heat('black_pepper', 'fresh_peppercorns', 'misc')
cook('black_pepper_beef', '#c:foods/raw_beef', 'black_pepper', 'black_pepper', '#c:crops/onion', 'green_onion')
cook('braised_pepper_fish', '#c:foods/raw_fish', 'black_pepper', SUGAR, 'green_onion')
# Nghệ
cut('turmeric', 'turmeric_powder', 2)
craft('minecraft:yellow_dye', 'turmeric', name='yellow_dye_from_turmeric')
cook('turmeric_chicken_curry', '#c:foods/raw_chicken', 'turmeric_powder', 'minecraft:potato', 'minecraft:carrot', '#gardendelight:garlic_or_onion')
cook('banh_xeo', FD('rice'), 'turmeric_powder', '#c:foods/raw_pork', '#minecraft:eggs', 'mung_beans')
cook('golden_milk', 'turmeric_powder', '#c:drinks/milk', 'minecraft:honey_bottle', tab='drinks')
# Lá lốt
craft('raw_beef_in_lolot', FD('minced_beef'), 'lolot_leaf', 'lolot_leaf', 'black_pepper', count=2)
heat('beef_in_lolot', 'raw_beef_in_lolot')
cook('lolot_soup', 'lolot_leaf', 'lolot_leaf', '#c:foods/raw_pork', '#gardendelight:garlic_or_onion')
cook('lolot_omelette', '#minecraft:eggs', '#minecraft:eggs', 'lolot_leaf', tab='misc')

# ---- Thẻ ----
C, F, M = 'data/c/tags/item/', 'data/farmersdelight/tags/', 'data/minecraft/tags/'
for t, i in (('guava', 'guava'), ('turmeric', 'turmeric'), ('lolot', 'lolot_leaf'), ('black_pepper', 'fresh_peppercorns')):
    tag(C + f'crops/{t}.json', G(i))
    if t != 'guava': tag(C + 'crops.json', f'#c:crops/{t}')
tag(C + 'foods/fruits/guava.json', G('guava'), G('guava_slices'))
tag(C + 'foods/fruit.json', G('guava'), G('guava_slices'))
tag(C + 'foods/leafy_green.json', G('lolot_leaf')); tag(C + 'foods/vegetable.json', G('turmeric'))
tag(C + 'storage_blocks.json', *map(G, ('guava_crate', 'turmeric_crate', 'lolot_crate', 'black_pepper_bag')))
# Không có Fruits Delight thì ba thẻ này thiếu và thế giới không tạo được: tự kèm, mục nào có thì nhận.
for f in ('orange', 'lychee', 'pineapple'): tag(C + f'foods/fruits/{f}.json', {'id': f'fruitsdelight:{f}', 'required': False})
tag(F + 'item/drinks.json', *map(G, ('guava_juice', 'guava_smoothie', 'guava_leaf_tea', 'golden_milk')))
tag(F + 'item/meals.json', *map(G, ('guava_salad', 'guava_glazed_chicken', 'black_pepper_beef', 'braised_pepper_fish', 'turmeric_chicken_curry', 'banh_xeo', 'lolot_soup')))
tag(F + 'item/snacks.json', *map(G, ('guava_with_pepper_salt', 'dried_guava', 'beef_in_lolot', 'lolot_omelette')))
tag(F + 'item/sweets.json', *map(G, ('guava_tart', 'guava_popsicle', 'guava_jam')))
W = [G('wild_turmeric'), G('wild_lolot')]
tag(F + 'item/wild_crops.json', *W); tag(F + 'block/wild_crops.json', *W); tag(M + 'block/sword_efficient.json', *W, G('pepper_vine'))
tag(M + 'block/crops.json', G('turmeric_crop'), G('lolot_crop')); tag(M + 'block/maintains_farmland.json', G('turmeric_crop'), G('lolot_crop'))
tag(M + 'block/climbable.json', G('pepper_vine')); tag(M + 'item/villager_plantable_seeds.json', G('turmeric'), G('lolot_leaf'))
for t in ('block/leaves', 'item/leaves', 'block/mineable/hoe'): tag(M + t + '.json', G('guava_leaves'))
for t in ('block/saplings', 'item/saplings'): tag(M + t + '.json', G('guava_sapling'))
tag(M + 'block/mineable/axe.json', *map(G, ('guava_crate', 'turmeric_crate', 'lolot_crate', 'pepper_vine')))

# ---- Thành tựu ----
def edit(p, f):
    o = r(D + f'advancement/{p}.json'); f(o); w(D + f'advancement/{p}.json', o)
def add(l, *v):
    for x in v:
        if x not in l: l.append(x)
edit('root', lambda o: add(o['criteria']['produce']['conditions']['items'][0]['items'], *map(G, ('guava', 'fresh_peppercorns', 'turmeric', 'lolot_leaf'))))
edit('plant_sapling', lambda o: add(o['criteria']['c']['conditions']['location']['blocks'], G('guava_sapling')))
edit('all_fruits', lambda o: add(o['criteria']['c']['conditions']['items'], {'items': G('guava')}))
def adv(n, icon, parent, items, frame='task'):
    w(D + f'advancement/{n}.json', {'display': {'icon': {'id': G(icon)}, 'title': {'translate': f'advancements.gardendelight.{n}.title'}, 'description': {'translate': f'advancements.gardendelight.{n}.description'}, 'frame': frame},
      'criteria': {'c': {'trigger': 'minecraft:inventory_changed', 'conditions': {'items': [{'items': G(i)} for i in items]}}}, 'requirements': [['c']], 'parent': G(parent)})
adv('black_pepper', 'black_pepper', 'planted_five', ['black_pepper'])
adv('guava_feast', 'guava', 'leaf_fruit', ['guava_with_pepper_salt', 'guava_tart', 'guava_salad', 'guava_glazed_chicken'], 'goal')

# ---- Ngôn ngữ ----
for lang, k in (('vi_vn', 0), ('en_us', 1)):
    p = A + f'lang/{lang}.json'; o = r(p)
    for i, t in ITEMS.items(): o['item.gardendelight.' + i] = t[k]
    for i, t in BLOCKS.items(): o['block.gardendelight.' + i] = t[k]
    for i, t in MISC.items():
        if t[k]: o[i] = t[k]
    if k and 'guava' not in o['advancements.gardendelight.all_fruits.description']:
        o['advancements.gardendelight.all_fruits.description'] = o['advancements.gardendelight.all_fruits.description'].replace(' and dragon fruit', ', dragon fruit and guava')
    w(p, o)
