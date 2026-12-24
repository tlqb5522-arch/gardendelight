"""Texture đợt 5 gói Nether. Dùng lại bộ vẽ của gói Overworld (chạy lại gói đó cho ra đúng file cũ)."""
from dot5_overworld_tex import *

# ---- Lựu: lá xanh ngọc, hoa cam sáng, quả hồng tươi viền vàng để nổi giữa Rừng đỏ thẫm ----
P_LEAF = ['0b4a45', '0f6a5e', '178a76', '27ab8e', '4cc9a6', '8ae6c4']
leaf = ramp(load('block/tangerine_leaves_stage0'), P_LEAF)
def stamp(rows, pal, at=put):
    def draw(im, x, y):
        for j, row in enumerate(rows):
            for i, c in enumerate(row):
                if c != '.': at(im, x + i, y + j, pal[c])
    return draw
def clip(im, x, y, c):
    if 0 <= x < 16 and 0 <= y < 16: im.putpixel((x, y), h(c))
pflower = stamp(['.yoy.', 'yoooy', 'ooyoo', '.roor', '..r..'], {'y': 'ffd24a', 'o': 'ff8a1e', 'r': 'e0531a'})
psmall = stamp(['.yy.', 'yppy', 'yphy', '.yy.'], {'y': 'ffc23c', 'p': 'ff9a6a', 'h': 'ffd9a8'})
pripe = stamp(['.yyyy.', 'ywhppy', 'yhpppy', 'ypppqy', 'yppqqy', '.yqqy.', '.y..y.'], {'y': 'ffd24a', 'w': 'fff0f4', 'h': 'ffa6c4', 'p': 'ff4f8f', 'q': 'd92670'})
save(leaf, 'block/pomegranate_leaves_stage0')
save(blobs(leaf, [(1, 1), (10, 3), (4, 9), (12, 11)], pflower), 'block/pomegranate_leaves_stage1')
save(blobs(leaf, [(2, 2), (11, 4), (5, 10), (13, 12)], psmall), 'block/pomegranate_leaves_stage2')
save(blobs(leaf, [(1, 1), (9, 5), (2, 10)], pripe), 'block/pomegranate_leaves_stage3')
s = ramp(sap, P_LEAF, keep=lambda p, x, y: not green(p))
save(ramp(s, ['1b4d4d', '2f7a78'], keep=lambda p, x, y: tuple(p) in [h(c) for c in P_LEAF]), 'block/pomegranate_sapling')
for n in ('pomegranate', 'lingzhi'): save(side, f'block/{n}_crate_side')
top = crate_top('3a1420')
top = blobs(top, [(x, y) for y in (2, 6, 10) for x in (2, 6, 10)], stamp(['.hp.', 'hwpq', 'ppyq', '.qq.'], {'w': 'fff0f4', 'h': 'ffa6c4', 'p': 'ff4f8f', 'q': 'c41f62', 'y': 'ffd24a'}, inside))
save(top, 'block/pomegranate_crate_top')
top = blobs(crate_top('2a120c'), [(2, 2), (8, 2), (5, 5), (2, 8), (9, 7), (6, 10)], stamp(['.dmm.', 'dmlymd', 'dlyycd', '.dcc.'], {'d': '6a1a12', 'm': 'a8321c', 'l': 'd65a26', 'y': 'f0a040', 'c': 'fbe6b8'}, inside))
save(top, 'block/lingzhi_crate_top')
save(ramp(bag, ['5a1712', '8e2a1e', 'bd4530', 'dc7350'], keep=lambda p, x, y: not p[1] > p[0] + 8), 'block/sichuan_pepper_bag_top')

# ---- Linh chi: mặt trên vân đồng tâm từ cuống (cạnh trên) ra mép kem ----
im = Image.new('RGBA', (16, 16)); rr = random.Random(4)
RING = ['6a1a12', '86251a', 'a8321c', '8e2818', 'b8401f', 'd65a26', 'b8451f', 'e07a30', 'f0a040', 'f8cf80', 'fbe6b8']
for x in range(16):
    for y in range(16):
        d = math.hypot((x - 7.5) * 0.95, y + 0.5); im.putpixel((x, y), h(RING[min(len(RING) - 1, int(d + rr.random() * 0.7))]))
save(im, 'block/lingzhi_top')
for x in range(16):
    for y in range(16): im.putpixel((x, y), h(['f0a040', 'fbe6b8', 'd8b888'][min(2, y)] if rr.random() > .15 else 'e8b868'))
save(im, 'block/lingzhi_side')
for x in range(16):
    for y in range(16): im.putpixel((x, y), h(rr.choice(['e8d4a8', 'dcc494', 'e8d4a8', 'c8ac78'])))
save(im, 'block/lingzhi_bottom')

# ---- Hoa tiêu: bụi gai lá kép, chùm quả đỏ ----
HL = {'0': '3d5a1e', '1': '55782a', '2': '729a38', '3': '9cc254'}
def bush(branches, leaves, berries=(), ripe=True):
    im = Image.new('RGBA', (16, 16))
    for x0, y0, x1, y1 in branches:
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for k in range(n + 1): clip(im, round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n), '6b4a2c' if k % 3 else '93683e')
    im = blobs(im, leaves, stamp(['.32.', '3221', '.210'], HL, clip))
    return blobs(im, berries, stamp(['.hr', 'hrd', 'rdr', '.r.'], {'h': 'ff9a78', 'r': 'e23a2c', 'd': 'a01c1c'} if ripe else {'h': 'e4ec9c', 'r': 'bfd066', 'd': '8fa23e'}, clip))
save(bush([(8, 15, 8, 10)], [(4, 10), (8, 9), (6, 7)]), 'block/sichuan_pepper_stage0')
save(bush([(8, 15, 7, 7), (8, 12, 12, 8), (7, 12, 3, 9)], [(1, 7), (4, 9), (10, 6), (9, 10), (5, 4), (7, 7), (2, 11), (12, 9)]), 'block/sichuan_pepper_stage1')
B2 = [(8, 15, 7, 3), (8, 11, 13, 5), (7, 11, 2, 5), (8, 14, 13, 11), (7, 14, 2, 11)]
F2 = [(0, 3), (3, 6), (11, 3), (9, 7), (5, 1), (7, 4), (0, 9), (12, 8), (4, 10), (9, 11), (2, 0), (9, 0), (12, 12), (0, 12), (5, 7)]
save(bush(B2, F2, [(3, 4), (10, 5), (7, 9), (13, 10), (1, 8)], ripe=False), 'block/sichuan_pepper_stage2')
save(bush(B2, F2, [(3, 4), (10, 4), (6, 8), (12, 9), (1, 8), (8, 1), (9, 11), (4, 12)]), 'block/sichuan_pepper_stage3')

# ---- Vật phẩm ----
PG = {'o': '8a1546', 'd': 'c41f62', 'm': 'f03c7e', 'l': 'ff7aa8', 'w': 'ffe0ea', 'y': 'ffd24a', 'e': 'd9942a'}
save(art(['.....y..y..y....', '.....yy.y.yy....', '......yyyye.....', '.....oemme......', '...oommmmmoo....', '..ollmmmmmmdo...', '..lwwlmmmmmddo..', '.olwllmmmmmmdo..', '.ollmmmmmmmmddo.', '.olmmmmmmmmmddo.', '.ommmmmmmmmdddo.', '..ommmmmmmmddo..', '..odmmmmmmdddo..', '...odddmdddoo...', '....ooddddo.....', '......oooo......'], PG), 'item/pomegranate')
save(blobs(Image.new('RGBA', (16, 16)), [(3, 2), (9, 1), (6, 5), (12, 5), (1, 7), (9, 8), (4, 10), (12, 11), (8, 12)], stamp(['.lm.', 'lwmd', 'mmdo', '.do.'], PG, clip)), 'item/pomegranate_seeds')
save(liquid('item/orange_juice', ['a3124e', 'd12464', 'f0467f', 'ff8fb0'], orange), 'item/pomegranate_juice')
save(liquid('item/strawberry_jam', ['8a1040', 'b81a58', 'e03c7a'], red), 'item/pomegranate_jam')
save(bowl(['f3dfe2', 'fbeff0', 'fff8f6'], 21, [(11, 'e8306e'), (4, 'ff7aa8')]), 'item/pomegranate_che')
save(bowl(['2f7030', '4f9a3c', '7cc058', 'a8d880'], 22, [(9, 'e8306e'), (4, 'e8472e'), (3, 'fff0d8')]), 'item/pomegranate_salad')
save(bowl(['7a1f28', 'a83238', 'cf5450', 'e98a72'], 23, [(8, 'f03c7e'), (4, 'f6dcb4'), (3, '4f9a3c')]), 'item/pomegranate_glazed_pork')
LZ = {'k': '4a100c', 'd': '86251a', 'm': 'b8401f', 'r': '96301c', 'l': 'e07a30', 'y': 'f8cf80', 'c': 'fbe6b8', 's': '5e2416', 't': '8a3a22', 'w': 'ffb878'}
lz = ['................', '....kkkkkk......', '..kkdmmmmdkk....', '.kdmwwllmmrdk...', '.kmwwlrrrllmdk..', 'kdmwlrmmmrrlmk..', 'kmmlrmllllmrlyk.', 'klmrmllllllmlyk.', 'kylmlllyylllyck.', '.kcylyycccyyck..', '..kcccckkkcck...', '...kkkstk.kk....', '......stk.......', '......kstk......', '.......kstk.....', '........kkk.....']
save(art(lz, LZ), 'item/lingzhi')
save(ramp(art(lz, LZ), ['2e1812', '4a2a1c', '6b4028', '8c5c3a', 'b08a5e', 'd2b88a']), 'item/dried_lingzhi')
save(liquid('item/orange_juice', ['5e2210', '84341a', 'a84e26', 'c8743e'], orange), 'item/lingzhi_tea')
save(bowl(['7a4a1c', '9c6428', 'c08a42', 'dcb06a'], 24, [(6, 'f6e3c0'), (5, 'a8321c'), (4, '3e2417'), (2, 'e23a2c')]), 'item/lingzhi_chicken_soup')
im = blobs(Image.new('RGBA', (16, 16)), [(2, 1), (9, 2), (5, 5), (12, 6), (1, 8), (8, 8), (4, 11), (11, 11)], stamp(['.hr.', 'hrkd', 'rkkd', '.dd.'], {'h': 'f59a7a', 'r': 'd0402e', 'k': '2a1210', 'd': '8e1f1c'}, clip))
for x, y in ((6, 3), (7, 2), (11, 9), (12, 10), (5, 9), (4, 10)): im.putpixel((x, y), h('7a5a30'))
save(im, 'item/sichuan_peppercorns')
save(bowl(['b5401c', 'e0b060', 'f2d088', 'f8e2a8'], 26, [(8, '7a3a1e'), (6, '63ad4c'), (4, 'd0301c')]), 'item/dan_dan_noodles')
save(bowl(['8a2414', 'b8401c', 'dc7430', 'f0a452'], 27, [(9, 'd8201c'), (4, '63ad4c'), (4, '4a1512')]), 'item/sichuan_chicken')
save(bowl(['8e1410', 'b8201a', 'd8382a', 'f06a40'], 28, [(5, '4a1512'), (5, 'f0c8b0'), (4, '63ad4c'), (3, 'a87850')]), 'item/sichuan_hotpot')
sk = ['............kk..', '...........kbk..', '..........kbk...', '.......ooobk....', '......ohmmo.....', '......omrdo.....', '.....wwdro......', '....wvvwo.......', '...oowwo........', '..ohmmo.........', '..omrdo.........', '..odro..........', '..boo...........', '.kbk............', 'kbk.............', 'kk..............']
SK = {'k': '4a3018', 'b': '9c7440', 'w': 'e6d2ea', 'v': 'b88cc4'}
save(art(sk, {**SK, 'o': 'a84a50', 'h': 'ffc0b8', 'm': 'f09a94', 'r': 'c0281e', 'd': 'd8706e'}), 'item/raw_sichuan_skewer')
save(art(sk, {**SK, 'w': 'e8b878', 'v': 'c08040', 'o': '4e2412', 'h': 'e09a58', 'm': 'b0683a', 'r': 'd8301e', 'd': '84441f'}), 'item/sichuan_skewer')
