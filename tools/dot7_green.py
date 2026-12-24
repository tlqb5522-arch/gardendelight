"""Đợt 7: quả hái lúc còn xanh, chấm muối và làm gỏi. Chạy SAU dot6_hanging.py."""
from gdgen import *

ITEMS = {'green_guava': ('Ổi xanh', 'Green Guava'), 'young_jackfruit': ('Mít non', 'Young Jackfruit'),
 'green_fruit_with_pepper_salt': ('Trái cây xanh chấm muối tiêu', 'Green Fruit with Pepper Salt'), 'green_fruit_with_chili_salt': ('Trái cây xanh chấm muối ớt', 'Green Fruit with Chili Salt'),
 'green_fruit_salad': ('Gỏi trái cây xanh', 'Green Fruit Salad'), 'young_jackfruit_salad': ('Gỏi mít non', 'Young Jackfruit Salad')}
for i in ITEMS: item(i)
# Phá quả đang xanh cũng rơi quả xanh
for fruit, green, lo, hi in (('guava', 'green_guava', 1, 2), ('jackfruit', 'young_jackfruit', 1, 1)):
    p = D + f'loot_table/blocks/hanging_{fruit}.json'; o = r(p); o['pools'] = [x for x in o['pools'] if G(green) not in json.dumps(x)]
    o['pools'].append({'condition': {'type': 'minecraft:match_block', 'blocks': G('hanging_' + fruit), 'state': {'age': '1'}},
      'entries': [{'type': 'minecraft:item', 'name': G(green), 'modifier': [{'type': 'minecraft:set_count', 'count': {'type': 'minecraft:uniform', 'min': lo, 'max': hi}}]}], 'rolls': 1}); w(p, o)

# Mod khác thêm quả xanh của mình vào thẻ green_fruits là dùng được ngay các món dưới
opt = lambda i: {'id': i, 'required': False}
GREEN, CHILI = '#gardendelight:green_fruits', '#gardendelight:chili'
w(D + 'tags/item/green_fruits.json', {'values': [G('green_guava')]})
w(D + 'tags/item/chili.json', {'values': [opt(i) for i in ('#c:foods/vegetables/chili_pepper', '#c:crops/chili_pepper', '#c:foods/chili_pepper', 'muffins_thaidelight:pepper', 'expandeddelight:chili_pepper', '#mynethersdelight:bullet_pepper', 'mynethersdelight:bullet_pepper')]})
craft('green_fruit_with_pepper_salt', GREEN, GREEN, 'black_pepper')
craft('green_fruit_with_chili_salt', GREEN, GREEN, CHILI)
craft('green_fruit_salad', GREEN, GREEN, '#c:foods/cooked_pork', 'vietnamese_coriander', BOWL)
craft('young_jackfruit_salad', 'young_jackfruit', '#c:foods/cooked_pork', 'sesame_seeds', 'vietnamese_coriander', BOWL)
tag(F + 'item/meals.json', G('green_fruit_salad'), G('young_jackfruit_salad')); tag(F + 'item/snacks.json', G('green_fruit_with_pepper_salt'), G('green_fruit_with_chili_salt'))
tag(C + 'foods/fruit.json', G('green_guava'))
lang_all(ITEMS, {}, {'tooltip.gardendelight.green_fruit': ('Hái bằng dao lúc quả còn xanh', 'Cut with a knife while still green')})
