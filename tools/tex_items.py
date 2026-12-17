import os
exec(open(os.path.join(os.path.dirname(__file__),'tex.py')).read())
ALL=lambda c,x,y: c[3]>0
def item(src): return load('item/'+src)
def outline(im, col=(40,25,15,255)):
    px=im.load(); add=[]
    for y in range(16):
        for x in range(16):
            if px[x,y][3]==0 and any(0<=x+dx<16 and 0<=y+dy<16 and px[x+dx,y+dy][3]>0 and px[x+dx,y+dy][:3]!=col[:3] for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))):
                add.append((x,y))
    for p in add: px[p]=col
    return im

# dứa
im=blank()
for y in range(6,15):
    w={6:2,7:3,8:3,9:3,10:3,11:3,12:3,13:2,14:1}[y]
    for x in range(8-w,8+w):
        c=PINEFRUIT[3] if (x+y)%2==0 else PINEFRUIT[2]
        if x in (8-w,8+w-1): c=PINEFRUIT[1]
        put(im,[(x,y)],c)
    if y%2==0: put(im,[(8-w+1,y)],PINEFRUIT[4])
for pts,c in [([(7,5),(8,5),(7,4),(8,3),(8,2)],PINELEAF[3]),([(6,4),(5,3),(4,2)],PINELEAF[2]),([(9,4),(10,3),(11,2)],PINELEAF[2]),([(7,3),(7,2),(6,1)],PINELEAF[4]),([(9,5)],PINELEAF[1])]:
    put(im,pts,c)
save(outline(im),'item/pineapple')
save(recolor(item('pumpkin_slice'),ALL,PINEFLESH),'item/pineapple_slice')
im=blank()
for pts,c in [([(7,13),(8,13),(7,12),(8,12)],PINEFRUIT[2]),([(7,11),(8,11),(7,10),(8,9),(8,8),(8,7)],PINELEAF[3]),([(6,10),(5,9),(4,8),(3,7)],PINELEAF[2]),([(9,10),(10,9),(11,8),(12,7)],PINELEAF[2]),([(7,9),(6,8),(6,7),(5,6)],PINELEAF[4]),([(9,8),(10,7),(10,6),(11,5)],PINELEAF[4]),([(8,6),(8,5),(7,4)],PINELEAF[3])]:
    put(im,pts,c)
save(outline(im),'item/pineapple_crown')
# sắn
im=blank()
for i in range(11):
    x,y=2+i,13-i
    offs=[(0,0)] if i in (0,10) else ([(0,0),(1,0),(0,1)] if i in (1,9) else [(0,0),(1,0),(0,1),(1,1),(-1,0),(0,-1)])
    for dx,dy in offs:
        put(im,[(x+dx,y+dy)],CASSROOT[3] if dx+dy<0 else (CASSROOT[1] if dx+dy>1 else CASSROOT[2]))
for i in (3,6,8): put(im,[(3+i,13-i),(2+i,14-i)],CASSROOT[0])
put(im,[(2,13),(3,13),(2,12)],CASSFLESH[3]); put(im,[(2,14)],CASSFLESH[1]); put(im,[(13,2),(14,1)],CASSROOT[0])
save(outline(im),'item/cassava')
save(recolor(item('cabbage_leaf'),GREEN,KALE),'item/kale')
save(recolor(item('cabbage_seeds'),ALL,pal('#1f2a16','#33432a','#4c5f3e','#6c7f58')),'item/kale_seeds')
im=recolor(item('tomato'),RED,STRAWB)
for p in [(5,9),(8,8),(10,10),(6,12),(9,12),(7,10),(11,8)]:
    if im.load()[p][3]>0: put(im,[p],hexc('#f6e38c'))
save(im,'item/strawberry')
save(recolor(item('tomato_seeds'),ALL,pal('#7a4a1e','#a8702a','#d8a33e','#f0cc62')),'item/strawberry_seeds')
# chuối
im=blank()
curve=[(3,5),(3,6),(3,7),(4,8),(4,9),(5,10),(6,11),(7,12),(8,12),(9,13),(10,13),(11,13),(12,12)]
for x,y in curve:
    put(im,[(x,y)],BANANA[3]); put(im,[(x+1,y-1)],BANANA[2]); put(im,[(x+1,y)],BANANA[2])
for x,y in [(4,6),(5,8),(6,9),(7,10),(9,11),(11,12)]: put(im,[(x,y)],BANANA[1])
put(im,[(3,4),(3,3)],hexc('#4d6a1e')); put(im,[(13,12),(13,11)],hexc('#3a2a12'))
save(outline(im),'item/banana')
im=blank()
for y in range(9,14): put(im,[(7,y)],hexc('#55652a')); put(im,[(8,y)],hexc('#6f7e38'))
put(im,[(6,14),(7,14),(8,14),(9,14)],hexc('#5a3a1f'))
for pts in ([(6,8),(5,7),(4,6),(3,6)],[(9,8),(10,7),(11,6),(12,6)],[(7,8),(7,7),(6,6),(6,5),(5,4)],[(8,8),(8,7),(9,6),(9,5),(10,4)],[(7,6),(8,5),(8,4),(8,3)]):
    put(im,pts,BANLEAF[3]); put(im,[(x,y+1) for x,y in pts[1:]],BANLEAF[1])
save(outline(im),'item/banana_shoot')
save(recolor(item('rice_panicle'),ALL,SPINACH),'item/water_spinach')
save(recolor(item('cabbage_seeds'),ALL,pal('#2a1e14','#3e2d1e','#58422c','#76593c')),'item/water_spinach_seeds')
im=recolor(item('onion'),notm(GREEN),pal('#4a3240','#6a4f5c','#8a6e7a','#a88f98','#c7b2b9'))
for y in (9,12): 
    for x in range(16):
        if im.load()[x,y][3]>0 and not GREEN(im.load()[x,y],x,y): put(im,[(x,y)],hexc('#5a4050'))
save(im,'item/taro')
save(recolor(item('tomato_seeds'),ALL,MUNG),'item/mung_beans')

# món ăn
save(recolor(item('cooked_cod_slice'),ALL,CASSFLESH),'item/boiled_cassava')
save(recolor(item('pumpkin_pie_slice'),ALL,pal('#6a3d12','#9a5d1c','#c9852c','#e2ad46','#f0d27c')),'item/cassava_cake')
im=recolor(item('cabbage_leaf'),GREEN,pal('#1a2a14','#2a4020','#3e5a2c','#5a6e34'))
for p in [(6,6),(9,9),(5,10),(10,5)]:
    if im.load()[p][3]>0: put(im,[p],hexc('#7a5a2a'))
save(im,'item/kale_chips')
save(recolor(item('wheat_dough'),ALL,MUNGFLESH),'item/mung_bean_cake')
save(recolor(item('cooked_cod_slice'),ALL,pal('#6a3a10','#9c5c1a','#cf8a2a','#e9b244','#f6d97a')),'item/fried_banana')
def liquid(src, palette, m):
    return recolor(item(src), m, palette)
save(liquid('milk_bottle', STRAWB, lambda c,x,y: hsv(c)[1]<0.25 and hsv(c)[2]>0.75 and y>=7),'item/strawberry_jam')
save(liquid('melon_juice', pal('#b84a6a','#d8668a','#ec8aa8','#f6aec4','#fdd4e0'), RED),'item/fruit_smoothie')
save(liquid('apple_cider', PINEFLESH, hue_in(15,50,0.45)),'item/pineapple_juice')
save(recolor(item('mixed_salad'),GREEN,KALE),'item/kale_salad')
im=recolor(item('mixed_salad'),GREEN,SPINACH); im=recolor(im,RED,pal('#c9bfa6','#e6dcc4','#f7f1e2')); save(im,'item/stir_fried_water_spinach')
save(recolor(item('pumpkin_soup'),hue_in(15,50,0.5),pal('#5a3f62','#7c5a86','#9d7aa6','#bea0c4','#dcc6e0')),'item/taro_soup')
im=item('cooked_rice'); px=im.load()
for y in range(16):
    for x in range(16):
        c=px[x,y]
        if c[3]>0 and hsv(c)[1]<0.15 and hsv(c)[2]>0.75 and random.random()<0.35: px[x,y]=hexc('#e7cf55')
save(im,'item/sticky_rice_with_mung_beans')
save(recolor(item('fried_rice'),andm(hue_in(15,50,0.5),lambda c,x,y:y<=8),PINEFLESH),'item/pineapple_fried_rice')
TOP=lambda c,x,y: y<=8 and c[3]>0
im=recolor(item('onion_soup'),TOP,pal('#c9b48a','#e2d2ae','#f2e8d2','#fbf6ea'))
for p in [(6,6),(8,5),(10,7),(7,8)]:
    if im.load()[p][3]>0: put(im,[p],BANANA[3])
save(im,'item/banana_che')
im=recolor(item('onion_soup'),TOP,pal('#9c8a2a','#c3b03a','#ddca52','#ecdc79'))
save(im,'item/mung_bean_che')

# biểu tượng mod
icon=Image.open(OUT+'item/pineapple.png').resize((128,128),Image.NEAREST)
os.makedirs('/tmp/fd/gardendelight/src/main/resources/assets/gardendelight',exist_ok=True)
icon.save('/tmp/fd/gardendelight/src/main/resources/assets/gardendelight/icon.png')
print('items ok')
