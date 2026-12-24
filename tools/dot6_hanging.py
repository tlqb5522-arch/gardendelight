"""Đợt 6: cây ăn quả ra hoa ở mặt dưới lá rồi treo quả như chồi cây đước. Chạy SAU dot5_*.py."""
from gdgen import *

# (thân thấp nhất, cộng thêm, bán kính tán, số tầng tán): tầng lá thấp nhất cách gốc ít nhất 2 khối để quả có chỗ treo
SHAPE = {'longan': ((4, 2, 2, 2), (4, 1, 2, 2)), 'tangerine': ((4, 0, 2, 2), (4, 0, 2, 2)), 'pomelo': ((5, 1, 2, 3), (5, 1, 2, 3)),
         'guava': ((4, 2, 2, 2), (4, 1, 2, 2)), 'pomegranate': ((4, 1, 2, 2), (4, 1, 2, 2))}
COUNT = {'longan': (2, 3), 'tangerine': (1, 2), 'pomelo': (1, 1), 'guava': (1, 2), 'pomegranate': (1, 2)}   # khớp GDBlocks.hanging
SEASON = {'longan': ['summer'], 'tangerine': ['autumn', 'winter'], 'pomelo': ['autumn', 'winter'], 'guava': ['summer', 'autumn'], 'pomegranate': ['year_round']}
NAMES = {'longan': ('Chùm nhãn', 'Longan Bunch'), 'tangerine': ('Quả quýt', 'Tangerine'), 'guava': ('Quả ổi', 'Guava'), 'pomegranate': ('Quả lựu', 'Pomegranate')}

# ---- Mô hình quả: danh sách (rộng, cao, x giữa, đáy y, z giữa, vùng) ----
def box(w0, h0, cx, y, cz, part):
    x0, z0 = cx - w0 / 2, cz - w0 / 2
    if part == 'stem': u = {'side': [14, 0, 14 + w0, h0], 'up': [14, 0, 14 + w0, w0], 'down': [14, 0, 14 + w0, w0]}
    elif part == 'crown': u = {'side': [8, 12, 8 + w0, 12 + h0], 'up': [8, 12, 8 + w0, 12 + 1], 'down': [8, 12, 8 + w0, 12 + 1]}
    elif part == 'petal': u = {'side': [0, 10, w0, 10 + h0], 'up': [0, 10, w0, 10 + w0], 'down': [0, 10, w0, 10 + w0]}
    else: u = {'side': [0, 0, w0, h0], 'up': [7, 0, 7 + w0, w0], 'down': [7, 6, 7 + w0, 6 + w0]}
    return {'from': [x0, y, z0], 'to': [x0 + w0, y + h0, z0 + w0], 'faces': {f: {'uv': u.get(f, u['side']), 'texture': '#fruit'} for f in ('up', 'down', 'north', 'south', 'east', 'west')}}
stem = lambda y, cx=8, cz=8: box(1, 16 - y, cx, y, cz, 'stem')
bud = [box(5, 1, 8, 14, 8, 'petal'), box(3, 3, 8, 11, 8, 'body'), stem(15)]
FRUIT = {
 'longan': [bud,
   [box(2, 2, x, y, z, 'body') for x, y, z in ((6, 12, 7), (9, 11, 7), (8, 9, 9), (10, 13, 10))] + [stem(11)],
   [box(3, 3, x, y, z, 'body') for x, y, z in ((5.5, 11, 6.5), (9.5, 10, 5.5), (10.5, 11, 9.5), (6.5, 9, 9.5), (8.5, 6, 7.5))] + [stem(8)]],
 'tangerine': [bud, [box(4, 4, 8, 10, 8, 'body'), stem(14)], [box(6, 5, 8, 9, 8, 'body'), stem(14)]],
 'guava': [bud, [box(4, 5, 8, 9, 8, 'body'), stem(14)], [box(6, 5, 8, 7, 8, 'body'), box(4, 2, 8, 12, 8, 'body'), stem(14)]],
 'pomegranate': [bud, [box(4, 4, 8, 10, 8, 'body'), box(2, 1, 8, 9, 8, 'crown'), stem(14)], [box(6, 6, 8, 7, 8, 'body'), box(4, 2, 8, 5, 8, 'crown'), stem(13)]]}
for n, ages in FRUIT.items():
    for i, els in enumerate(ages):
        t = f'gardendelight:block/hanging_{n}_stage{i}'
        w(A + f'models/block/hanging_{n}_age{i}.json', {'parent': 'minecraft:block/block', 'textures': {'particle': t, 'fruit': t}, 'elements': els})
    w(A + f'blockstates/hanging_{n}.json', {'variants': {f'age={i}': {'model': f'gardendelight:block/hanging_{n}_age{i}'} for i in range(3)}})
    lo, hi = COUNT[n]
    w(D + f'loot_table/blocks/hanging_{n}.json', {'type': 'minecraft:block', 'pools': [{'condition': {'type': 'minecraft:match_block', 'blocks': G('hanging_' + n), 'state': {'age': '2'}},
      'entries': [{'type': 'minecraft:item', 'name': G(n), 'modifier': [{'type': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': lo, 'max': hi}}]}], 'rolls': 1}]})

for n, (wild, sap) in SHAPE.items():
    # Lá: hoa chỉ ở mặt quay xuống đất; age 2, 3 chỉ còn ở thế giới cũ
    leaf, flower = (f'gardendelight:block/{n}_leaves_stage{i}' for i in (0, 1))
    for i in (1, 2, 3):
        w(A + f'models/block/{n}_leaves_age{i}.json', {'parent': 'minecraft:block/cube', 'render_type': 'minecraft:cutout', 'textures': {'particle': leaf, 'down': flower, **{f: leaf for f in ('up', 'north', 'south', 'east', 'west')}}})
    # Hái quả ở khối quả treo, lá không rơi quả nữa
    p = D + f'loot_table/blocks/{n}_leaves.json'; o = r(p); o['pools'] = [x for x in o['pools'] if 'match_block' not in json.dumps(x)]; w(p, o)
    for f, (base, rand, radius, height), age in ((f'{n}_tree', wild, '2'), (f'sapling/{n}_tree', sap, '0')):
        p = D + f'worldgen/feature/{f}.json'; o = r(p)
        o['trunk_placer'].update(base_height=base, height_rand_a=rand); o['foliage_placer'].update(radius=radius, height=height)
        o['decorators'] = [{'type': 'minecraft:attached_to_leaves', 'block_provider': {'id': G('hanging_' + n), 'properties': {'age': age}}, 'directions': ['down'],
                            'exclusion_radius_xz': 1, 'exclusion_radius_y': 0, 'probability': 0.14, 'required_empty_blocks': 1}]
        w(p, o)
    seasons('hanging_' + n, *SEASON[n]); seasons(n + '_leaves', *SEASON[n])

# ---- Quả hỏng ----
item('rotten_fruit')
w(D + 'recipe/organic_compost_from_rotten_fruit.json', {'type': 'minecraft:crafting_shapeless', 'category': 'building', 'group': 'fd_organic_compost',
  'ingredients': ['minecraft:dirt', *[FD('straw')] * 2, *['minecraft:bone_meal'] * 2, *[G('rotten_fruit')] * 4], 'result': {'id': FD('organic_compost')}})
lang_all({'rotten_fruit': ('Quả hỏng', 'Rotten Fruit')}, {'hanging_' + n: t for n, t in NAMES.items()},
  {'advancements.gardendelight.leaf_fruit.description': ('Hái quả chín treo dưới tán lá', 'Pick a ripe fruit hanging under the leaves')})
