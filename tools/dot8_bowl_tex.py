"""Texture đợt 8: muối, tô trộn, hoa quả lắc, chanh vàng và bơ treo."""
from dot6_hanging_tex import *
rr = random.Random(8); im = Image.new('RGBA', (16, 16))
WOOD = ['6b4526', '7d5230', '8e6038', '9c6c42', 'ab7a4e']
for y in range(16):
    base = rr.choice([1, 2, 2, 3])
    for x in range(16): im.putpixel((x, y), h(WOOD[max(0, min(4, base + rr.choice([0, 0, 0, 1, -1])))]))
for x in range(16): im.putpixel((x, 9), h('c0905e' if x % 5 else 'ab7a4e')); im.putpixel((x, 13), h('5a381e'))
save(im, 'block/mixing_bowl')
for s, spots in (('none', ()), ('pepper', ('2c2420', '4a3e36', 'f4f0e6')), ('chili', ('c8281a', 'e8482c', 'f8e4d4'))):
    im = Image.new('RGBA', (16, 16)); rr = random.Random(3)
    for x in range(16):
        for y in range(16): im.putpixel((x, y), h(rr.choice(['a8d06a', 'bcdc84', 'd2e8a0', 'd2e8a0', 'eef6cc', '8cbc50'])))
    if spots:
        for _ in range(48): im.putpixel((rr.randrange(16), rr.randrange(16)), h(rr.choice(spots)))
    save(im, f'block/mixing_bowl_fruit_{s}')
def heap(a, b, c, d):
    rr = random.Random(5); im = Image.new('RGBA', (16, 16)); rows = {4: (7, 9), 5: (6, 10), 6: (5, 11), 7: (4, 12), 8: (3, 13), 9: (2, 14), 10: (2, 14), 11: (3, 13)}
    for y, (x0, x1) in rows.items():
        for x in range(x0, x1):
            edge = x in (x0, x1 - 1) or y == 11
            im.putpixel((x, y), h(d if edge else rr.choice([a, a, a, b, b, c])))
    return im
save(heap('f4f0e6', '3a302a', '6a5c50', 'b8ae9c'), 'item/pepper_salt'); save(heap('f8e0d0', 'd8361e', 'a8241a', 'c08a74'), 'item/chili_salt')
save(bowl(['8cbc50', 'a8d06a', 'd2e8a0', 'eef6cc'], 41, [(9, '2c2420'), (5, 'f8f4ea')]), 'item/pepper_shaken_fruit')
save(bowl(['8cbc50', 'a8d06a', 'd2e8a0', 'eef6cc'], 42, [(10, 'd8361e'), (4, 'f8e0d0')]), 'item/chili_shaken_fruit')
CU = {'lemon': ('fbfaf2', 'f0c848', ['b8860c', 'dcae18', 'f4cf34', 'fbe468', 'fff6c0'], 5, 6, '6b9a38'), 'avocado': ('f4ecc0', 'd8b850', ['1e2414', '2e381c', '3e4a26', '525f34', '7a8850'], 6, 5, '6b4a2a')}
for i, (n, (petal, center, pal, wd, hd, cap)) in enumerate(CU.items()):
    save(sheet(GREEN, 3, 3, petal, center, seed=60 + i), f'block/hanging_{n}_stage0'); save(sheet(GREEN, 4, 4, seed=70 + i), f'block/hanging_{n}_stage1'); save(sheet(pal, wd, hd, seed=80 + i, cap=cap), f'block/hanging_{n}_stage2')
rr = random.Random(12); im = Image.new('RGBA', (16, 16))   # thìa gỗ sáng hơn tô cho dễ thấy
for x in range(16):
    for y in range(16): im.putpixel((x, y), h(rr.choice(['d8b27a', 'cfa66c', 'e2c08a', 'c79c62'])))
for x in range(16): im.putpixel((x, 0), h('eacb98'))
save(im, 'block/mixing_bowl_spoon')
