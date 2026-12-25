"""Đợt 5 gói The End (khế, hoa quỳnh, nấm tuyết). Chạy SAU dot7_green.py, TRƯỚC dot8_bowl.py (dot8 thêm khế thái lát vào tô trộn)."""
from gdgen import *

# ---- Khế: thân gỗ sồi nhạt, lá tím nhạt, quả vàng treo dưới lá ----
WOOD = {'trunk_provider': {'id': 'minecraft:pale_oak_log', 'properties': {'axis': 'y'}}, 'below_trunk_provider': {'type': 'minecraft:rule_based', 'rules': []}}   # giữ nguyên Đá End dưới gốc
fruit_tree('starfruit', wild=(4, 2, 2, 2), sapling=(4, 1, 2, 2), **WOOD)
SQUARE = [{'type': 'minecraft:in_square'}, {'type': 'minecraft:heightmap', 'heightmap': 'MOTION_BLOCKING'}, {'type': 'minecraft:biome'}]
def rare(n): return {'type': 'minecraft:rarity_filter', 'chance': n}
def survives(s): return {'type': 'minecraft:would_survive', 'state': s}
w(D + 'worldgen/placed_feature/trees_starfruit.json', {'feature': G('starfruit_tree'), 'placement': [rare(8), *SQUARE, {'type': 'minecraft:block_predicate_filter', 'predicate': survives(G('starfruit_sapling'))}]})
crate('starfruit_crate', 'starfruit')

# Quả: năm múi, nhìn từ dưới lên thành hình sao
def box(size, cx, y, cz, uv):
    (sx, sy, sz), (u, v) = size, uv
    side = lambda wd: {'uv': [u, v, u + wd, v + sy], 'texture': '#fruit'}
    x0, z0 = cx - sx / 2, cz - sz / 2
    cap = lambda v0: {'uv': [7, v0, 7 + sx, v0 + sz], 'texture': '#fruit'}
    return {'from': [x0, y, z0], 'to': [x0 + sx, y + sy, z0 + sz], 'faces': {'up': cap(0), 'down': cap(6), 'north': side(sx), 'south': side(sx), 'east': side(sz), 'west': side(sz)}}
def star(ln, ht, y):
    """Năm múi khế xoè quanh trục, đáy thu nhỏ. ln = từ tâm ra mép múi. Ảnh: cột 5 là gờ sáng, cột 3 là khe tối."""
    els = []
    for k in range(5):
        for y0, y1, l in ((y + 1.5, y + ht, ln), (y, y + 1.5, ln - 1.2)):
            v0, v1 = y + ht - y1, y + ht - y0; f = lambda u0, u1: {'uv': [u0, v0, u1, v1], 'texture': '#fruit'}; cap = lambda v: {'uv': [8, v, 10, v + 3], 'texture': '#fruit'}
            e = {'from': [7.1, y0, 8], 'to': [8.9, y1 + k * .01, 8 + l], 'faces': {'up': cap(0), 'down': cap(6), 'south': f(4, 6), 'west': f(3, 6), 'east': f(6, 3)}}
            if k: e['rotation'] = {'origin': [8, 8, 8], 'axis': 'y', 'angle': 72 * k if k < 3 else 72 * k - 360}
            els.append(e)
    return els
stem = lambda y: {'from': [7.5, y, 7.5], 'to': [8.5, 16, 8.5], 'faces': {f: {'uv': [14, 0, 15, min(16, 16 - y)], 'texture': '#fruit'} for f in ('north', 'south', 'east', 'west')}}
petal = {'from': [5.5, 14, 5.5], 'to': [10.5, 15, 10.5], 'faces': {f: {'uv': [0, 10, 5, 15 if f in ('up', 'down') else 11], 'texture': '#fruit'} for f in ('up', 'down', 'north', 'south', 'east', 'west')}}
for i, els in enumerate(([petal, box((3, 3, 3), 8, 11, 8, (0, 0)), stem(15)], [*star(2.6, 4, 10), stem(14)], [*star(3.8, 7, 6), stem(13)])):
    t = f'gardendelight:block/hanging_starfruit_stage{i}'
    w(A + f'models/block/hanging_starfruit_age{i}.json', {'parent': 'minecraft:block/block', 'textures': {'particle': t, 'fruit': t}, 'elements': els})
w(A + 'blockstates/hanging_starfruit.json', {'variants': {f'age={i}': {'model': f'gardendelight:block/hanging_starfruit_age{i}'} for i in range(3)}})
w(D + 'loot_table/blocks/hanging_starfruit.json', {'type': 'minecraft:block', 'pools': [{'condition': {'type': 'minecraft:match_block', 'blocks': G('hanging_starfruit'), 'state': {'age': a}},
  'entries': [{'type': 'minecraft:item', 'name': G(n), 'modifier': [{'type': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': 1, 'max': 2}}]}], 'rolls': 1} for a, n in (('2', 'starfruit'), ('1', 'green_starfruit'))]})

tri = lambda n: {'type': 'minecraft:trapezoid', 'max': n, 'min': -n, 'plateau': 0}
def simple(state): return {'type': 'minecraft:simple_block', 'to_place': {'type': 'minecraft:simple', 'state': state}}
AIR = {'type': 'minecraft:matching_blocks', 'blocks': 'minecraft:air'}
def spot(state, off=None):
    return {'feature': simple(state), 'placement': ([{'type': 'minecraft:offset', 'x': off[0], 'y': off[1], 'z': off[2]}] if off else []) + [
        {'type': 'minecraft:block_predicate_filter', 'predicate': {'type': 'minecraft:all_of', 'predicates': [AIR, survives(state)]}}]}
def bonus(item, lo, hi): return {'type': 'minecraft:item', 'name': G(item), 'modifier': [{'type': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': lo, 'max': hi}},
    {'type': 'minecraft:apply_bonus', 'enchantment': 'minecraft:fortune', 'formula': 'minecraft:uniform_bonus_count', 'parameters': {'bonusMultiplier': 1}}]}
def loot(n, item, age, *extra):
    w(D + f'loot_table/blocks/{n}.json', {'type': 'minecraft:block', 'modifier': {'type': 'minecraft:explosion_decay'}, 'pools': [{'entries': [{'type': 'minecraft:item', 'name': G(item)}], 'rolls': 1}] + [
        {'condition': {'type': 'minecraft:match_block', 'blocks': G(n), 'state': {'age': str(age)}}, 'entries': [e], 'rolls': 1} for e in extra]})

# ---- Hoa quỳnh ----
for i in range(4): w(A + f'models/block/epiphyllum_stage{i}.json', {'parent': 'minecraft:block/cross', 'render_type': 'minecraft:cutout', 'textures': {'cross': f'gardendelight:block/epiphyllum_stage{i}'}})
w(A + 'blockstates/epiphyllum.json', {'variants': {f'age={i}': {'model': f'gardendelight:block/epiphyllum_stage{i}'} for i in range(4)}})
loot('epiphyllum', 'epiphyllum_cutting', 3, bonus('epiphyllum_flower', 1, 2), bonus('epiphyllum_cutting', 0, 1))
w(D + 'worldgen/feature/epiphyllum.json', {'type': 'farmersdelight:in_order', 'features': [spot({'id': G('epiphyllum'), 'properties': {'age': a}}, (tri(4), tri(2), tri(4))) for a in ('3', '2')]})
w(D + 'worldgen/placed_feature/patch_epiphyllum.json', {'feature': G('epiphyllum'), 'placement': [rare(6), *SQUARE, {'type': 'minecraft:count', 'count': 6}]})

# ---- Nấm tuyết: bốn cánh xoay quanh trục đâm ra khỏi thân, thêm một mặt xoè phía trước ----
def tremella(n, wd, depth):
    a, b = 8 - wd * .42, 8 + wd * .42; els = []
    for k in range(4):
        e = {'from': [a, 8, 0], 'to': [b, 8, depth], 'faces': {'up': {'uv': [0, 16, 16, 0], 'texture': '#frill'}, 'down': {'uv': [0, 0, 16, 16], 'texture': '#frill'}}}
        if k: e['rotation'] = {'origin': [8, 8, 8], 'axis': 'z', 'angle': (0, 45, -45, 90)[k]}
        els.append(e)
    for z, q, an in ((depth * .45, wd * .5, 0), (depth * .8, wd * .34, 36)):   # hai lớp hoa, lớp trước nhỏ hơn
        e = {'from': [8 - q, 8 - q, z], 'to': [8 + q, 8 + q, z], 'shade': False, 'faces': {f: {'uv': [0, 0, 16, 16], 'texture': '#front'} for f in ('north', 'south')}}
        if an: e['rotation'] = {'origin': [8, 8, 8], 'axis': 'z', 'angle': an}
        els.append(e)
    foot = {'uv': [6, 12, 10, 16], 'texture': '#frill'}   # chân nấm thò vào khối sau 4 điểm ảnh để chạm thân Chorus
    els.append({'from': [7, 7, -4], 'to': [9, 9, 1], 'faces': {f: foot for f in ('up', 'down', 'east', 'west')}})
    w(A + f'models/block/tremella_stage{n}.json', {'parent': 'minecraft:block/block', 'ambientocclusion': False, 'render_type': 'minecraft:cutout', 'textures': {
        'particle': 'gardendelight:block/tremella_front', 'frill': 'gardendelight:block/tremella_frill', 'front': 'gardendelight:block/tremella_front'}, 'elements': els})
tremella(0, 6, 4); tremella(1, 10, 6); tremella(2, 14, 8)
ROT = {'north': 0, 'east': 90, 'south': 180, 'west': 270}
w(A + 'blockstates/tremella.json', {'variants': {f'age={i},facing={d}': {'model': f'gardendelight:block/tremella_stage{i}', **({'y': y} if y else {})} for i in range(3) for d, y in ROT.items()}})
loot('tremella', 'tremella', 2, bonus('tremella', 0, 1))
w(D + 'worldgen/feature/tremella.json', {'type': 'farmersdelight:in_order', 'features': [spot({'id': G('tremella'), 'properties': {'age': str(1 + k % 2), 'facing': d}}) for k, d in enumerate(ROT)]})
w(D + 'worldgen/placed_feature/patch_tremella.json', {'feature': G('tremella'), 'placement': [{'type': 'minecraft:count', 'count': 200}, {'type': 'minecraft:in_square'},
  {'type': 'minecraft:height_range', 'height': {'type': 'minecraft:uniform', 'min_inclusive': {'absolute': 55}, 'max_inclusive': {'absolute': 130}}}, {'type': 'minecraft:biome'}]})
crate('tremella_crate', 'tremella')

ITEMS = {
 'starfruit': ('Khế', 'Starfruit'), 'green_starfruit': ('Khế xanh', 'Green Starfruit'), 'starfruit_slices': ('Khế thái lát', 'Starfruit Slices'), 'starfruit_juice': ('Nước ép khế', 'Starfruit Juice'),
 'starfruit_jam': ('Mứt khế', 'Starfruit Jam'), 'starfruit_fish_soup': ('Canh cá nấu khế', 'Starfruit Fish Soup'), 'starfruit_beef': ('Thịt bò xào khế', 'Stir-fried Beef with Starfruit'),
 'epiphyllum_cutting': ('Nhánh quỳnh', 'Epiphyllum Cutting'), 'epiphyllum_flower': ('Hoa quỳnh', 'Epiphyllum Flower'), 'epiphyllum_tea': ('Trà hoa quỳnh', 'Epiphyllum Tea'),
 'epiphyllum_soup': ('Canh hoa quỳnh thịt băm', 'Epiphyllum and Pork Soup'), 'epiphyllum_eggs': ('Hoa quỳnh xào trứng', 'Stir-fried Epiphyllum with Eggs'),
 'tremella': ('Nấm tuyết', 'Snow Fungus'), 'dried_tremella': ('Nấm tuyết khô', 'Dried Snow Fungus'), 'tremella_che': ('Chè nấm tuyết hạt sen', 'Snow Fungus and Lotus Seed Sweet Soup'),
 'tremella_chicken_soup': ('Súp gà nấm tuyết', 'Snow Fungus Chicken Soup'), 'tremella_salad': ('Gỏi nấm tuyết', 'Snow Fungus Salad'), 'starlight_che': ('Chè sao đêm', 'Starlight Sweet Soup')}
BLOCKS = {'starfruit_leaves': ('Lá khế', 'Starfruit Leaves'), 'starfruit_sapling': ('Cây khế non', 'Starfruit Sapling'), 'starfruit_crate': ('Thùng khế', 'Starfruit Crate'), 'hanging_starfruit': ('Quả khế', 'Starfruit'),
 'epiphyllum': ('Cây hoa quỳnh', 'Epiphyllum'), 'tremella': ('Nấm tuyết', 'Snow Fungus'), 'tremella_crate': ('Thùng nấm tuyết', 'Snow Fungus Crate')}
MISC = {'tooltip.gardendelight.starfruit_sapling': ('Trồng được cả ở The End, trên Đá End', 'Also grows in the End, on end stone'),
 'tooltip.gardendelight.epiphyllum_cutting': ('Trồng trên Đá End, cát hoặc đất; hoa chỉ nở khi trời tối', 'Plant on end stone, sand or dirt; blooms only in the dark of night'),
 'tooltip.gardendelight.tremella': ('Trồng vào mặt bên cây Chorus hoặc khối purpur', 'Plant on the side of a chorus plant or purpur block'),
 'advancements.gardendelight.end_garden.title': ('Vườn nơi tận cùng', 'Garden at the End'),
 'advancements.gardendelight.end_garden.description': ('Có cùng lúc khế, hoa quỳnh và nấm tuyết', 'Hold a starfruit, an epiphyllum flower and snow fungus at once'),
 'advancements.gardendelight.starfruit.title': ('Ăn khế trả vàng', 'Paid Back in Gold'),
 'advancements.gardendelight.starfruit.description': ('Hái một quả khế chín', 'Pick a ripe starfruit'),
 'advancements.gardendelight.starlight_che.title': ('Bát chè đựng cả trời sao', 'A Bowl Full of Stars'),
 'advancements.gardendelight.starlight_che.description': ('Nấu chè từ khế, hoa quỳnh và nấm tuyết', 'Cook a sweet soup of starfruit, epiphyllum and snow fungus')}
for i in ITEMS: item(i)

# ---- Công thức ----
cut('starfruit', 'starfruit_slices', 3)
S = 'starfruit_slices'
craft('starfruit_juice', S, S, S, SUGAR, BOTTLE)
craft('tremella_salad', 'tremella', S, '#c:foods/cooked_chicken', 'vietnamese_coriander', BOWL)
craft('minecraft:white_dye', 'epiphyllum_flower', name='white_dye_from_epiphyllum_flower')
cook('starfruit_jam', S, S, S, SUGAR, tab='drinks')
cook('starfruit_fish_soup', '#c:foods/raw_fish', S, S, '#c:crops/tomato', 'culantro')
cook('starfruit_beef', '#c:foods/raw_beef', S, S, '#gardendelight:garlic_or_onion')
heat('dried_tremella', 'tremella', 'misc')
cook('epiphyllum_tea', 'epiphyllum_flower', 'epiphyllum_flower', tab='drinks')
cook('epiphyllum_soup', 'epiphyllum_flower', 'epiphyllum_flower', '#c:foods/raw_pork', 'green_onion')
cook('epiphyllum_eggs', 'epiphyllum_flower', '#minecraft:eggs', '#minecraft:eggs', 'green_onion')
cook('tremella_che', 'dried_tremella', 'lotus_seeds', 'lotus_seeds', SUGAR)
cook('tremella_chicken_soup', 'dried_tremella', 'dried_tremella', '#c:foods/raw_chicken', '#c:crops/carrot', 'green_onion')
cook('starlight_che', S, S, 'epiphyllum_flower', 'dried_tremella', SUGAR)
for n in ('epiphyllum_tea', 'starfruit_jam'):   # chai lấy theo đồ đựng của vật phẩm, giống trà linh chi và mứt lựu
    assert set(r(D + f'recipe/cooking/{n}.json')) == set(r(D + 'recipe/cooking/lingzhi_tea.json'))

# ---- Thẻ ----
for t, i in (('starfruit', 'starfruit'), ('epiphyllum', 'epiphyllum_flower'), ('tremella', 'tremella')): tag(C + f'crops/{t}.json', G(i))
for t in ('epiphyllum', 'tremella', 'pomegranate', 'starfruit'): tag(C + 'crops.json', f'#c:crops/{t}')
tag(C + 'foods/fruits/starfruit.json', G('starfruit'), G('starfruit_slices')); tag(C + 'foods/fruit.json', *map(G, ('starfruit', 'starfruit_slices', 'green_starfruit')))
tag(D + 'tags/item/green_fruits.json', G('green_starfruit'))
tag(C + 'storage_blocks.json', G('starfruit_crate'), G('tremella_crate'))
tag(F + 'item/drinks.json', G('starfruit_juice'), G('epiphyllum_tea')); tag(F + 'item/sweets.json', *map(G, ('starfruit_jam', 'tremella_che', 'starlight_che')))
tag(F + 'item/meals.json', *map(G, ('starfruit_fish_soup', 'starfruit_beef', 'epiphyllum_soup', 'epiphyllum_eggs', 'tremella_chicken_soup', 'tremella_salad')))
for t in ('block/leaves', 'item/leaves', 'block/mineable/hoe'): tag(M + t + '.json', G('starfruit_leaves'))
for t in ('block/saplings', 'item/saplings'): tag(M + t + '.json', G('starfruit_sapling'))
tag(M + 'block/mineable/axe.json', *map(G, ('starfruit_crate', 'tremella_crate', 'tremella'))); tag(M + 'block/sword_efficient.json', G('epiphyllum'))
B = D + 'tags/block/'
tag(B + 'pomegranate_grows_on.json', '#minecraft:nylium', 'minecraft:soul_soil')
tag(B + 'starfruit_grows_on.json', 'minecraft:end_stone')
tag(B + 'epiphyllum_grows_on.json', 'minecraft:end_stone', '#minecraft:sand')
tag(B + 'tremella_grows_on.json', *('minecraft:' + b for b in ('chorus_plant', 'purpur_block', 'purpur_pillar')))
seasons('starfruit_leaves', 'year_round'); seasons('hanging_starfruit', 'year_round'); seasons('epiphyllum', 'year_round'); seasons('tremella', 'year_round')

edit('root', lambda o: add(o['criteria']['produce']['conditions']['items'][0]['items'], *map(G, ('starfruit', 'epiphyllum_flower', 'tremella'))))
edit('plant_sapling', lambda o: add(o['criteria']['c']['conditions']['location']['blocks'], G('starfruit_sapling')))
adv('end_garden', 'tremella', 'nether_garden', ['starfruit', 'epiphyllum_flower', 'tremella'], 'goal')
adv('starfruit', 'starfruit', 'leaf_fruit', ['starfruit'])
adv('starlight_che', 'starlight_che', 'end_garden', ['starlight_che'], 'goal')
lang_all(ITEMS, BLOCKS, MISC)
