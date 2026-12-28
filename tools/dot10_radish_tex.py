"""Texture củ cải trắng. Chạy trước dot10_radish.py hay sau đều được."""
import os, random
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
# w sáng, a thân, b bóng, c bóng đậm, o viền; g vai củ xanh nhạt; K L M N lá đậm tới nhạt
P = dict(w='ffffff', a='f4f2ea', b='dcdacb', c='b9b6a2', o='5f5b48', g='cfe3a4', G='a6c672', K='1d4a1c', L='2f6d25', M='47933a', N='79c057')
save(art(['...........K.K..', '.........KKMKNK.', '.......KKMNMLMK.', '........KLMNMNLK', '......ooGKLMNMK.', '.....ogggGKLKLK.', '....owggGGoKLK..', '...owwagGbo.K...', '..owwaaabbo.....', '..owaaaabco.....', '.owaaaabbo......', '.owaaabbco......', '.oaaabbco.......', '.oabbcoo........', 'obcooo..........', 'oo..............'], P), 'item/white_radish')
SLICE = ['..oooo..', '.owwwwo.', 'owaaaawo', 'owabbawo', 'owabbabo', 'owaaaabo', '.obbbbo.', '..oooo..']
im = Image.new('RGBA', (16, 16))
for sx, sy in ((1, 0), (8, 4), (1, 8)):
    for y, r in enumerate(SLICE):
        for x, c in enumerate(r):
            if c != '.' and sx + x < 16 and sy + y < 16: im.putpixel((sx + x, sy + y), h(P[c]))
save(im, 'item/white_radish_slices')
im = Image.new('RGBA', (16, 16))
for x, y in ((4, 2), (9, 1), (12, 4), (6, 5), (2, 7), (10, 8), (5, 10), (13, 10), (8, 12), (3, 13)):
    for dx, dy, c in ((0, 0, 'e2a07a'), (1, 0, 'b86a48'), (0, 1, 'a85c3e'), (1, 1, '7c3e2a')): im.putpixel((x + dx, y + dy), h(c))
save(im, 'item/white_radish_seeds')

# Cây: lá xẻ thuỳ mọc toả từ cổ củ, củ trắng nhô lên khi chín
def leaf(im, pts, lobes, dark=0):
    """Gân lá đi qua pts, mỗi điểm trong lobes toé hai bên một thuỳ."""
    C = ['1d4a1c', '2f6d25', '47933a', '79c057']
    def put(x, y, k):
        if 0 <= x < 16 and 0 <= y < 16: im.putpixel((x, y), h(C[max(0, min(3, k - dark))]))
    path = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        path += [(round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)) for k in range(n)]
    path.append(pts[-1])
    for i, (x, y) in enumerate(path):
        wd = lobes[min(len(lobes) - 1, i * len(lobes) // len(path))]
        steep = i + 1 < len(path) and abs(path[-1][0] - path[0][0]) < abs(path[-1][1] - path[0][1])
        for d in range(1, wd + 1):
            for s in (-1, 1):
                a, b = (x + s * d, y) if steep else (x, y + s * d)
                put(a, b, (2 if s < 0 else 1) - (d == wd))
    for i, (x, y) in enumerate(path): put(x, y, 3 if i % 4 else 2)
def crown(leaves, root=0):
    im = Image.new('RGBA', (16, 16))
    for l in leaves: leaf(im, *l)
    R = ['.gGg.', 'owaab', 'owabc']
    for j, row in enumerate(R[:root]):
        for i, c in enumerate(row):
            if c != '.': im.putpixel((5 + i, 16 - root + j), h(P[c]))
    return im
save(crown([([(7, 15), (5, 12)], [0, 1]), ([(8, 15), (10, 12)], [0, 1], 1)]), 'block/white_radish_stage0')
save(crown([([(8, 15), (12, 10)], [0, 1, 1], 1), ([(7, 15), (3, 10)], [0, 1, 1]), ([(7, 15), (8, 8)], [0, 1, 2, 1])]), 'block/white_radish_stage1')
MID = [([(9, 14), (14, 7)], [0, 1, 2, 1], 1), ([(6, 14), (1, 7)], [0, 1, 2, 1], 1), ([(8, 14), (11, 4)], [0, 1, 1, 2, 1]), ([(7, 14), (4, 4)], [0, 1, 1, 2, 1])]
save(crown(MID, 1), 'block/white_radish_stage2')
BIG = [([(9, 13), (15, 7)], [0, 1, 2, 1], 1), ([(6, 13), (0, 7)], [0, 1, 2, 1], 1), ([(9, 13), (13, 2)], [0, 1, 1, 2, 2, 1]), ([(6, 13), (2, 2)], [0, 1, 1, 2, 2, 1]), ([(7, 13), (8, 1)], [0, 1, 2, 1, 2, 1])]
save(crown(BIG, 3), 'block/white_radish_stage3')
wild = crown([l for l in MID], 2)            # củ cải dại: thêm ngồng hoa bốn cánh trắng tím
for x, y0 in ((7, 2), (10, 4), (4, 5)):
    for y in range(y0 + 2, 13): wild.putpixel((x, y), h('6fa04a'))
    for dx, dy, c in ((0, -1, 'f4eef8'), (-1, 0, 'e2cdee'), (1, 0, 'e2cdee'), (0, 1, 'c9a8dc'), (0, 0, 'f2d65a')): wild.putpixel((x + dx, y0 + dy), h(c))
save(wild, 'block/wild_white_radish')

save(load('block/taro_crate_side'), 'block/white_radish_crate_side')
top = load('block/tangerine_crate_top')
for x in range(2, 14):
    for y in range(2, 14): top.putpixel((x, y), h('3a2a18'))
for cx, cy, f in ((2, 2, 0), (8, 3, 1), (3, 6, 1), (8, 7, 0), (2, 10, 0), (8, 11, 1)):
    for j, row in enumerate(['MGwaab', 'LgaabC', '.gabb.']):
        for i, c in enumerate(row[::-1] if f else row):
            if c in P and 2 <= cx + i <= 13 and 2 <= cy + j <= 13: top.putpixel((cx + i, cy + j), h(P[c]))
save(top, 'block/white_radish_crate_top')

bowl0 = load('item/chicken_herb_salad')
def bowl(cols, seed, dots=()):
    im = bowl0.copy(); rr = random.Random(seed); y0 = min(y for y in range(16) for x in range(16) if im.getpixel((x, y))[3])
    body = [(x, y) for y in range(y0, y0 + 6) for x in range(1, 15) if im.getpixel((x, y))[3] and not (im.getpixel((x, y))[0] < 110 and im.getpixel((x, y))[1] < 70)]
    for x, y in body:
        t = (y - y0) / 5; im.putpixel((x, y), h(cols[min(len(cols) - 1, max(0, int((1 - t) * len(cols) * 0.6 + rr.random() * len(cols) * 0.5)))]))
    for k, c in dots:
        for p in rr.sample(body, min(k, len(body))): im.putpixel(p, h(c))
    return im
save(bowl(['c9b98a', 'dccfa4', 'ebe2c2', 'f7f2e2'], 61, [(9, 'ffffff'), (5, 'b8745a'), (4, '4f9a3c')]), 'item/radish_pork_soup')
save(bowl(['6a2c12', '8e4119', 'b45a24', 'd07a38'], 62, [(8, 'f6efd8'), (5, '4a2012'), (3, '63ad4c')]), 'item/radish_beef_stew')
