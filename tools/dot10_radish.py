"""Củ cải trắng: cây, cây dại, thùng, thái lát, hai món. Chạy SAU dot9_end.py."""
from gdgen import *

N, SRC = 'white_radish', 'mustard_greens'   # cùng kiểu với cải xanh: gieo hạt, chín thì được củ và hạt
def swap(src, dst):
    """Chép file của cải xanh: hạt cải -> hạt củ cải, cải xanh -> củ cải trắng."""
    s = json.dumps(r(src)).replace('mustard_seeds', N + '_seeds').replace(SRC, N); w(dst, json.loads(s))
for f in [f'blockstates/{SRC}_crop', f'blockstates/wild_{SRC}', f'models/block/wild_{SRC}'] + [f'models/block/{SRC}_stage{i}' for i in range(4)]: swap(A + f + '.json', A + f.replace(SRC, N) + '.json')
for f in (f'loot_table/blocks/{SRC}_crop', f'loot_table/blocks/wild_{SRC}', f'worldgen/feature/wild_{SRC}', f'worldgen/placed_feature/patch_wild_{SRC}'): swap(D + f + '.json', D + f.replace(SRC, N) + '.json')
item('wild_' + N, 'block/wild_' + N)
crate(N + '_crate', N)

ITEMS = {N: ('Củ cải trắng', 'White Radish'), N + '_seeds': ('Hạt củ cải trắng', 'White Radish Seeds'), N + '_slices': ('Củ cải trắng thái lát', 'White Radish Slices'),
 'radish_pork_soup': ('Canh củ cải thịt băm', 'White Radish and Pork Soup'), 'radish_beef_stew': ('Bò kho củ cải', 'Beef Stewed with White Radish')}
BLOCKS = {N + '_crop': ('Cây củ cải trắng', 'White Radish Crop'), 'wild_' + N: ('Củ cải trắng dại', 'Wild White Radish'), N + '_crate': ('Thùng củ cải trắng', 'White Radish Crate')}
for i in ITEMS: item(i)

S = N + '_slices'
craft(N + '_seeds', N)
cut(N, S, 3)
cook('radish_pork_soup', S, S, '#c:foods/raw_pork', 'green_onion')
cook('radish_beef_stew', S, S, '#c:foods/raw_beef', 'black_pepper', '#gardendelight:garlic_or_onion')

for t in ('radish', N): tag(C + f'crops/{t}.json', G(N))
tag(C + 'crops.json', '#c:crops/radish')
tag(C + 'foods/radish.json', G(N), G(S)); tag(C + 'foods/vegetable.json', G(N), G(S))
tag(C + 'seeds.json', G(N + '_seeds')); tag(C + 'storage_blocks.json', G(N + '_crate'))
tag(F + 'item/meals.json', G('radish_pork_soup'), G('radish_beef_stew'))
W = G('wild_' + N)
tag(F + 'item/wild_crops.json', W); tag(F + 'block/wild_crops.json', W); tag(M + 'block/sword_efficient.json', W)
for t in ('crops', 'maintains_farmland', 'bee_attractive'): tag(M + f'block/{t}.json', G(N + '_crop'))
tag(M + 'block/mineable/axe.json', G(N + '_crate')); tag(M + 'item/villager_plantable_seeds.json', G(N + '_seeds'))
seasons(N + '_crop', 'autumn', 'winter', 'spring')
edit('root', lambda o: add(o['criteria']['produce']['conditions']['items'][0]['items'], G(N)))
lang_all(ITEMS, BLOCKS, {})
