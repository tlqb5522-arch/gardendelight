"""Đợt 5 gói Nether (lựu, linh chi, hoa tiêu)."""
from gdgen import *

# ---- Lựu: thân cuống kì dị, lá xanh ngọc để nổi giữa Rừng đỏ thẫm ----
STEM = {'trunk_provider': {'id': 'minecraft:warped_stem', 'properties': {'axis': 'y'}},
        'below_trunk_provider': {'type': 'minecraft:rule_based', 'rules': []}}   # giữ nguyên khuẩn dị thể dưới gốc
fruit_tree('pomegranate', wild=(4, 1, 2, 2), sapling=(4, 1, 2, 2), **STEM)
w(D + 'worldgen/placed_feature/trees_pomegranate.json', {'feature': G('pomegranate_tree'), 'placement': [
    # rừng rậm, phần lớn chỗ thử bị nấm khổng lồ chắn nên không cần thêm tỉ lệ hiếm
    {'type': 'minecraft:count_on_every_layer', 'count': 1}, {'type': 'minecraft:biome'},
    {'type': 'minecraft:block_predicate_filter', 'predicate': {'type': 'minecraft:would_survive', 'state': G('pomegranate_sapling')}}]})
crate('pomegranate_crate', 'pomegranate')

tri = lambda n: {'type': 'minecraft:trapezoid', 'max': n, 'min': -n, 'plateau': 0}
def simple(state): return {'type': 'minecraft:simple_block', 'to_place': {'type': 'minecraft:simple', 'state': state}}
AIR = {'type': 'minecraft:matching_blocks', 'blocks': 'minecraft:air'}
def where(x, y, z, *pred): return [{'type': 'minecraft:offset', 'x': x, 'y': y, 'z': z}, {'type': 'minecraft:block_predicate_filter', 'predicate': {'type': 'minecraft:all_of', 'predicates': [AIR, *pred]}}]

# ---- Linh chi: tai nấm nằm ngang, ba cỡ ----
def shelf(n, w0, thick, depth, y):
    x0, x1 = 8 - w0 / 2, 8 + w0 / 2
    def box(x0, y0, x1, y1, z1):
        side = lambda u0, u1: {'uv': [u0, 0, u1, max(1, y1 - y0)], 'texture': '#side'}
        return {'from': [x0, y0, 0], 'to': [x1, y1, z1], 'faces': {
            'up': {'uv': [x0, 0, x1, z1], 'texture': '#top'}, 'down': {'uv': [x0, 0, x1, z1], 'texture': '#bottom'},
            'south': side(x0, x1), 'east': side(0, z1), 'west': side(0, z1)}}
    els = [box(x0, y, x1, y + thick, depth - 2), box(x0 + 2, y, x1 - 2, y + thick, depth)]
    if n == 2: els.append(box(4, y + 4, 11, y + 6, 5))
    w(A + f'models/block/lingzhi_stage{n}.json', {'parent': 'minecraft:block/block', 'textures': {
        'particle': 'gardendelight:block/lingzhi_top', 'top': 'gardendelight:block/lingzhi_top', 'side': 'gardendelight:block/lingzhi_side', 'bottom': 'gardendelight:block/lingzhi_bottom'}, 'elements': els})
shelf(0, 6, 2, 4, 6); shelf(1, 10, 2, 7, 6); shelf(2, 14, 3, 10, 5)
ROT = {'north': 0, 'east': 90, 'south': 180, 'west': 270}
w(A + 'blockstates/lingzhi.json', {'variants': {f'age={i},facing={d}': {'model': f'gardendelight:block/lingzhi_stage{i}', **({'y': y} if y else {})} for i in range(3) for d, y in ROT.items()}})
def ripe_loot(n, item, age, lo, hi):
    w(D + f'loot_table/blocks/{n}.json', {'type': 'minecraft:block', 'modifier': {'type': 'minecraft:explosion_decay'}, 'pools': [
        {'entries': [{'type': 'minecraft:item', 'name': G(item)}], 'rolls': 1},
        {'condition': {'type': 'minecraft:match_block', 'blocks': G(n), 'state': {'age': str(age)}}, 'entries': [{'type': 'minecraft:item', 'name': G(item),
         'modifier': [{'type': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': lo, 'max': hi}}, {'type': 'minecraft:apply_bonus', 'enchantment': 'minecraft:fortune', 'formula': 'minecraft:uniform_bonus_count', 'parameters': {'bonusMultiplier': 1}}]}], 'rolls': 1}]})
ripe_loot('lingzhi', 'lingzhi', 2, 0, 1)
OFF = {'north': [0, 0, -1], 'south': [0, 0, 1], 'west': [-1, 0, 0], 'east': [1, 0, 0]}
w(D + 'worldgen/feature/lingzhi.json', {'type': 'farmersdelight:in_order', 'features': [
    {'feature': simple({'id': G('lingzhi'), 'properties': {'age': str(1 + k % 2), 'facing': d}}),
     'placement': where(tri(4), {'type': 'minecraft:uniform', 'min_inclusive': 0, 'max_inclusive': 6}, tri(4), {'type': 'minecraft:matching_block_tag', 'tag': 'minecraft:warped_stems', 'offset': OFF[d]})}
    for k, d in enumerate(OFF)]})
w(D + 'worldgen/placed_feature/patch_lingzhi.json', {'feature': G('lingzhi'), 'placement': [
    {'type': 'minecraft:rarity_filter', 'chance': 2}, {'type': 'minecraft:count_on_every_layer', 'count': 1}, {'type': 'minecraft:biome'}, {'type': 'minecraft:count', 'count': 64}]})
crate('lingzhi_crate', 'lingzhi')

# ---- Hoa tiêu ----
for i in range(4): w(A + f'models/block/sichuan_pepper_stage{i}.json', {'parent': 'minecraft:block/cross', 'render_type': 'minecraft:cutout', 'textures': {'cross': f'gardendelight:block/sichuan_pepper_stage{i}'}})
w(A + 'blockstates/sichuan_pepper_bush.json', {'variants': {f'age={i}': {'model': f'gardendelight:block/sichuan_pepper_stage{i}'} for i in range(4)}})
ripe_loot('sichuan_pepper_bush', 'sichuan_peppercorns', 3, 1, 2)
w(D + 'worldgen/feature/sichuan_pepper.json', {'type': 'farmersdelight:in_order', 'features': [
    {'feature': simple({'id': G('sichuan_pepper_bush'), 'properties': {'age': a}}), 'placement': where(tri(4), tri(2), tri(4), {'type': 'minecraft:would_survive', 'state': G('sichuan_pepper_bush')})} for a in ('3', '2')]})
w(D + 'worldgen/placed_feature/patch_sichuan_pepper.json', {'feature': G('sichuan_pepper'), 'placement': [
    {'type': 'minecraft:rarity_filter', 'chance': 5}, {'type': 'minecraft:count_on_every_layer', 'count': 1}, {'type': 'minecraft:biome'}, {'type': 'minecraft:count', 'count': 6}]})
for p in ('blockstates', 'models/block'): clone(A + f'{p}/tea_leaf_bag.json', A + f'{p}/sichuan_pepper_bag.json', 'tea_leaf_bag', 'sichuan_pepper_bag')
block_item('sichuan_pepper_bag'); drop_self('sichuan_pepper_bag'); pack('sichuan_pepper_bag', 'sichuan_peppercorns', 'sichuan_peppercorns_from_bag')

ITEMS = {
 'pomegranate': ('Lựu', 'Pomegranate'), 'pomegranate_seeds': ('Hạt lựu', 'Pomegranate Seeds'), 'pomegranate_juice': ('Nước ép lựu', 'Pomegranate Juice'),
 'pomegranate_jam': ('Mứt lựu', 'Pomegranate Jam'), 'pomegranate_che': ('Chè hạt lựu', 'Pomegranate Sweet Soup'), 'pomegranate_salad': ('Salad lựu', 'Pomegranate Salad'),
 'pomegranate_glazed_pork': ('Thịt heo sốt lựu', 'Pomegranate Glazed Pork'), 'lingzhi': ('Linh chi', 'Lingzhi'), 'dried_lingzhi': ('Linh chi khô', 'Dried Lingzhi'),
 'lingzhi_tea': ('Trà linh chi', 'Lingzhi Tea'), 'lingzhi_chicken_soup': ('Gà tiềm linh chi', 'Lingzhi Chicken Soup'), 'sichuan_peppercorns': ('Hoa tiêu', 'Sichuan Peppercorns'),
 'dan_dan_noodles': ('Mì Đan Đan', 'Dan Dan Noodles'), 'sichuan_chicken': ('Gà cay Tứ Xuyên', 'Sichuan Chicken'), 'sichuan_hotpot': ('Lẩu Tứ Xuyên', 'Sichuan Hotpot'),
 'raw_sichuan_skewer': ('Xiên thịt hoa tiêu sống', 'Raw Sichuan Skewer'), 'sichuan_skewer': ('Xiên thịt hoa tiêu', 'Sichuan Skewer')}
BLOCKS = {'pomegranate_leaves': ('Lá lựu', 'Pomegranate Leaves'), 'pomegranate_sapling': ('Cây lựu non', 'Pomegranate Sapling'), 'pomegranate_crate': ('Thùng lựu', 'Pomegranate Crate'),
 'lingzhi': ('Linh chi', 'Lingzhi'), 'lingzhi_crate': ('Thùng linh chi', 'Lingzhi Crate'), 'sichuan_pepper_bush': ('Bụi hoa tiêu', 'Sichuan Pepper Bush'), 'sichuan_pepper_bag': ('Bao hoa tiêu', 'Bag of Sichuan Peppercorns')}
MISC = {'tooltip.gardendelight.pomegranate_sapling': ('Trồng được cả ở Nether, trên khuẩn dị thể', 'Also grows in the Nether, on nylium'),
 'tooltip.gardendelight.lingzhi': ('Trồng vào mặt bên cuống đỏ thẫm hoặc cuống kì dị', 'Plant on the side of a crimson or warped stem'),
 'tooltip.gardendelight.sichuan_peppercorns': ('Trồng trên đá bazan, đá đen hoặc đất thường', 'Plant on basalt, blackstone or dirt'),
 'advancements.gardendelight.nether_garden.title': ('Vườn dưới địa ngục', 'Garden Down Below'),
 'advancements.gardendelight.nether_garden.description': ('Có cùng lúc lựu, linh chi và hoa tiêu', 'Hold a pomegranate, lingzhi and Sichuan peppercorns at once'),
 'advancements.gardendelight.lingzhi_tea.title': ('Trường sinh', 'Mushroom of Immortality'),
 'advancements.gardendelight.lingzhi_tea.description': ('Nấu một chai trà linh chi', 'Brew a bottle of lingzhi tea')}
for i in ITEMS: item(i)

# ---- Công thức ----
cut('pomegranate', 'pomegranate_seeds', 3)
craft('pomegranate_juice', 'pomegranate_seeds', 'pomegranate_seeds', 'pomegranate_seeds', BOTTLE)
craft('pomegranate_salad', 'pomegranate_seeds', 'pomegranate_seeds', '#c:foods/leafy_green', '#c:crops/tomato', BOWL)
craft('minecraft:red_dye', 'pomegranate', name='red_dye_from_pomegranate')
cook('pomegranate_jam', 'pomegranate_seeds', 'pomegranate_seeds', 'pomegranate_seeds', SUGAR, tab='drinks')
cook('pomegranate_che', 'pomegranate_seeds', 'pomegranate_seeds', '#c:drinks/milk', SUGAR)
cook('pomegranate_glazed_pork', '#c:foods/raw_pork', 'pomegranate_seeds', 'pomegranate_seeds', '#c:crops/onion', 'black_pepper')
heat('dried_lingzhi', 'lingzhi', 'misc')
cook('lingzhi_tea', 'dried_lingzhi', 'dried_lingzhi', tab='drinks')
cook('lingzhi_chicken_soup', '#c:foods/raw_chicken', 'dried_lingzhi', 'longan', '#gardendelight:garlic_or_onion')
cook('dan_dan_noodles', '#c:foods/pasta', '#c:foods/raw_pork', 'sichuan_peppercorns', 'sesame_seeds', 'green_onion')
cook('sichuan_chicken', '#c:foods/raw_chicken', 'sichuan_peppercorns', 'sichuan_peppercorns', '#gardendelight:garlic_or_onion', 'green_onion')
cook('sichuan_hotpot', '#c:foods/raw_beef', 'sichuan_peppercorns', 'sichuan_peppercorns', 'minecraft:brown_mushroom', '#c:foods/leafy_green', '#c:crops/onion')
craft('raw_sichuan_skewer', '#c:foods/raw_pork', 'sichuan_peppercorns', '#c:crops/onion', 'minecraft:stick', count=2)
heat('sichuan_skewer', 'raw_sichuan_skewer')

# ---- Thẻ ----
for t, i in (('pomegranate', 'pomegranate'), ('lingzhi', 'lingzhi'), ('sichuan_pepper', 'sichuan_peppercorns')): tag(C + f'crops/{t}.json', G(i))
for t in ('lingzhi', 'sichuan_pepper'): tag(C + 'crops.json', f'#c:crops/{t}')
tag(C + 'foods/fruits/pomegranate.json', G('pomegranate'), G('pomegranate_seeds')); tag(C + 'foods/fruit.json', G('pomegranate_seeds'))
tag(C + 'storage_blocks.json', *map(G, ('pomegranate_crate', 'lingzhi_crate', 'sichuan_pepper_bag')))
tag(F + 'item/drinks.json', G('pomegranate_juice'), G('lingzhi_tea')); tag(F + 'item/sweets.json', G('pomegranate_jam'), G('pomegranate_che'))
tag(F + 'item/meals.json', *map(G, ('pomegranate_salad', 'pomegranate_glazed_pork', 'lingzhi_chicken_soup', 'dan_dan_noodles', 'sichuan_chicken', 'sichuan_hotpot'))); tag(F + 'item/snacks.json', G('sichuan_skewer'))
for t in ('block/leaves', 'item/leaves', 'block/mineable/hoe'): tag(M + t + '.json', G('pomegranate_leaves'))
for t in ('block/saplings', 'item/saplings'): tag(M + t + '.json', G('pomegranate_sapling'))
tag(M + 'block/mineable/axe.json', *map(G, ('pomegranate_crate', 'lingzhi_crate', 'lingzhi'))); tag(M + 'block/sword_efficient.json', G('sichuan_pepper_bush'))
tag('data/gardendelight/tags/block/lingzhi_grows_on.json', '#minecraft:crimson_stems', '#minecraft:warped_stems', 'minecraft:mushroom_stem')
tag('data/gardendelight/tags/block/sichuan_pepper_grows_on.json', '#minecraft:nylium', *('minecraft:' + b for b in ('basalt', 'smooth_basalt', 'blackstone', 'gilded_blackstone', 'soul_soil', 'soul_sand', 'netherrack', 'gravel')))
seasons('pomegranate_leaves', 'year_round'); seasons('lingzhi', 'year_round'); seasons('sichuan_pepper_bush', 'year_round')

edit('root', lambda o: add(o['criteria']['produce']['conditions']['items'][0]['items'], *map(G, ('pomegranate', 'lingzhi', 'sichuan_peppercorns'))))
edit('plant_sapling', lambda o: add(o['criteria']['c']['conditions']['location']['blocks'], G('pomegranate_sapling')))
adv('nether_garden', 'pomegranate', 'planted_five', ['pomegranate', 'lingzhi', 'sichuan_peppercorns'], 'goal')
adv('lingzhi_tea', 'lingzhi', 'nether_garden', ['lingzhi_tea'])
lang_all(ITEMS, BLOCKS, MISC)
