import os
exec(open(os.path.join(os.path.dirname(__file__),'tex.py')).read())

def pineapple_fruit(im, cx, top, h=5, w=4):
    # quả dứa: thân vàng cam có mắt dứa, ngọn xanh
    for y in range(top, top+h):
        for x in range(cx-w//2, cx-w//2+w):
            edge = x in (cx-w//2, cx-w//2+w-1) or y in (top, top+h-1)
            c = PINEFRUIT[1] if edge else (PINEFRUIT[3] if (x+y)%2==0 else PINEFRUIT[2])
            put(im,[(x,y)],c)
    put(im,[(cx-1,top-1),(cx,top-1),(cx-1,top-2),(cx,top-3)],PINELEAF[3])
    put(im,[(cx-2,top-2),(cx+1,top-2)],PINELEAF[2])

def berries(im, pts, palette=STRAWB, seed=True):
    for x,y in pts:
        put(im,[(x,y),(x+1,y)],palette[2]); put(im,[(x,y+1),(x+1,y+1)],palette[1])
        put(im,[(x,y)],palette[4] if seed else palette[3])

# ---- giai đoạn cây ----
def stages(name, srcs, palette, extra=None, mask=GREEN):
    for i,s in enumerate(srcs):
        im=recolor(load(s), mask, palette)
        if extra and i==3: extra(im)
        save(im, f'block/{name}_stage{i}')

stages('kale', ['block/cabbages_stage1','block/cabbages_stage3','block/cabbages_stage5','block/cabbages_stage7'], KALE)
stages('strawberry', ['block/cabbages_stage1','block/cabbages_stage3','block/cabbages_stage5','block/cabbages_stage5'], STRAWLEAF,
       extra=lambda im: berries(im, [(3,12),(11,11),(7,13),(5,10)]))
stages('pineapple', ['block/onions_stage0','block/onions_stage1','block/onions_stage2','block/onions_stage3'], PINELEAF,
       extra=lambda im: pineapple_fruit(im, 8, 9, 6, 4),
       mask=lambda c,x,y: c[3]>0)
stages('cassava', ['block/budding_tomatoes_stage0','block/budding_tomatoes_stage1','block/budding_tomatoes_stage2','block/budding_tomatoes_stage3'], CASSLEAF)
stages('water_spinach', ['block/rice_stage0','block/rice_stage1','block/rice_stage2','block/rice_stage3'], SPINACH,
       mask=lambda c,x,y: c[3]>0)
stages('taro', ['block/cabbages_stage0','block/cabbages_stage2','block/cabbages_stage4','block/cabbages_stage6'], TAROLEAF)
def pods(im):
    for x,y in [(4,7),(10,6),(7,9),(12,10),(3,11)]:
        put(im,[(x,y),(x,y+1),(x,y+2)],MUNG[0]); put(im,[(x,y+1)],MUNG[2])
stages('mung_bean', ['block/budding_tomatoes_stage0','block/budding_tomatoes_stage1','block/budding_tomatoes_stage2','block/budding_tomatoes_stage3'], MUNGLEAF, extra=pods)

# ---- chuối (vẽ tay) ----
TRUNK=pal('#3c4a1c','#55652a','#6f7e38','#8a9748')
def leaf(im, x0, y0, dx, dy, n, palette=BANLEAF):
    x,y=x0,y0
    for i in range(n):
        put(im,[(round(x),round(y))],palette[2]); put(im,[(round(x),round(y)+1)],palette[1])
        if i%2==0: put(im,[(round(x),round(y)-1)],palette[3])
        x+=dx; y+=dy
def stalk(stage):
    im=blank()
    h=[4,8,13,16][stage]
    for y in range(16-h,16):
        put(im,[(7,y)],TRUNK[1]); put(im,[(8,y)],TRUNK[2])
        if stage>=2: put(im,[(6,y)],TRUNK[0]); put(im,[(9,y)],TRUNK[3] if y%3 else TRUNK[1])
    top=16-h
    n=[3,4,6,7][stage]
    leaf(im,7,top+1,-1,-0.35,n); leaf(im,8,top+1,1,-0.35,n)
    if stage>=1: leaf(im,7,top+4,-1,0.2,n-1); leaf(im,8,top+3,1,0.25,n-1)
    return im
def canopy(stage):
    im=blank()
    for y in range(8,16): put(im,[(7,y)],TRUNK[1]); put(im,[(8,y)],TRUNK[2])
    leaf(im,7,7,-1,-0.6,8); leaf(im,8,7,1,-0.6,8); leaf(im,7,9,-1,-0.1,8); leaf(im,8,8,1,-0.05,8)
    leaf(im,7,5,-0.4,-1,5); leaf(im,8,5,0.4,-1,5)
    if stage>=1:   # hoa chuối tím
        put(im,[(9,11),(9,12)],hexc('#6b2a4f')); put(im,[(9,13)],hexc('#8e3a66'))
    if stage>=2:
        palb = BANANA if stage==3 else pal('#2f5a1a','#447a22','#5f9a2e','#7dbb45','#9fd56a')
        for y in range(9,14):
            for x in (10,11,12):
                if (x+y)%2==0: put(im,[(x,y)],palb[2]); put(im,[(x,y+1)],palb[1])
        put(im,[(10,8),(11,8)],TRUNK[1])
    return im
for s in range(4):
    save(stalk(s), f'block/banana_stalk_stage{s}'); save(canopy(s), f'block/banana_canopy_stage{s}')

# ---- cây dại ----
save(recolor(load('block/wild_cabbages'), GREEN, KALE), 'block/wild_kale')
im=recolor(load('block/wild_tomatoes'), GREEN, STRAWLEAF); im=recolor(im, RED, STRAWB); save(im,'block/wild_strawberries')
im=recolor(load('block/sandy_shrub'), lambda c,x,y:c[3]>0, PINELEAF); pineapple_fruit(im,8,10,5,4); save(im,'block/wild_pineapple')
im=recolor(load('block/wild_carrots'), GREEN, CASSLEAF); save(im,'block/wild_cassava')
im=recolor(load('block/wild_beetroots'), GREEN, TAROLEAF); im=recolor(im, RED, pal('#3a1f33','#55304a','#744463','#93607f')); save(im,'block/wild_taro')
im=recolor(load('block/wild_onions'), GREEN, SPINACH); im=recolor(im, hue_in(250,320,0.15), pal('#9c7a9a','#c9a4c4','#e8cfe3','#fbf1f8')); save(im,'block/wild_water_spinach')
im=recolor(load('block/wild_carrots'), GREEN, MUNGLEAF); im=recolor(im, lambda c,x,y: hsv(c)[1]<0.2 and hsv(c)[2]>0.6, pal('#b8a23a','#d8c24c','#efe06a')); save(im,'block/wild_mung_beans')
im=canopy(0); im2=blank(); im2.paste(im.resize((16,16)),(0,0)); save(im2,'block/wild_banana')

# ---- thùng ----
cab_s,cab_t=load('block/cabbage_crate_side'),load('block/cabbage_crate_top')
def diffmask(ref):
    rp=ref.load()
    return lambda c,x,y: c[:3]!=rp[x,y][:3]
def crate(name, src, palette, dots=None):
    for face in ('side','top'):
        s=load(f'block/{src}_crate_{face}')
        ref = load(f'block/tomato_crate_{face}') if src=='cabbage' else load(f'block/cabbage_crate_{face}')
        im=recolor(s, diffmask(ref), palette)
        if dots:
            px=im.load(); m=diffmask(ref)
            for y in range(16):
                for x in range(16):
                    if m(s.load()[x,y],x,y) and random.random()<0.16: px[x,y]=dots
        save(im, f'block/{name}_crate_{face}')
crate('kale','cabbage',KALE)
crate('strawberry','tomato',STRAWB, dots=hexc('#f3e08a'))
crate('pineapple','onion',PINEFRUIT, dots=hexc('#5f9670'))
crate('cassava','carrot',CASSROOT)
crate('taro','onion',TAROROOT)
crate('banana','carrot',BANANA)
im=recolor(load('block/rice_bag_top'), lambda c,x,y: hsv(c)[1]<0.18 and hsv(c)[2]>0.7, MUNG); save(im,'block/mung_bean_bag_top')
print('blocks ok')
