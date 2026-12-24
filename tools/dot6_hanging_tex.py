"""Texture đợt 6: quả treo và quả hỏng. Mỗi ảnh 16x16 chia vùng: thân quả (0,0), mặt trên (7,0), mặt dưới (7,6), cánh hoa (0,10), đài (8,12), cuống (14,0)."""
from dot5_overworld_tex import *
import json
def sheet(pal, wd, hd, petal=None, center=None, crown=None, seed=1, cap=None):
    """pal: tối -> sáng, 5 màu."""
    im = Image.new('RGBA', (16, 16)); rr = random.Random(seed)
    def region(x0, y0, w0, h0, shade):
        for x in range(w0):
            for y in range(h0): im.putpixel((x0 + x, y0 + y), h(pal[max(0, min(4, round(shade(x, y, w0, h0) + rr.random() * 0.5 - 0.25)))]))
    region(0, 0, 7, 8, lambda *a: 2)
    region(0, 0, wd, hd, lambda x, y, a, b: 3.0 - 2.2 * y / max(1, b - 1) + (0.6 if x < a / 2 else -0.3))
    if wd >= 4: im.putpixel((1, 1), h(pal[4])); im.putpixel((2, 1), h(pal[4]))
    region(7, 0, 6, 6, lambda x, y, a, b: 3.2 - (0.8 if x in (0, a - 1) or y in (0, b - 1) else 0))
    region(7, 6, 6, 6, lambda x, y, a, b: 0.9 + (0.5 if 0 < x < a - 1 and 0 < y < b - 1 else 0))
    if cap:
        for x, y in ((wd // 2 - 1, 0), (wd // 2, 0), (wd // 2 - 1, 1), (wd // 2, 1)): im.putpixel((7 + x, wd // 2 - 1 + y), h(cap))
    for y in range(16):
        im.putpixel((14, y), h('6b5a2e' if y % 3 else '55702c'))
    if petal:
        for x in range(5):
            for y in range(5):
                im.putpixel((x, 10 + y), h(center if (x, y) == (2, 2) or (x + y) % 4 == 0 and 0 < x < 4 else petal))
    if crown:
        for x in range(5):
            for y in range(4): im.putpixel((8 + x, 12 + y), h(crown[(x + y) % 2] if y != 1 or x % 2 == 0 else crown[2]))
    return im
GREEN = ['3f6a24', '55862e', '6fa23c', '8dbd52', 'b4d880']
FR = {'longan': ('f3e6b0', 'c9a94e', ['4f3a1a', '6d5226', '8c6c34', 'ab8a4a', 'd0b070'], 3, 3, None, 'e0c890'),
      'tangerine': ('fbfaf2', 'f0c848', ['b3480c', 'd9620f', 'f27e1c', 'fb9c3c', 'ffc878'], 6, 5, None, '4d8a34'),
      'guava': ('f6f5ea', 'e8d98a', ['93a83a', 'aabf48', 'c3d458', 'dfe87c', 'f4f7c0'], 6, 5, None, '6b9a38'),
      'pomegranate': ('ff8a1e', 'ffd24a', ['a01850', 'c92468', 'f03c7e', 'ff6fa2', 'ffc0d8'], 6, 6, ('ffd24a', 'f2b02c', 'c97a1c'), 'ffd24a')}
for i, (n, (petal, center, pal, wd, hd, crown, cap)) in enumerate(FR.items()):
    green_ = GREEN if n != 'pomegranate' else ['b8501c', 'd87028', 'f0923c', 'ffb45c', 'ffdca0']
    save(sheet(green_, 3, 3, petal, center, seed=i), f'block/hanging_{n}_stage0')
    save(sheet(green_, 2 if n == 'longan' else 4, 2 if n == 'longan' else 4, None, None, crown, seed=10 + i), f'block/hanging_{n}_stage1')
    save(sheet(pal, wd, hd, None, None, crown, seed=20 + i, cap=cap), f'block/hanging_{n}_stage2')
RT = {'o': '2c1d14', 'd': '46301e', 'm': '6a4a2a', 'l': '8a6a3a', 'g': '5c6a34', 'f': 'a9b48a', 'w': 'd6dcc0', 's': '3a2a16', 'k': '1c120c'}
save(art(['................', '........ss......', '.......ss.......', '....ooosoooo....', '...olllmmmmdo...', '..ollmmmmmmmdo..', '..olmmwffmmmdo..', '.olmmwffffmmddo.', '.ommmffgffmkmdo.', '.ommmmfggmkkmdo.', '.odmkmmmmmmkddo.', '..odkkmmffmmdo..', '..oddkmmfgfddo..', '...oodddddddo...', '.....ooooooo....', '................'], RT), 'item/rotten_fruit')
