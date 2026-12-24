"""Hàm dùng chung để sinh dữ liệu Garden Delight. Chạy lại được nhiều lần: file riêng thì ghi đè, thẻ dùng chung thì chỉ thêm mục còn thiếu."""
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

def fruit_tree(n, wild, sapling, chance=8, **extra):
    """Cây ăn quả hái trên lá. wild / sapling = (thân thấp nhất, cộng thêm ngẫu nhiên, bán kính tán, số tầng tán)."""
    for f in ['blockstates/longan_leaves', 'blockstates/longan_sapling', 'items/longan_leaves', 'items/longan_sapling', 'models/block/longan_sapling', 'models/item/longan_sapling'] + [f'models/block/longan_leaves_age{i}' for i in range(4)]:
        clone(A + f + '.json', A + f.replace('longan', n) + '.json', 'longan', n)
    for f in ['loot_table/blocks/longan_leaves', 'loot_table/blocks/longan_sapling', 'worldgen/placed_feature/trees_longan']:
        clone(D + f + '.json', D + f.replace('longan', n) + '.json', 'longan', n)
    for f, (base, rand, radius, height) in (('longan_tree', wild), ('sapling/longan_tree', sapling)):
        p = D + f'worldgen/feature/{f.replace("longan", n)}.json'; clone(D + f'worldgen/feature/{f}.json', p, 'longan', n)
        o = r(p); o['trunk_placer'].update(base_height=base, height_rand_a=rand); o['foliage_placer'].update(radius=radius, height=height); o.update(extra); w(p, o)
    p = D + f'worldgen/placed_feature/trees_{n}.json'; o = r(p); o['placement'][0]['chance'] = chance; w(p, o)
def seasons(block, *names):
    """Lịch mùa của Soulfellow Extras (không cài Soulfellow thì thẻ này vô hại)."""
    for s in names: tag(f'data/soulfellow/tags/block/crops/{s}.json', G(block))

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

C, F, M = 'data/c/tags/item/', 'data/farmersdelight/tags/', 'data/minecraft/tags/'

# ---- Thành tựu ----
def edit(p, f):
    o = r(D + f'advancement/{p}.json'); f(o); w(D + f'advancement/{p}.json', o)
def add(l, *v):
    for x in v:
        if x not in l: l.append(x)
def adv(n, icon, parent, items, frame='task'):
    w(D + f'advancement/{n}.json', {'display': {'icon': {'id': G(icon)}, 'title': {'translate': f'advancements.gardendelight.{n}.title'}, 'description': {'translate': f'advancements.gardendelight.{n}.description'}, 'frame': frame},
      'criteria': {'c': {'trigger': 'minecraft:inventory_changed', 'conditions': {'items': [{'items': G(i)} for i in items]}}}, 'requirements': [['c']], 'parent': G(parent)})

def lang_all(items, blocks, misc):
    for lang, k in (('vi_vn', 0), ('en_us', 1)):
        p = A + f'lang/{lang}.json'; o = r(p)
        for i, t in items.items(): o['item.gardendelight.' + i] = t[k]
        for i, t in blocks.items(): o['block.gardendelight.' + i] = t[k]
        for i, t in misc.items():
            if t[k]: o[i] = t[k]
        w(p, o)
