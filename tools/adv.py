# Thành tựu Garden Delight: sinh data/gardendelight/advancement/*.json và trả về chuỗi dịch
import json, os
NS = 'gardendelight'
D = f'/tmp/fd/gardendelight/src/main/resources/data/{NS}/advancement/'
def g(x): return f'{NS}:{x}'
def inv(*items): return {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": list(items) if len(items) > 1 else items[0]}]}}
def inv_all(*items): return {"trigger": "minecraft:inventory_changed", "conditions": {"items": [{"items": i} for i in items]}}
def eat(item): return {"trigger": "minecraft:consume_item", "conditions": {"item": {"items": item}}}
def custom(name): return {"trigger": g(name)}
# id: (cha, biểu tượng, khung, tiêu chí {tên: điều kiện}, cần tất cả?, tên en, tên vi, mô tả en, mô tả vi)
PRODUCE = [g(x) for x in ['pineapple','cassava','kale','strawberry','banana','water_spinach','taro','mung_beans','coriander','green_onion','water_celery',
    'mustard_greens','perilla','vietnamese_coriander','mint','sesame_seeds','culantro','luffa','bottle_gourd','yardlong_beans','purple_sugarcane','tea_leaves',
    'lychee','longan','orange','tangerine','pomelo','jackfruit','dragon_fruit','lotus_flower']]
A = {
 'root': (None, 'pineapple', 'task', {"produce": inv(*PRODUCE)}, False,
          'Garden Delight', 'Vườn nhà', 'Harvest your first crop from the garden', 'Thu hoạch nông sản đầu tiên của vườn nhà'),
 # ruộng vườn
 'planted_five': ('root', 'kale_seeds', 'task', {"c": custom('planted_five')}, False,
          'Muddy Hands', 'Tay lấm chân bùn', 'Plant 5 different kinds of garden crops', 'Trồng 5 loại cây khác nhau'),
 'herb_harvest': ('planted_five', 'mint', 'task', {"c": custom('herb_harvest')}, False,
          'Cut and Come Again', 'Rau nào sâu nấy', 'Pick herbs or tea without uprooting the plant', 'Hái rau thơm hoặc búp chè mà không nhổ gốc'),
 'spinach_spread': ('planted_five', 'water_spinach', 'task', {"c": custom('spinach_spread')}, False,
          'Creeping Along', 'Bò lan', 'Watch water spinach spread to a neighbouring plot', 'Thấy rau muống tự lan sang ô đất bên cạnh'),
 'vine_climb': ('planted_five', 'bamboo_trellis', 'task', {"c": custom('vine_climb')}, False,
          'Up the Trellis', 'Lên giàn', 'Watch a vine climb up a bamboo trellis', 'Thấy dây leo vươn lên giàn tre'),
 'sugarcane': ('vine_climb', 'purple_sugarcane', 'task', {"c": inv(g('purple_sugarcane'))}, False,
          'Sweet as Cane', 'Mía ngọt', 'Harvest purple sugarcane', 'Thu hoạch mía tím'),
 # cây ăn quả, sen
 'plant_sapling': ('root', 'orange_sapling', 'task', {"c": {"trigger": "minecraft:placed_block", "conditions": {"location": {"type": "minecraft:match_block",
          "blocks": [g(f'{k}_sapling') for k in ['lychee','longan','orange','tangerine','pomelo','jackfruit']]}}}}, False,
          'Plant a Tree', 'Trồng cây gây rừng', 'Plant a fruit tree sapling', 'Trồng một cây non ăn quả'),
 'leaf_fruit': ('plant_sapling', 'lychee', 'task', {"c": custom('leaf_fruit')}, False,
          'Remember Who Planted the Tree', 'Ăn quả nhớ kẻ trồng cây', 'Pick ripe fruit straight from the leaves', 'Hái quả chín ngay trên cành lá'),
 'big_fruit': ('leaf_fruit', 'jackfruit', 'task', {"c": inv(g('pomelo'), g('jackfruit'))}, False,
          'Heavy Harvest', 'Quả to', 'Pick a pomelo or a jackfruit', 'Hái được quả bưởi hoặc quả mít'),
 'all_fruits': ('big_fruit', 'pomelo', 'challenge', {"c": inv_all(*[g(x) for x in ['lychee','longan','orange','tangerine','pomelo','jackfruit','banana','pineapple','dragon_fruit']])}, False,
          'Five-Fruit Tray', 'Đủ mâm ngũ quả', 'Have lychee, longan, orange, tangerine, pomelo, jackfruit, banana, pineapple and dragon fruit at once',
          'Có cùng lúc vải, nhãn, cam, quýt, bưởi, mít, chuối, dứa và thanh long'),
 'lotus_flower': ('root', 'lotus_flower', 'task', {"c": inv(g('lotus_flower'))}, False,
          'Unstained by the Mud', 'Gần bùn mà chẳng hôi tanh mùi bùn', 'Pick a lotus flower', 'Hái được hoa sen'),
 'lotus_root': ('lotus_flower', 'lotus_root', 'goal', {"c": custom('lotus_root')}, False,
          'Gift of Summer', 'Thức quà mùa hạ', 'Dig lotus roots out of the pond mud with a shovel', 'Dùng xẻng đào ngó sen dưới lớp bùn đáy ao'),
 # trà
 'withered_tea': ('root', 'withered_tea_leaves', 'task', {"c": inv(g('withered_tea_leaves'))}, False,
          'Sun-Withered', 'Phơi chè', 'Wither tea leaves on a drying tray', 'Phơi lá chè trên nia cho héo'),
 'roasted_tea': ('withered_tea', 'dried_green_tea', 'task', {"c": inv(g('dried_green_tea'), g('oolong_tea_leaves'))}, False,
          'Pan-Fired', 'Sao chè', 'Make dried green tea or oolong tea', 'Sao ra chè xanh khô hoặc chè ô long'),
 'tea_brewed': ('roasted_tea', 'teapot', 'task', {"c": custom('tea_brewed')}, False,
          'The Way of Tea', 'Trà đạo', 'Brew a pot of tea over a fire', 'Pha xong một ấm trà trên bếp'),
 'lotus_tea': ('roasted_tea', 'lotus_tea', 'task', {"c": inv(g('lotus_tea'))}, False,
          'Lotus-Scented', 'Hương sen', 'Scent green tea with a lotus flower', 'Ướp chè xanh với hoa sen'),
 'tea_tasting': ('tea_brewed', 'cup_of_lotus_tea', 'goal',
          {t: eat(g(f'cup_of_{t}_tea')) for t in ['green','oolong','black','lotus']}, True,
          'Tea Connoisseur', 'Thưởng trà', 'Drink a cup of green, oolong, black and lotus tea', 'Uống đủ chén trà xanh, trà ô long, hồng trà và trà sen'),
 # ẩm thực
 'beef_pho': ('root', 'beef_pho', 'task', {"c": eat(g('beef_pho'))}, False,
          'A Bowl of Pho', 'Bát phở', 'Eat a bowl of beef pho', 'Ăn một bát phở bò'),
 'canh_chua': ('root', 'canh_chua', 'task', {"c": eat(g('canh_chua'))}, False,
          'Sweet and Sour', 'Canh chua cá lóc', 'Eat Vietnamese sour soup', 'Ăn một bát canh chua'),
 'taste_ten': ('beef_pho', 'fresh_spring_rolls', 'goal', {"c": custom('taste_ten')}, False,
          'Taste of Home', 'Hương vị quê nhà', 'Eat 10 different Garden Delight dishes', 'Ăn 10 món khác nhau của Garden Delight'),
 'taste_all': ('taste_ten', 'lotus_leaf_rice', 'challenge', {"c": custom('taste_all')}, False,
          'Southern Feast', 'Nam thực', 'Eat every Garden Delight dish', 'Ăn hết mọi món của Garden Delight'),
}
def build():
    os.makedirs(D, exist_ok=True)
    for f in os.listdir(D): os.remove(D + f)
    en, vi = {}, {}
    for aid, (parent, icon, frame, crit, all_req, ten, tvi, den, dvi) in A.items():
        disp = {"icon": {"id": g(icon)}, "title": {"translate": f"advancements.{NS}.{aid}.title"},
                "description": {"translate": f"advancements.{NS}.{aid}.description"}, "frame": frame}
        if parent is None:
            disp.update({"background": "minecraft:block/rooted_dirt", "show_toast": False, "announce_to_chat": False})
        a = {"display": disp, "criteria": crit,
             "requirements": [[k] for k in crit] if all_req else [list(crit)]}
        if parent: a["parent"] = g(parent)
        if frame == 'challenge': a["rewards"] = {"experience": 100}
        json.dump(a, open(D + f'{aid}.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
        en[f"advancements.{NS}.{aid}.title"] = ten; en[f"advancements.{NS}.{aid}.description"] = den
        vi[f"advancements.{NS}.{aid}.title"] = tvi; vi[f"advancements.{NS}.{aid}.description"] = dvi
    return en, vi
if __name__ == '__main__': build(); print(len(A))
