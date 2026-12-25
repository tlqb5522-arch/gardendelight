"""Đợt 8: muối tiêu / muối ớt, tô trộn hoa quả lắc, trạm Diegesis, chanh vàng và bơ của Cultural Delights. Chạy SAU dot7_green.py."""
from gdgen import *
import math
from dot6_hanging import box, stem, bud

# ---- Muối ----
opt = lambda i: {'id': i, 'required': False}
w(D + 'tags/item/salt.json', {'values': [opt('#c:dusts/salt'), opt('#c:salts'), opt('#c:foods/salt')]})
SALT, CHILI, GREEN = '#gardendelight:salt', '#gardendelight:chili', '#gardendelight:green_fruits'
craft('pepper_salt', 'black_pepper', SALT, count=2); craft('chili_salt', CHILI, SALT, count=2)
for n, hot in (('pepper_salt', 'black_pepper'), ('chili_salt', CHILI)):   # không có Expanded hay Cultural Delights thì lấy muối từ tảo bẹ khô
    craft(n, hot, 'minecraft:dried_kelp', count=2, name=n + '_from_kelp')
    p = D + f'recipe/{n}_from_kelp.json'; o = r(p)
    w(p, {'fabric:load_conditions': [{'condition': 'fabric:not', 'value': {'condition': 'fabric:any_mods_loaded', 'values': ['expandeddelight', 'culturaldelights']}}], **o})
craft('green_fruit_with_pepper_salt', GREEN, GREEN, 'pepper_salt'); craft('green_fruit_with_chili_salt', GREEN, GREEN, 'chili_salt')
craft('guava_with_pepper_salt', 'guava_slices', 'guava_slices', 'pepper_salt')

# ---- Tô trộn ----
w(D + 'tags/item/shaken_fruits.json', {'values': [GREEN, G('guava'), G('guava_slices'), G('strawberry'), G('pomelo_segment'), opt('#c:foods/fruits/mango'), opt('#c:foods/fruits/pineapple'), opt('#gardendelight:pineapple_slices')]})
w(D + 'recipe/mixing_bowl.json', {'type': 'minecraft:crafting_shaped', 'category': 'misc', 'key': {'S': 'minecraft:wooden_shovel', '#': '#minecraft:wooden_slabs', 'B': 'minecraft:bowl'}, 'pattern': [' S ', '#B#', ' # '], 'result': {'id': G('mixing_bowl'), 'count': 1}})
drop_self('mixing_bowl'); w(A + 'items/mixing_bowl.json', {'model': {'type': 'minecraft:model', 'model': G('item/mixing_bowl')}})
def cube(x0, y0, z0, x1, y1, z1, tex, faces='up down north south east west'):
    uv = {'up': [x0, z0, x1, z1], 'down': [x0, z0, x1, z1], 'north': [x0, 16 - y1, x1, 16 - y0], 'south': [x0, 16 - y1, x1, 16 - y0], 'east': [z0, 16 - y1, z1, 16 - y0], 'west': [z0, 16 - y1, z1, 16 - y0]}
    return {'from': [x0, y0, z0], 'to': [x1, y1, z1], 'faces': {f: {'uv': uv[f], 'texture': tex} for f in faces.split()}}
W = '#wood'
TEX = {'particle': G('block/mixing_bowl'), 'wood': G('block/mixing_bowl')}
BOWL = [
    cube(5, 0, 5, 11, 1, 11, W), cube(3, 1, 3, 13, 2, 13, W), cube(2, 2, 2, 14, 7, 3, W), cube(2, 2, 13, 14, 7, 14, W), cube(2, 2, 3, 3, 7, 13, W), cube(13, 2, 3, 14, 7, 13, W)]
DISPLAY = {'gui': {'rotation': [30, 225, 0], 'translation': [0, 2, 0], 'scale': [0.8, 0.8, 0.8]}, 'ground': {'translation': [0, 3, 0], 'scale': [0.35, 0.35, 0.35]},
                'fixed': {'scale': [0.6, 0.6, 0.6]}, 'thirdperson_righthand': {'rotation': [75, 45, 0], 'translation': [0, 2.5, 0], 'scale': [0.45, 0.45, 0.45]},
                'firstperson_righthand': {'rotation': [0, 45, 0], 'scale': [0.45, 0.45, 0.45]}}
# Thìa gỗ nghiêng 22,5 độ, đầu thìa cách tâm tô 3 pixel. Góc quay quanh tô: 0 hoặc 45 độ, phần còn lại blockstate xoay tiếp 90 độ một.
def spoon(yaw):
    a = math.radians(yaw); px, py, pz = 8 + 3 * math.sin(a), 2.4, 8 + 3 * math.cos(a)
    rot = {'origin': [round(px, 4), py, round(pz, 4)], 'x': 22.5, 'y': yaw, 'z': 0}
    def part(x0, y0, z0, x1, y1, z1, u, v):
        e = {'from': [round(px + x0, 4), py + y0, round(pz + z0, 4)], 'to': [round(px + x1, 4), py + y1, round(pz + z1, 4)], 'rotation': rot, 'faces': {}}
        for f, (p, q) in {'up': (x1 - x0, z1 - z0), 'down': (x1 - x0, z1 - z0), 'north': (x1 - x0, y1 - y0), 'south': (x1 - x0, y1 - y0), 'east': (z1 - z0, y1 - y0), 'west': (z1 - z0, y1 - y0)}.items():
            e['faces'][f] = {'uv': [u, v, u + p, v + q], 'texture': '#spoon'}
        return e
    return [part(-1.5, 0, -0.5, 1.5, 3, 0.5, 0, 0), part(-0.5, 3, -0.5, 0.5, 12, 0.5, 6, 0)]
STEX = {'spoon': G('block/mixing_bowl_spoon')}
w(A + 'models/block/mixing_bowl.json', {'parent': 'minecraft:block/block', 'textures': TEX, 'elements': BOWL})
w(A + 'models/item/mixing_bowl.json', {'parent': 'minecraft:block/block', 'textures': {**TEX, **STEX}, 'elements': BOWL + spoon(0), 'display': DISPLAY})
for k in (0, 1): w(A + f'models/block/mixing_bowl_spoon{k}.json', {'parent': 'minecraft:block/block', 'textures': {'particle': STEX['spoon'], **STEX}, 'elements': spoon(45 * k)})
PILES = [[(4, 2, 4, 3), (7, 2, 5, 3), (5, 4, 6, 2)], [(9, 2, 8, 3), (6, 2, 9, 3), (8, 4, 9, 2)], [(9, 2, 4, 3), (10, 4, 6, 2)], [(4, 2, 8, 3), (4, 4, 9, 2), (7, 5, 7, 2)]]   # mỗi quả thêm một nhóm miếng
parts = [{'apply': {'model': G('block/mixing_bowl')}}]
for s in ('none', 'pepper', 'chili'):
    for k in range(4):
        m = f'mixing_bowl_fruit{k + 1}_{s}'; t = G(f'block/mixing_bowl_fruit_{s}')
        w(A + f'models/block/{m}.json', {'textures': {'particle': t, 'fruit': t}, 'elements': [cube(x, y, z, x + a, y + a, z + a, '#fruit') for x, y, z, a in PILES[k]]})
        parts.append({'when': {'fruits': '|'.join(str(i) for i in range(k + 1, 5)), 'seasoning': s}, 'apply': {'model': G('block/' + m)}})
# Thìa quay ngược chiều y của blockstate: nấc tăng thì góc quay quanh trục đứng tăng (như rotateTo của Diegesis)
for k in range(8):
    y = (360 - 90 * (k // 2)) % 360
    parts.append({'when': {'spoon': str(k)}, 'apply': {'model': G(f'block/mixing_bowl_spoon{k % 2}'), **({'y': y} if y else {})}})
w(A + 'blockstates/mixing_bowl.json', {'multipart': parts})

# Cảnh trạm (Diegesis): bốn ô quả và ô muối nằm trong lòng tô, đi theo tô khi cầm lắc
slot = lambda i, name, x, z, ghost: {'id': i, 'pos': [x, 7.2, z], 'slot': {'slot': name, 'size': 4, 'counts': 'never', 'idle_highlight': 0.25, 'ghost': ghost, 'ghost_alpha': 0.3}}
w(A + 'diegesis/scenes/mixing_bowl.json', {'$schema': 'https://raw.githubusercontent.com/Pocky-l/diegesis/main/docs/schema/scene.schema.json',
  '$comment': 'Tô trộn: thả quả và muối vào lòng tô, kéo thành tô qua lại để lắc (6 lần đổi chiều) hoặc nhấn vào thìa để đảo, mỗi lần thìa quay một vòng; rồi nhấn món đang nổi để múc bằng bát.',
  'work_plane': 1, 'idle_visible': False,
  'camera': {'position': [8, 31, -13], 'target': [8, 5, 8], 'fov': 45},
  'nodes': [
    {'id': 'bowl', 'pos': [8, 0, 8], 'visual': {'block': 'gardendelight:mixing_bowl[spoon=8]', 'anchor': [8, 0, 8]}, 'collider': {'from': [-6, 0, -6], 'to': [6, 7, 6]},
     'tooltip': 'tooltip.gardendelight.mixing_bowl.shake', 'grabbable': {'lift': 4, 'sway': 1.5, 'hold': 'drag'},
     'children': [slot(f'fruit_{i}', f'fruits[{i}]', x, z, ['#gardendelight:green_fruits']) for i, (x, z) in enumerate(((3, -3), (-3, -3), (3, 3), (-3, 3)))]
       + [slot('salt', 'seasoning', 0, 0, ['gardendelight:pepper_salt', 'gardendelight:chili_salt']),
          {'id': 'spoon', 'pos': [0, 0, 0], 'visual': {'model': 'gardendelight:block/mixing_bowl_spoon0', 'anchor': [8, 0, 8]}, 'collider': {'from': [-1.3, 8, 4.6], 'to': [1.3, 14.5, 8.6]}, 'tooltip': 'tooltip.gardendelight.mixing_bowl.stir'}]},
    {'id': 'mouth', 'drop_zone': 'fruits', 'collider': {'from': [2.5, 6.6, 2.5], 'to': [13.5, 7, 13.5]}},
    {'id': 'dish', 'pos': [8, 12, 8], 'output': {'output': 'dish', 'display': 'floating', 'size': 8, 'count_facing': 'camera'}}]})

# ---- Cultural Delights: chanh vàng, bơ treo dưới lá ----
P = 'resourcepacks/cultural_fruit/'
w(P + 'pack.mcmeta', {'pack': {'description': 'Chanh vàng và bơ của Cultural Delights treo dưới lá', 'min_format': 90, 'max_format': 9999}})
FR = {'lemon': ([bud, [box(4, 4, 8, 10, 8, 'body'), stem(14)], [box(5, 6, 8, 8, 8, 'body'), box(2, 1, 8, 7, 8, 'body'), stem(14)]], ['autumn', 'winter'], ('Quả chanh vàng', 'Lemon')),
      'avocado': ([bud, [box(4, 4, 8, 8, 8, 'body'), box(2, 2, 8, 12, 8, 'body'), stem(14)], [box(6, 5, 8, 6, 8, 'body'), box(4, 3, 8, 11, 8, 'body'), stem(14)]], ['summer', 'autumn'], ('Quả bơ', 'Avocado'))}
for n, (ages, ss, name) in FR.items():
    for i, els in enumerate(ages):
        t = G(f'block/hanging_{n}_stage{i}'); w(A + f'models/block/hanging_{n}_age{i}.json', {'parent': 'minecraft:block/block', 'textures': {'particle': t, 'fruit': t}, 'elements': els})
    w(A + f'blockstates/hanging_{n}.json', {'variants': {f'age={i}': {'model': G(f'block/hanging_{n}_age{i}')} for i in range(3)}})
    w(D + f'loot_table/blocks/hanging_{n}.json', {'fabric:load_conditions': [{'condition': 'fabric:all_mods_loaded', 'values': ['culturaldelights']}], 'type': 'minecraft:block', 'pools': [{'condition': {'type': 'minecraft:match_block', 'blocks': G('hanging_' + n), 'state': {'age': '2'}},
      'entries': [{'type': 'minecraft:item', 'name': 'culturaldelights:' + n, 'modifier': [{'type': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': 2, 'max': 3}}]}], 'rolls': 1}]})
    seasons('hanging_' + n, *ss)
    leaf = f'culturaldelights:block/{n}_leaves'
    w(P + f'assets/culturaldelights/models/block/fruiting_{n}_leaves_0.json', {'parent': 'minecraft:block/leaves', 'textures': {'all': leaf}})
    for i in range(1, 5):
        w(P + f'assets/culturaldelights/models/block/fruiting_{n}_leaves_{i}.json', {'parent': 'minecraft:block/cube', 'render_type': 'minecraft:cutout', 'textures': {'particle': leaf, 'down': f'culturaldelights:block/fruiting_{n}_leaves_0', **{f: leaf for f in ('up', 'north', 'south', 'east', 'west')}}})
    lemon = n == 'lemon'
    w(P + f'data/culturaldelights/worldgen/feature/{n}.json', {'type': 'minecraft:tree', 'below_trunk_provider': 'minecraft:soil_beneath_tree',
      'decorators': [{'type': 'minecraft:attached_to_leaves', 'block_provider': {'id': G('hanging_' + n), 'properties': {'age': '1'}}, 'directions': ['down'], 'exclusion_radius_xz': 1, 'exclusion_radius_y': 0, 'probability': 0.14, 'required_empty_blocks': 1}],
      'foliage_placer': {'type': 'minecraft:blob_foliage_placer', 'height': 3, 'offset': 0, 'radius': 2} if lemon else {'type': 'minecraft:acacia_foliage_placer', 'offset': 0, 'radius': 3},
      'foliage_provider': {'id': f'culturaldelights:fruiting_{n}_leaves', 'properties': {'age': '0', 'distance': '7', 'persistent': 'false', 'waterlogged': 'false'}},
      'ignore_vines': True, 'minimum_size': {'type': 'minecraft:two_layers_feature_size', 'limit': 1, 'lower_size': 0, 'upper_size': 1},
      'trunk_placer': {'type': 'minecraft:straight_trunk_placer', 'base_height': 5 if lemon else 3, 'height_rand_a': 2, 'height_rand_b': 0},
      'trunk_provider': {'id': f'culturaldelights:{n}_log', 'properties': {'axis': 'y'}}})

ITEMS = {'pepper_salt': ('Muối tiêu', 'Pepper Salt'), 'chili_salt': ('Muối ớt', 'Chili Salt'), 'pepper_shaken_fruit': ('Hoa quả lắc muối tiêu', 'Pepper Salt Shaken Fruit'), 'chili_shaken_fruit': ('Hoa quả lắc muối ớt', 'Chili Salt Shaken Fruit')}
for i in ITEMS: item(i)
tag(F + 'item/meals.json', G('pepper_shaken_fruit'), G('chili_shaken_fruit')); tag(M + 'block/mineable/axe.json', G('mixing_bowl'))
adv('shaken_fruit', 'chili_shaken_fruit', 'leaf_fruit', ['pepper_shaken_fruit', 'chili_shaken_fruit'])
p = D + 'advancement/shaken_fruit.json'; o = r(p); o['criteria'] = {k: {'trigger': 'minecraft:inventory_changed', 'conditions': {'items': [{'items': G(k)}]}} for k in ('pepper_shaken_fruit', 'chili_shaken_fruit')}; o['requirements'] = [['pepper_shaken_fruit', 'chili_shaken_fruit']]; w(p, o)
lang_all(ITEMS, {'mixing_bowl': ('Tô trộn', 'Mixing Bowl'), **{'hanging_' + n: v[2] for n, v in FR.items()}}, {
  'tooltip.gardendelight.mixing_bowl': ('Cho 2–4 quả và muối tiêu hoặc muối ớt, tay không nhấn để lắc, múc bằng bát', 'Add 2–4 fruits and pepper or chili salt, shake with an empty hand, serve with a bowl'),
  'tooltip.gardendelight.mixing_bowl.shake': ('Giữ chuột kéo qua kéo lại để lắc', 'Hold and drag back and forth to shake'),
  'tooltip.gardendelight.mixing_bowl.stir': ('Nhấn để đảo', 'Click to stir'),
  'message.gardendelight.mixing_bowl.need': ('Cần ít nhất 2 quả và một phần muối tiêu hoặc muối ớt', 'Needs at least 2 fruits and pepper or chili salt'),
  'message.gardendelight.mixing_bowl.serve': ('Cần Bát để múc món trong tô', 'You need a bowl to serve this'),
  'advancements.gardendelight.shaken_fruit.title': ('Lắc lắc lắc', 'Shake It'), 'advancements.gardendelight.shaken_fruit.description': ('Làm một phần hoa quả lắc bằng tô trộn', 'Make shaken fruit in the mixing bowl')})
