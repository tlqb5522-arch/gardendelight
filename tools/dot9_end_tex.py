"""Texture đợt 5 gói The End."""
from dot5_nether_tex import *
from dot6_hanging_tex import sheet, GREEN

# ---- Khế: lá tím nhạt, hoa hồng tím, quả vàng tươi ----
S_LEAF = ['6a4c92', '8262ac', '9b7cc6', 'b498da', 'cdb6ea', 'e6d8f8']
leaf = ramp(load('block/tangerine_leaves_stage0'), S_LEAF)
sflower = stamp(['.p.p.', 'pwpwp', '.pyp.', 'pwpwp', '.p.p.'], {'p': 'f07ab8', 'w': 'ffc4e2', 'y': 'fff2b0'})
save(leaf, 'block/starfruit_leaves_stage0')
for i in (1, 2, 3): save(blobs(leaf, [(1, 1), (10, 3), (4, 9), (12, 11)], sflower), f'block/starfruit_leaves_stage{i}')
s = ramp(sap, S_LEAF, keep=lambda p, x, y: not green(p))
save(ramp(s, ['9c948c', 'cfc8c0'], keep=lambda p, x, y: tuple(p) in [h(c) for c in S_LEAF]), 'block/starfruit_sapling')
for n in ('starfruit', 'tremella'): save(side, f'block/{n}_crate_side')
SY = ['b8780c', 'd99a14', 'f4bc24', 'fdd84c', 'fff0a0']
save(sheet(GREEN, 3, 3, 'f07ab8', 'fff2b0', seed=90), 'block/hanging_starfruit_stage0')
def ribbed(pal, seed, wd, hd):
    im = sheet(pal, wd, hd, seed=seed)   # gờ khế: mép sáng, khe tối
    for y in range(hd):
        for x in range(wd):
            im.putpixel((x, y), h(pal[max(0, [4, 3, 1, 1, 2, 4][x] - (y >= hd - 2))]))
    return im
save(ribbed(GREEN, 91, 6, 4), 'block/hanging_starfruit_stage1'); save(ribbed(SY, 92, 6, 7), 'block/hanging_starfruit_stage2')
top = blobs(crate_top('4a3216'), [(2, 2), (8, 2), (5, 5), (2, 8), (9, 8), (6, 10)], stamp(['..y..', 'yylyy', '.lwl.', '.y.y.', 'd...d'], {'y': 'f4bc24', 'l': 'fdd84c', 'w': 'fff0a0', 'd': 'b8780c'}, inside))
save(top, 'block/starfruit_crate_top')

# ---- Nấm tuyết ----
TW = ['bfae80', 'dccfa8', 'ece4cc', 'f8f4e8', 'ffffff']
im = Image.new('RGBA', (16, 16)); rr = random.Random(3)   # cánh xoè từ giữa cạnh dưới
for x in range(16):
    for y in range(16):
        dx, dy = x - 7.5, 15.5 - y; d = math.hypot(dx, dy * 0.98); a = math.atan2(dx, dy)
        edge = 14.6 + 1.3 * math.sin(a * 9 + 1) - (2.2 if abs(math.sin(a * 4.5 + .6)) < .16 else 0)
        if d > edge or abs(dx) > 1.8 + dy * 0.95: continue
        fold = math.sin(a * 13 + d * 0.35)
        im.putpixel((x, y), h(TW[max(0, min(4, round(0.7 + d / 5.2 + fold * 0.8 + rr.random() * .4)))]))
save(im, 'block/tremella_frill')
def ruffle(rings, cols, edge=None):
    """Nấm tuyết nhìn thẳng: các cánh tròn xếp lớp từ ngoài vào, mép cánh sáng, chỗ cánh đè lên nhau tối. rings: (số cánh, bán kính vòng, bán kính cánh, góc lệch)."""
    im = Image.new('RGBA', (16, 16))
    for n, rad, pr, off in rings:
        for k in range(n):
            a = off + 2 * math.pi * k / n; cx, cy = 7.5 + rad * math.cos(a), 7.5 + rad * math.sin(a) * .9
            for x in range(16):
                for y in range(16):
                    d = math.hypot(x - cx, y - cy)
                    if d > pr: continue
                    out = ((x - cx) * math.cos(a) + (y - cy) * math.sin(a)) / pr   # 1 = mép ngoài cánh, -1 = gốc cánh
                    im.putpixel((x, y), h(cols[0 if d > pr - .75 and out < .45 else 4 if out > .35 else 3 if out > -.2 else 2 if out > -.6 else 1]))
    if edge:
        src = im.copy()
        for x in range(16):
            for y in range(16):
                if src.getpixel((x, y))[3] and any(not (0 <= x + i < 16 and 0 <= y + j < 16) or not src.getpixel((x + i, y + j))[3] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): im.putpixel((x, y), h(edge))
    return im
RUFF = [(7, 5.0, 2.9, .3), (5, 3.0, 2.7, .9), (3, 1.4, 2.0, .2)]
im = ruffle(RUFF, TW)
save(im, 'block/tremella_front')
tstamp = stamp(['.wwd.', 'wdwwd', 'wwyww', 'dwwdw', '.dww.'], {'w': 'fbf9f0', 'd': 'd8cda8', 'y': 'c9b98c'}, inside)
save(blobs(crate_top('4c4636'), [(2, 2), (8, 2), (5, 5), (10, 6), (2, 9), (7, 9)], tstamp), 'block/tremella_crate_top')
TR = {'k': '8f8260'}
save(ruffle(RUFF, ['b8a878', *TW[1:]], TR['k']), 'item/tremella')
save(ruffle(RUFF, ['a07c38', 'c4a456', 'dcc27a', 'eedca0', 'f8ecc4'], '6e5426'), 'item/dried_tremella')

# ---- Hoa quỳnh: thân dẹt khía răng cưa, hoa trắng to, đài hồng ----
CA = {'0': '1f4a3a', '1': '2f6a4c', '2': '458a5e', '3': '6cb080'}
def pad(im, x0, y0, x1, y1, wd):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for k in range(n + 1):
        t = k / n; cx = x0 + (x1 - x0) * t; cy = round(y0 + (y1 - y0) * t); ww = wd if 0 < k < n else max(1, wd - 2); notch = k % 4 == 3
        for j in range(ww):
            if notch and wd > 2 and j in (0, ww - 1): continue
            clip(im, round(cx - ww / 2 + j + .01), cy, CA['3' if j == ww // 2 else '1' if j == ww - 1 else '2' if j else '0'])
def cactus(pads):
    im = Image.new('RGBA', (16, 16))
    for q in pads: pad(im, *q)
    return im
P0 = [(8, 15, 7, 10, 3), (9, 14, 11, 11, 2)]
P1 = [(8, 15, 6, 5, 3), (9, 14, 13, 7, 3), (7, 14, 2, 9, 3)]
P2 = [(8, 15, 7, 3, 4), (9, 14, 14, 5, 3), (7, 14, 1, 6, 3), (9, 15, 14, 11, 2)]
BUD = stamp(['.w.', 'wwp', 'pwp', '.r.', '.g.'], {'w': 'fbe8f2', 'p': 'f0a8cc', 'r': 'c85a92', 'g': '6cb080'}, clip)
FL = {'w': 'ffffff', 'v': 'f0e8fa', 'l': 'dccdf0', 'y': 'ffe27a', 'p': 'f0a0c8', 'g': 'd8708a'}
BLOOM = stamp(['..w.w..', 'wwvwvww', '.vwyvw.', 'wwyyyww', '.lvyvl.', 'pwlvlwp', '..p.p..'], FL, clip)
save(cactus(P0), 'block/epiphyllum_stage0'); save(cactus(P1), 'block/epiphyllum_stage1')
save(blobs(cactus(P2), [(6, 0), (13, 2), (0, 3)], BUD), 'block/epiphyllum_stage2')
save(blobs(cactus(P2), [(4, 0), (9, 5), (0, 6)], BLOOM), 'block/epiphyllum_stage3')
im = Image.new('RGBA', (16, 16)); pad(im, 5, 14, 9, 2, 5); pad(im, 9, 9, 13, 5, 3); save(im, 'item/epiphyllum_cutting')
save(art(['................', '......ww..ww....', '..ww.wvvwwvvw...', '.wvvwwvlwvlvw...', '.wvlvwvlwlvw.ww.', '..wvlvwyyvlwwvvw', '...wvlyyyyvwvlvw', '.wwwvvyooyyvlvw.', 'wvvllvyyoyvvlw..', 'wvlvvwlyyvlwvvw.', '.www.wvlwlvlwvw.', '...pwvvwwvvwpw..', '...gpwwppwwpg...', '..kgg.pggp......', '.kk....gk.......', 'kk..............'],
  {'w': 'ffffff', 'v': 'efe6fa', 'l': 'd2c0ea', 'y': 'ffe27a', 'o': 'f0b83a', 'p': 'f0a0c8', 'g': 'c85a92', 'k': '458a5e'}), 'item/epiphyllum_flower')

# ---- Vật phẩm khế ----
SF = {'o': '8a5608', 'd': 'c98a12', 'm': 'f0b41e', 'l': 'fdd84c', 'w': 'fff4b8', 'g': '7aa83e', 'k': '5a4424'}
sf = ['...........kk...', '..........kk....', '.......oogko....', '.....oolmggdo...', '....owlomlodmo..', '...owlmolmodmo..', '..owlmdolmodmo..', '..olmmdlmmodmo..', '.owlmdolmdommo..', '.olmmdolmdomdo..', '.olmdolmmdodo...', '.olmdolmdomdo...', '..omdomdommo....', '..oddommoddo....', '...oooddooo.....', '......oo........']
save(art(sf, SF), 'item/starfruit')
save(art(sf, {**SF, 'o': '33521c', 'd': '5a8a2c', 'm': '7eb03c', 'l': 'a4d05a', 'w': 'd8f0a0'}), 'item/green_starfruit')
star = stamp(['....o....', '...olo...', '...owo...', 'ooolwlooo', 'olwwcwwlo', '.olwcwlo.', '..owwwo..', '.olwowlo.', '.olo.olo.', '..o...o..'], {'o': 'b87a10', 'l': 'fdd84c', 'w': 'fff4b8', 'c': '9a6a1c'}, clip)
slices = blobs(Image.new('RGBA', (16, 16)), [(7, 0), (0, 5)], star); save(slices, 'item/starfruit_slices')
save(ramp(slices, ['33521c', '7eb03c', 'b8dc70', 'e4f4b0']), 'item/sliced_green_starfruit')
save(liquid('item/orange_juice', ['cc9414', 'e8b428', 'f8d450', 'fff0a0'], orange), 'item/starfruit_juice')
save(liquid('item/strawberry_jam', ['b8780c', 'e0a01c', 'f8cc48'], red), 'item/starfruit_jam')
def topped(im, spots, draw): return blobs(im, spots, draw)
mini = stamp(['.y.', 'ywy', 'y.y'], {'y': 'fdd84c', 'w': 'c98a12'}, clip)
ys = lambda im: min(y for y in range(16) for x in range(16) if im.getpixel((x, y))[3])
def soup(cols, seed, dots, stars=()):
    im = bowl(cols, seed, dots); y = ys(im); return blobs(im, [(x, y + dy) for x, dy in stars], mini)
save(soup(['c0581c', 'd87a30', 'e89a4c', 'f4bc74'], 51, [(6, 'f4ead8'), (4, 'd8301e'), (4, '4f9a3c')], [(4, 1), (9, 2)]), 'item/starfruit_fish_soup')
save(soup(['4a2416', '6b3620', '8a4a2c', 'a8623c'], 52, [(5, 'efe3c8'), (4, '63ad4c')], [(3, 2), (7, 1), (10, 2)]), 'item/starfruit_beef')
save(liquid('item/orange_juice', ['b8a4dc', 'd0c0ec', 'e6daf8', 'faf4ff'], orange), 'item/epiphyllum_tea')
save(bowl(['c8b088', 'dcc8a0', 'ece0c0', 'f8f2e0'], 53, [(8, 'ffffff'), (4, 'd98f78'), (4, '63ad4c'), (3, 'f0a0c8')]), 'item/epiphyllum_soup')
save(bowl(['e0a01c', 'f4c030', 'fcd85c', 'ffeb98'], 54, [(9, 'ffffff'), (4, '63ad4c'), (3, 'f0a0c8')]), 'item/epiphyllum_eggs')
save(bowl(['d8b870', 'e8d098', 'f4e8c4', 'fcf8ec'], 55, [(9, 'ffffff'), (5, 'c9a860'), (3, 'd8301e')]), 'item/tremella_che')
save(bowl(['c89a3c', 'dcb458', 'eccc7c', 'f6e2a8'], 56, [(9, 'ffffff'), (4, 'e8762c'), (4, '63ad4c')]), 'item/tremella_chicken_soup')
save(soup(['c8dca0', 'e0ecc4', 'f4f6e4', 'ffffff'], 57, [(4, 'd9a070'), (4, '3f8a37'), (2, 'd8361e')], [(4, 1), (9, 2)]), 'item/tremella_salad')
save(soup(['3a2466', '543a8c', '7456b0', '9a7ed0'], 58, [(6, 'ffffff'), (4, 'e6daf8')], [(4, 0), (9, 1), (6, 2)]), 'item/starlight_che')
