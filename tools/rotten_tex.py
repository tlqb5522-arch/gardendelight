"""Hình quả hỏng riêng cho từng loại quả: lấy dáng và chút màu của quả lành, ngả nâu, thêm vết thâm và mốc.
Dùng: python3 tools/rotten_tex.py <thư mục hình quả lành 16x16> ; ghi textures, models và items/rotten_fruit.json.
Hình nguồn: Garden Delight, Fruits Delight (LGPL-2.1), Cultural Delights; sầu riêng vẽ mới. Táo dùng hình rotten_fruit sẵn có."""
import colorsys, json, os, random, sys
from PIL import Image

SRC = sys.argv[1]
A = os.path.join(os.path.dirname(__file__), '..', 'src', 'main', 'resources', 'assets', 'gardendelight')
FRUITS = {'item.gardendelight.': ['pomelo', 'longan', 'tangerine', 'jackfruit', 'guava', 'pomegranate', 'starfruit'],
          'item.culturaldelights.': ['lemon', 'avocado'],
          'item.fruitsdelight.': ['pear', 'hawberry', 'lychee', 'persimmon', 'peach', 'orange', 'mangosteen', 'bayberry', 'kiwi', 'fig', 'mango'],
          'block.muffins_thaidelight.': ['durian']}
MOLD = [(176, 190, 158), (138, 154, 120), (104, 118, 90)]


def lum(c):
    return .3 * c[0] + .59 * c[1] + .11 * c[2]


def mix(a, b, k):
    return tuple(int(x * (1 - k) + y * k) for x, y in zip(a, b))


def durian():
    """Quả sầu riêng gai, cuống dày."""
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    p = im.load()
    for y in range(3, 16):
        for x in range(16):
            d = ((x - 7.5) / 6.6) ** 2 + ((y - 9) / 6.2) ** 2
            if d <= 1:
                spike = (x + y) % 3
                p[x, y] = ((190, 184, 78), (150, 146, 54), (108, 104, 36))[spike] + (255,)
                if d > .78:
                    p[x, y] = (66, 62, 24, 255)
                elif x < 6 and y < 8 and spike == 0:
                    p[x, y] = (222, 218, 120, 255)
    for x, y in ((0, 8), (15, 9), (2, 4), (13, 4), (1, 12), (14, 13)):
        p[x, y] = (66, 62, 24, 255)
    for x, y in ((7, 0), (8, 0), (7, 1), (8, 1), (7, 2), (8, 2)):
        p[x, y] = (104, 78, 44, 255) if x == 7 else (74, 54, 30, 255)
    return im


def rot(im, name):
    rnd = random.Random('rot-' + name)
    im = im.convert('RGBA')
    src = im.load()
    solid = {(x, y) for x in range(16) for y in range(16) if src[x, y][3] > 0}
    lums = sorted(lum(src[c]) for c in solid)
    lo, hi = lums[len(lums) // 20], lums[-1 - len(lums) // 20]
    edge = {c for c in solid if any((c[0] + dx, c[1] + dy) not in solid for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    inner = solid - edge
    out = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    o = out.load()
    for c in solid:
        t = max(0, min(1, (lum(src[c]) - lo) / max(1, hi - lo)))
        brown = mix((44, 28, 20), (150, 108, 66), t)
        h, s, v = colorsys.rgb_to_hsv(*(q / 255 for q in src[c][:3]))
        dull = tuple(int(q * 255) for q in colorsys.hsv_to_rgb(h, s * .8, v * .74))
        o[c] = mix(dull, brown, .56) + (255,)
        if c in edge:
            o[c] = mix(o[c][:3], (32, 20, 16), .4) + (255,)

    def blob(size, pool):
        if not pool:
            return []
        cells = [rnd.choice(sorted(pool))]
        while len(cells) < size:
            near = sorted({(x + dx, y + dy) for x, y in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} & pool - set(cells))
            if not near:
                break
            cells.append(rnd.choice(near))
        return cells

    body = {c for c in inner if c[1] > 3}
    n = len(solid)
    used = set()
    for _ in range(2 if n > 70 else 1):  # vết thâm lõm
        for c in blob(max(3, n // 24), body - used):
            o[c] = mix(o[c][:3], (30, 18, 16), .62) + (255,)
            used.add(c)
    for i in range(2 if n > 85 else 1):  # đốm mốc: giữa sáng, rìa tối
        cells = blob(max(4, n // (15 if i == 0 else 26)), body - used)
        for c in cells:
            around = sum((c[0] + dx, c[1] + dy) in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            o[c] = MOLD[0 if around >= 3 else 1 if around == 2 else 2] + (255,)
            used.add(c)
    return out


def dump(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf8', newline='\n') as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def main():
    cases = []
    for prefix, names in FRUITS.items():
        for name in names:
            im = durian() if name == 'durian' else Image.open(os.path.join(SRC, name + '.png'))
            os.makedirs(A + '/textures/item/rotten', exist_ok=True)
            rot(im, name).save(f'{A}/textures/item/rotten/{name}.png')
            dump(f'{A}/models/item/rotten/{name}.json', {'parent': 'minecraft:item/generated', 'textures': {'layer0': f'gardendelight:item/rotten/{name}'}})
            cases.append({'when': {'translate': 'item.gardendelight.rotten_fruit.of', 'with': [{'translate': prefix + name}]},
                          'model': {'type': 'minecraft:model', 'model': f'gardendelight:item/rotten/{name}'}})
    dump(A + '/items/rotten_fruit.json', {'model': {'type': 'minecraft:select', 'property': 'minecraft:component', 'component': 'minecraft:item_name',
         'cases': cases, 'fallback': {'type': 'minecraft:model', 'model': 'gardendelight:item/rotten_fruit'}}})


main()
