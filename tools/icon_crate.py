import random
from PIL import Image
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
WOODS={
 'oak':   dict(hi='#d2ad6c',mid='#b8925a',lo='#9a7644',seam='#6f5230',strap='#6b4a2b',strap_hi='#8a6339',strap_lo='#4a311b'),
 'jungle':dict(hi='#c99a6e',mid='#ae7f57',lo='#926544',seam='#664430',strap='#5e3d27',strap_hi='#7d5435',strap_lo='#3e2718'),
 'cherry':dict(hi='#f1c3bd',mid='#e0a6a2',lo='#c78887',seam='#8f5a5e',strap='#6e3440',strap_hi='#8d4652',strap_lo='#4c2130'),
 'purpur':dict(hi='#c99ec9',mid='#ad81ad',lo='#946894',seam='#664866',strap='#d8d4a0',strap_hi='#ece9bd',strap_lo='#a9a46f'),
 'oak_iron':dict(hi='#d2ad6c',mid='#b8925a',lo='#9a7644',seam='#6f5230',strap='#8c8c8c',strap_hi='#bdbdbd',strap_lo='#5a5a5a'),
}
def crate(wood, seed=3):
    w={k:hexc(v) for k,v in WOODS[wood].items()}
    rnd=random.Random(seed)
    im=Image.new('RGBA',(40,40),(0,0,0,0)); px=im.load()
    planks=[(6,11),(12,17),(18,22),(23,27),(28,32)]   # (đầu, cuối) mỗi tấm ván
    for (a,b) in planks:
        l=2+rnd.choice([0,0,1,-1]); r=37+rnd.choice([0,0,1,-1])
        for y in range(a,b+1):
            for x in range(l,r+1):
                if y==b: c=w['seam']
                elif y==a: c=w['hi']
                else: c=w['mid'] if (x*7+y*13+rnd.randint(0,3))%9 else w['lo']
                px[x,y]=c
            # mép ván tối
            px[l,y]=w['lo']; px[r,y]=w['lo']
        # vân gỗ
        for _ in range(4):
            y=rnd.randint(a+1,b-1); x0=rnd.randint(l+2,r-8)
            for x in range(x0,x0+rnd.randint(3,7)): px[x,y]=w['lo']
    for sx in (6,31):   # hai nẹp đứng
        for y in range(5,34):
            px[sx,y]=w['strap_lo']; px[sx+1,y]=w['strap']; px[sx+2,y]=w['strap_hi'] if y%5 else w['strap']
        px[sx+1,5]=w['strap_hi']; px[sx+1,33]=w['strap_lo']
    return im
def icon(wood, sprites, out, seed=3):
    im=crate(wood,seed)
    for spr,(x,y) in sprites:
        s=Image.open(spr).convert('RGBA').crop((0,0,16,16))
        im.alpha_composite(s,(x,y))
    im.resize((400,400),Image.NEAREST).save(out)
    return out
