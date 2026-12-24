"""Texture đợt 5 gói Overworld. Một phần phối màu lại từ texture có sẵn của Garden Delight cho đồng bộ."""
import os, random, math, colorsys
from PIL import Image
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets', 'gardendelight', 'textures')
def load(p): return Image.open(os.path.join(T, p + '.png')).convert('RGBA')
def save(im, p): im.save(os.path.join(T, p + '.png'))
def h(c): return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
def art(rows, pal):
    im = Image.new('RGBA', (16, 16))
    for y, row in enumerate(rows):
        for x, c in enumerate(row[:16]):
            if c in pal: im.putpixel((x, y), h(pal[c]))
    return im
def lum(p): return 0.3 * p[0] + 0.59 * p[1] + 0.11 * p[2]
def ramp(im, cols, keep=lambda p, x, y: False):
    """Đổi màu theo độ sáng: tối nhất -> cols[0], sáng nhất -> cols[-1]."""
    px = [(x, y) for x in range(16) for y in range(16) if im.getpixel((x, y))[3] and not keep(im.getpixel((x, y)), x, y)]
    ls = sorted({round(lum(im.getpixel(p))) for p in px}); lo, hi = ls[0], max(ls[-1], ls[0] + 1)
    out = im.copy()
    for p in px:
        t = (lum(im.getpixel(p)) - lo) / (hi - lo); out.putpixel(p, h(cols[min(len(cols) - 1, int(t * len(cols)))]))
    return out

# ---- Ổi: lá, cây non, thùng ----
G_LEAF = ['24401f', '32562a', '426c35', '558242', '6d9a52', '88b168']
leaf = ramp(load('block/tangerine_leaves_stage0'), G_LEAF)
def blobs(im, spots, draw):
    im = im.copy()
    for x, y in spots: draw(im, x, y)
    return im
def put(im, x, y, c): im.putpixel((x % 16, y % 16), h(c))
def flower(im, x, y):
    for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)): put(im, x + dx, y + dy, 'f6f5ea')
    put(im, x, y, 'e8d98a')
def small(im, x, y):
    for dx, dy, c in ((0, 0, 'cfe58a'), (1, 0, 'a9cf62'), (0, 1, 'a0c75a'), (1, 1, '6b9a38'), (0, -1, 'a9cf62')): put(im, x + dx, y + dy, c)
def ripe(im, x, y):
    S = ['.lly.', 'lwlyd', 'llyyd', 'yyydd', '.ybd.']
    P = {'w': 'f4f7c0', 'l': 'dfe87c', 'y': 'c3d458', 'd': '93a83a', 'b': '5a4a26'}
    for j, row in enumerate(S):
        for i, c in enumerate(row):
            if c != '.': put(im, x + i, y + j, P[c])
SP = [(2, 1), (10, 3), (5, 9), (12, 10)]
save(leaf, 'block/guava_leaves_stage0')
save(blobs(leaf, [(4, 3), (12, 5), (7, 11), (14, 13), (1, 9)], flower), 'block/guava_leaves_stage1')
save(blobs(leaf, [(3, 3), (11, 4), (6, 10), (13, 12)], small), 'block/guava_leaves_stage2')
save(blobs(leaf, SP, ripe), 'block/guava_leaves_stage3')
sap = load('block/tangerine_sapling')
green = lambda p: p[1] > p[0]
save(ramp(sap, G_LEAF, keep=lambda p, x, y: not green(p)), 'block/guava_sapling')

side = load('block/taro_crate_side')
for n in ('guava', 'turmeric', 'lolot'): save(side, f'block/{n}_crate_side')
frame = load('block/tangerine_crate_top')
def crate_top(fill):
    im = frame.copy()
    for x in range(2, 14):
        for y in range(2, 14): im.putpixel((x, y), h(fill))
    return im
top = crate_top('4a3216')
def inside(im, x, y, c):
    if 2 <= x <= 13 and 2 <= y <= 13: im.putpixel((x, y), h(c))
for cx, cy in ((2, 2), (6, 2), (10, 2), (2, 6), (6, 6), (10, 6), (2, 10), (6, 10), (10, 10)):
    for j, row in enumerate(['.ly.', 'lwyd', 'lyyd', '.dd.']):
        for i, c in enumerate(row):
            if c != '.': inside(top, cx + i, cy + j, {'w': 'f4f7c0', 'l': 'dfe87c', 'y': 'c3d458', 'd': '93a83a'}[c])
save(top, 'block/guava_crate_top')
top = crate_top('3a2412'); rnd = random.Random(7)
for cx, cy in ((2, 2), (8, 3), (4, 6), (9, 7), (2, 10), (7, 11)):
    for j, row in enumerate(['.oood.', 'ohhood', '.oodd.']):
        for i, c in enumerate(row):
            if c != '.': inside(top, cx + i, cy + j, {'h': 'f2b04a', 'o': 'cf7a22', 'd': '94501a'}[c])
save(top, 'block/turmeric_crate_top')
L = {'e': '1f4a22', 'd': '2c6a2c', 'm': '3f8a37', 'l': '5fae4a', 'v': '9bd27a'}
top = crate_top('16341a')
for cx, cy in ((2, 2), (7, 2), (10, 5), (2, 6), (6, 7), (10, 10), (2, 10), (6, 11)):
    for j, row in enumerate(['mm.ll', 'mlvll', 'dmvld', '.dvm.', '..d..']):
        for i, c in enumerate(row):
            if c != '.': inside(top, cx + i, cy + j, L[c])
save(top, 'block/lolot_crate_top')
bag = load('block/tea_leaf_bag_top')
save(ramp(bag, ['14110f', '241e1a', '3a312a', '574a3f'], keep=lambda p, x, y: not p[1] > p[0] + 8), 'block/black_pepper_bag_top')

# ---- Hồ tiêu: dây bám thân, lá tim, chuỗi quả rủ ----
HEART = ['mm.lm', 'mlmlm', 'dmlmd', '.dmd.', '..e..']
def heart(im, x, y, flip=False, pal=L, sprite=HEART):
    for j, row in enumerate(sprite):
        for i, c in enumerate(row[::-1] if flip else row):
            if c != '.' and 0 <= x + i < 16 and 0 <= y + j < 16: im.putpixel((x + i, y + j), h(pal[c]))
def stem(im, x0, y0=0, y1=15, amp=1.2, c=('5d4a26', '7a6436')):
    last = None
    for y in range(y0, y1 + 1):
        x = round(x0 + amp * math.sin(y * 0.7))
        for xx in range(min(x, last if last is not None else x), max(x, last if last is not None else x) + 1): im.putpixel((xx, y), h(c[y % 3 == 0]))
        last = x
def spike(im, x, y, n, ripe=False):
    A, B = ('7fb648', '4f8430') if not ripe else ('8fc44e', 'c8402c')
    for k in range(n):
        im.putpixel((x, y + k), h(A if (k % 2 == 0) else B));
        if x + 1 < 16: im.putpixel((x + 1, y + k), h('3f6e28' if not ripe else ('5c9436' if k % 3 else 'a22e20')))
def vine(leaves, spikes=(), y0=0, ripe=False, flowers=()):
    im = Image.new('RGBA', (16, 16)); stem(im, 7, y0)
    if y0 < 6: stem(im, 11, 0, 15, 1.4); stem(im, 3, 0, 15, 1.0)
    for x, y, f in leaves: heart(im, x, y, f)
    for x, y, n in spikes: spike(im, x, y, n, ripe)
    for x, y, n in flowers:
        for k in range(n): im.putpixel((x, y + k), h('e6e3a6' if k % 2 else 'c9cf80'))
    return im
save(vine([(3, 10, False), (8, 7, True)], y0=8), 'block/pepper_vine_stage0')
full = [(1, 0, False), (9, 1, True), (5, 4, False), (11, 6, True), (0, 6, False), (6, 9, True), (1, 11, False), (11, 11, True)]
save(vine(full[:6], y0=0), 'block/pepper_vine_stage1')
save(vine(full, y0=0, flowers=[(4, 8, 4), (13, 10, 4), (9, 4, 4)]), 'block/pepper_vine_stage2')
save(vine(full, y0=0, spikes=[(3, 6, 6), (9, 5, 5), (13, 9, 6), (7, 12, 4)], ripe=True), 'block/pepper_vine_stage3')

# ---- Nghệ: lá dài đứng, hoa trắng hồng ----
def blade(im, x0, y0, x1, y1, w, dark=0):
    """Lá mác: phình ở giữa, thon nhọn ở ngọn, gân giữa sáng hơn một chút."""
    C = ['2a662b', '3b8436', '55a045', '7fc05c']; n = (abs(x1 - x0) + abs(y1 - y0)) * 3
    for k in range(n + 1):
        t = k / n; cx, cy = x0 + (x1 - x0) * t * t, y0 + (y1 - y0) * t
        r = w * math.sin(math.pi * min(1.0, 0.1 + 0.9 * t)) ** 0.8 if t < 1 else 0
        for dx in range(-3, 4):
            if abs(dx) <= r:
                x, y = round(cx + dx), round(cy)
                if 0 <= x < 16 and 0 <= y < 16:
                    c = 3 if dx == 0 and r >= 1 else (2 if dx <= 0 else 1); im.putpixel((x, y), h(C[max(0, c - dark)]))
def turmeric(blades, flower=0):
    im = Image.new('RGBA', (16, 16))
    for b in blades: blade(im, *b)
    if flower:
        for j, row in enumerate(['..p..', '.pwp.', '.wyw.', 'pwwwp', '.wyw.', '..g..', '..g..']):
            for i, c in enumerate(row):
                if c != '.': im.putpixel((5 + i, flower + j), h({'p': 'e79bb8', 'w': 'f7f0ee', 'y': 'f2cf52', 'g': '6fae4c'}[c]))
    return im
save(turmeric([(7, 15, 6, 10, 1), (8, 15, 10, 11, 1, 1)]), 'block/turmeric_stage0')
save(turmeric([(8, 15, 12, 8, 1.3, 1), (7, 15, 3, 8, 1.3, 1), (8, 15, 8, 5, 1.6)]), 'block/turmeric_stage1')
save(turmeric([(9, 15, 15, 6, 1.7, 1), (6, 15, 0, 6, 1.7, 1), (9, 15, 11, 2, 1.9), (6, 15, 4, 3, 1.9)]), 'block/turmeric_stage2')
mat = [(10, 15, 15, 4, 2.0, 1), (5, 15, 0, 4, 2.0, 1), (10, 15, 12, 0, 2.1), (5, 15, 3, 1, 2.1)]
im = turmeric(mat, 7)
for x, y in ((5, 15), (6, 15), (8, 15), (10, 15), (9, 14), (6, 14)): im.putpixel((x, y), h('cf7a22' if x % 2 else 'e6973a'))
save(im, 'block/turmeric_stage3'); save(turmeric(mat, 6), 'block/wild_turmeric')

# ---- Lá lốt: bụi thấp, lá tim bóng ----
BIG = ['.mm..mm.', 'mllm.mlm', 'mlmmlmmm', 'dmmmlmmd', 'edmmlmde', '.edmlde.', '..edde..', '...e....']
def lolot(small_, big, y=16, stems=()):
    im = Image.new('RGBA', (16, 16))
    for x0, y0, x1 in stems:
        for yy in range(y0, 16): im.putpixel((round(x0 + (x1 - x0) * (yy - y0) / max(1, 15 - y0)), yy), h('4d7a34'))
    for a in small_: heart(im, *a)
    for a in big: heart(im, *a, sprite=BIG)
    return im
save(lolot([(3, 11, False), (8, 10, True)], [], stems=[(7, 13, 7)]), 'block/lolot_stage0')
save(lolot([(1, 10, False), (10, 10, True), (5, 7, False)], [], stems=[(3, 12, 7), (12, 12, 8), (7, 10, 7)]), 'block/lolot_stage1')
save(lolot([(0, 10, False), (11, 10, True), (10, 5, True), (2, 5, False)], [(4, 7, False)], stems=[(2, 12, 7), (13, 12, 8), (12, 8, 8), (4, 8, 7)]), 'block/lolot_stage2')
grown = lolot([(0, 11, False), (11, 11, True)], [(0, 3, False), (8, 4, True), (4, 8, False)], stems=[(2, 9, 6), (13, 9, 9), (7, 6, 7), (2, 13, 6), (13, 13, 9)])
for y in range(1, 6): grown.putpixel((7, y), h('f0eccb' if y % 2 else 'd9d6a4'))
save(grown, 'block/lolot_stage3'); save(grown, 'block/wild_lolot')

# ---- Vật phẩm ----
GP = {'o': '56691f', 'd': '8ba038', 'm': 'b7cb52', 'l': 'd8e47c', 'w': 'f3f7bf', 'b': '4d3a1c', 'g': '3f7a32', 'k': '2c5a26', 'r': 'c9dc78', 'p': 'f08a86', 'q': 'e06a70', 'n': 'fbc0ae', 's': 'f3e2a6'}
save(art(['.....bg.........', '....bbggk.......', '...oooogkk......', '..ollmmok.......', '.olwllmmo.......', '.olwlmmmdo......', '.ollmmmmdo......', '.olmmmm.rrrrr...', '.ommmmrrnnnnnrr.', '.odmmdrnppppppnr', '..oddrnppsqspppr', '...oorpsqqqqqspr', '.....rnpsqqqspnr', '.....orpppspppro', '......orrnnnrro.', '........ooooo...'], GP), 'item/guava')
save(art(['................', '................', '...rrrrr........', '..rnnppnr.......', '.rnpsqspnr......', '.rpsqqqspr......', '.rnpsqspnrrrrr..', '..rnpppnrnnppnr.', '...rrrrrnpsqspnr', '...rrrrrpsqqqspr', '..rnnppnrpsqspnr', '.rnpsqspnrppppr.', '.rpsqqqsprrrrr..', '.rnpsqspnr......', '..rnpppnr.......', '...rrrrr........'], GP), 'item/guava_slices')
plate = load('item/fried_banana')
def on_plate(rows, pal, y0=2):
    im = plate.copy()
    for x in range(16):
        for y in range(16):
            p = im.getpixel((x, y))
            if p[3] and not (abs(p[0] - p[1]) < 40 and p[2] >= p[0] - 5): im.putpixel((x, y), (0, 0, 0, 0))
    t = art(rows, pal); im.alpha_composite(t, (0, 0)); return im
PB = {**GP, 'e': '2a221c', 'c': 'c9c2b4', 'a': '8a4c24', 't': 'c98645', 'y': 'e6b264', 'u': 'f3d08a', 'z': '6b3a1a'}
save(on_plate(['', '...rrrrr........', '..rnnppnr.......', '.rnpsqspnr......', '.rpsqqqsprrrrr..', '.rnpsqsprnnppnr.', '..rnpprnpsqspnr.', '...rrrrpsqqqspr.', '..www..npsqspnr.', '.wewwew.rnppnr..', '.wwwewww.rrrr...', 'wewwwwewwcc.....'], {**PB, 'w': 'f7f3ea', 'e': '3a312a'}), 'item/guava_with_pepper_salt')
save(ramp(load('item/dried_jackfruit'), ['8c3a34', 'b4544a', 'd97a68', 'f0a489']), 'item/dried_guava')
save(on_plate(['', '', '', '.....zzzzzz.....', '...zztttttyzz...', '..ztyupqqpuytz..', '.ztyuqpnnpquytz.', '.ztupqnppnqputz.', '.zaytupqqputyaz.', '.zaatyyuuyytaaz.', '..zaaattttaaaz..', '...zzzzzzzzzz...'], PB), 'item/guava_tart')
save(art(['................', '......ooo.......', '.....onnno......', '....onnppqo.....', '....onpppqo.....', '....onpspqo.....', '....onpppqo.....', '....onppsqo.....', '....onpppqo.....', '....onspppo.....', '....oqppqqo.....', '.....ooooo......', '......atz.......', '......atz.......', '......atz.......', '.......z........'], {**PB, 'o': 'a8444c'}), 'item/guava_popsicle')
def liquid(src, cols, sel): return ramp(load(src), cols, keep=lambda p, x, y: not sel(p, x, y))
orange = lambda p, x, y: p[0] > 150 and p[0] > p[2] + 60 and y >= 6
save(liquid('item/orange_juice', ['c95a5e', 'e87a78', 'f59c92', 'fbc0b2'], orange), 'item/guava_juice')
save(liquid('item/pineapple_juice', ['d98a80', 'f0aca0', 'f8cdbf', 'fde6da'], orange), 'item/guava_smoothie')
save(liquid('item/pineapple_juice', ['c98412', 'e0a522', 'f2c544', 'fbe08a'], orange), 'item/golden_milk')
save(liquid('item/pineapple_juice', ['6e5a1c', '8f7a2a', 'ae9a40', 'cfbd68'], orange), 'item/guava_leaf_tea')
jam = load('item/strawberry_jam'); red = lambda p, x, y: p[0] > p[1] + 60 and p[0] > 110 and y > 3
save(liquid('item/strawberry_jam', ['b5524e', 'd87468', 'ee9a86'], red), 'item/guava_jam')
bowl0 = load('item/chicken_herb_salad')
def bowl(cols, seed, dots=(), rim=True):
    """Phần món nằm trong bát: các điểm không phải màu nâu của bát, tô lại theo bảng màu."""
    im = bowl0.copy(); rr = random.Random(seed); ys = [y for y in range(16) for x in range(16) if im.getpixel((x, y))[3]]; y0 = min(ys)
    body = [(x, y) for y in range(y0, y0 + 6) for x in range(1, 15) if im.getpixel((x, y))[3] and not (im.getpixel((x, y))[0] < 110 and im.getpixel((x, y))[1] < 70)]
    for x, y in body:
        t = (y - y0) / 5; c = cols[min(len(cols) - 1, max(0, int((1 - t) * len(cols) * 0.6 + rr.random() * len(cols) * 0.5)))]; im.putpixel((x, y), h(c))
    for k, c in dots:
        for p in rr.sample(body, min(k, len(body))): im.putpixel(p, h(c))
    return im
save(bowl(['d8687a', 'f08a86', 'f7b4a4', 'dfe87c'], 3, [(6, '4f9a3c'), (4, 'f4e6cf'), (3, 'b8743a')]), 'item/guava_salad')
save(bowl(['8f3b22', 'b85530', 'd87a44', 'ee9f62'], 5, [(5, 'f08a86'), (3, 'f6e3b4'), (3, '4f9a3c')]), 'item/guava_glazed_chicken')
save(bowl(['3f2016', '5e3020', '7d452c', '9c6240'], 8, [(6, '1e1713'), (4, 'efe3c8'), (4, '63ad4c')]), 'item/black_pepper_beef')
save(bowl(['6b2d12', '8f4218', 'b5622a', 'd58b46'], 11, [(5, '1e1713'), (4, 'f0d9b4'), (3, '63ad4c')]), 'item/braised_pepper_fish')
save(bowl(['c07a12', 'dc9a1e', 'efb93a', 'f8d568'], 14, [(5, 'e8702a'), (4, 'f7ecc4'), (3, '4f9a3c')]), 'item/turmeric_chicken_curry')
save(bowl(['5b8a4a', '86b068', 'b5cf92', 'd8e6b8'], 17, [(8, '2c6a2c'), (3, 'd98f78')]), 'item/lolot_soup')
save(on_plate(['', '', '......aaaaa.....', '....aauuyyyaa...', '...auuyyytyyya..', '..auyytyyyyyyya.', '..auyyyyytyytya.', '.auyytyyyyyyyyta', '.ayyyyyytyyytyta', '.atytyyyyyytyta.', '.gataytytytatag.', '.wkpgatatagpkvw.', '..gvkwpgvkwgpg..'], {**PB, 'y': 'f0b52e', 'u': 'fbdc74', 't': 'd4881c', 'a': '9c5a10', 'v': '9bd27a', 'w': 'f7f3e2'}), 'item/banh_xeo')
om = ramp(load('item/green_onion_omelette'), ['24541f', '2f7030', '3f8a37'], keep=lambda p, x, y: not (p[1] > p[0] + 15))
save(om, 'item/lolot_omelette')
RL = {'k': '16341a', 'd': '245a26', 'm': '357a31', 'l': '4f9c40', 'v': '86c268', 'r': 'b03a34', 'q': 'd9645a', 's': '6b3a22', 't': '8f5632'}
roll = ['................', '..........kkk...', '........kkmlmk..', '......kkmlvlmmk.', '....kkmlvlmmdrk.', '..kkmlvlmmddrqk.', '.kmlvlmmddkkkkk.', '.krmmmddkkmlmk..', '.kqrddkkmlvlmmk.', '..kkkkmlvlmmdrk.', '..kkmlvlmmddrqk.', '.kmlvlmmddkkkk..', '.krmmmddkk......', '.kqrddkk........', '..kkkk..........', '................']
save(art(roll, RL), 'item/raw_beef_in_lolot')
save(art(roll, {**RL, 'k': '14200f', 'd': '26381a', 'm': '3a5224', 'l': '536e30', 'v': '7d9348', 'r': '6b3a22', 'q': '9a6238'}), 'item/beef_in_lolot')
save(art(['................', '..........kk....', '.........kmgk...', '..oo.....kgk....', '.ohho...okk.....', '.ohaao.ohho.....', '..oaaooohaao....', '...oaahhaaado...', '..ohhaaaaaado...', '.ohaaadaaddo....', '.oaadaaaddoooo..', '..oddaadoohhaao.', '...oooooohaaado.', '........oaaddo..', '.........oooo...', '................'], {'o': '6e3a12', 'h': 'f3b655', 'a': 'd9892c', 'd': 'a85e1c', 'k': '3f7a32', 'm': '7fbf58', 'g': '5a9c42'}), 'item/turmeric')
save(ramp(load('item/dried_green_tea'), ['9a5c0c', 'c67f14', 'e6a326', 'f6c648', 'fde08a']), 'item/turmeric_powder')
save(art(['........gg......', '.......gk.......', '......ldk.......', '.....ldald......', '.....dallda.....', '....ldadlda.....', '....allddald....', '.....ddaldda....', '.....laldda.....', '....dlddalda....', '....addaldd.....', '.....laddal.....', '.....ddald......', '......lad.......', '......dd........', '................'], {'g': '6b5a30', 'k': '4d7a34', 'l': 'a9d468', 'a': '7fb648', 'd': '4c8030'}), 'item/fresh_peppercorns')
def corn(im, x, y):
    for j, row in enumerate(['.ho.', 'haoo', 'oaok', '.kk.']):
        for i, c in enumerate(row):
            if c != '.': im.putpixel((x + i, y + j), h({'h': '7a6a5c', 'a': '54483e', 'o': '362d26', 'k': '1a1512'}[c]))
im = Image.new('RGBA', (16, 16))
for p in ((2, 2), (8, 1), (11, 5), (5, 6), (1, 9), (9, 9), (5, 11), (11, 12)): corn(im, *p)
save(im, 'item/black_pepper')
save(art(['................', '...eee....eee...', '..emmme..emlle..', '.emllmmeemmllme.', '.emlmmmdvmmmlme.', '.emmdmmmvmmdmme.', '.edmmdmmvmdmmde.', '.edmmmdmvdmmmde.', '.eddmmmdvmmmdde.', '..eddmmmvmmdde..', '...eddmmvmdde...', '....eddmvdde....', '.....eddvde.....', '......eeve......', '........vv......', '.........vv.....'], {**L, 'e': '173a1b', 'l': '58a848', 'v': '9bd27a'}), 'item/lolot_leaf')
