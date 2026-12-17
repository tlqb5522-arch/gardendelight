import colorsys, os, random
from PIL import Image
FD='/tmp/fd/fdrf263/src/main/resources/assets/farmersdelight/textures/'
OUT='/tmp/fd/gardendelight/src/main/resources/assets/gardendelight/textures/'
os.makedirs(OUT+'block',exist_ok=True); os.makedirs(OUT+'item',exist_ok=True)
random.seed(7)

def load(p): return Image.open(FD+p+'.png').convert('RGBA').crop((0,0,16,16))
def save(im,p): im.save(OUT+p+'.png')
def hsv(c):
    h,s,v=colorsys.rgb_to_hsv(c[0]/255,c[1]/255,c[2]/255); return h*360,s,v
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
def lum(c): return (0.299*c[0]+0.587*c[1]+0.114*c[2])/255

def pal(*hs): return [hexc(h) for h in hs]   # tối -> sáng
def pick(palette, l, lo, hi):
    t=0 if hi<=lo else (l-lo)/(hi-lo); t=min(max(t,0),0.999)
    return palette[int(t*len(palette))]

def recolor(im, mask, palette):
    """Đổi màu các điểm ảnh thoả mask theo độ sáng, giữ sắc độ tương đối."""
    im=im.copy(); px=im.load()
    pts=[(x,y) for y in range(16) for x in range(16) if px[x,y][3]>0 and mask(px[x,y],x,y)]
    if not pts: return im
    ls=[lum(px[p]) for p in pts]; lo,hi=min(ls),max(ls)
    for p in pts:
        c=pick(palette,lum(px[p]),lo,hi); px[p]=c[:3]+(px[p][3],)
    return im

def hue_in(a,b,smin=0.15):
    def m(c,x,y):
        h,s,v=hsv(c)
        ok = (a<=h<=b) if a<=b else (h>=a or h<=b)
        return ok and s>=smin
    return m
GREEN=hue_in(60,170,0.12); RED=hue_in(330,20,0.3); ORANGE=hue_in(15,45,0.45); YELLOW=hue_in(40,70,0.35)
def notm(m): return lambda c,x,y: not m(c,x,y)
def andm(*ms): return lambda c,x,y: all(m(c,x,y) for m in ms)
def orm(*ms): return lambda c,x,y: any(m(c,x,y) for m in ms)
def region(x0,y0,x1,y1): return lambda c,x,y: x0<=x<=x1 and y0<=y<=y1

def put(im, pts, col):
    px=im.load()
    for x,y in pts:
        if 0<=x<16 and 0<=y<16: px[x,y]=col if len(col)==4 else col+(255,)
def blank(): return Image.new('RGBA',(16,16),(0,0,0,0))

# ---- bảng màu ----
KALE=pal('#14331f','#1d4a2c','#2a6338','#3b7d45','#5a9a5c')
STRAWLEAF=pal('#1f4a1a','#2e6a24','#43892f','#62a83f','#8cc75a')
PINELEAF=pal('#21403a','#2f5c4c','#447a5e','#5f9670','#86b585')
CASSLEAF=pal('#1e3d17','#2d5a1f','#3f7a2a','#5a9a3a','#7fbb52')
SPINACH=pal('#1d4d14','#2d6e1c','#3f9127','#5bb336','#87d257')
TAROLEAF=pal('#1f4422','#2f6431','#438542','#5fa756','#86c675')
MUNGLEAF=pal('#2a4a14','#3d671c','#548727','#71a634','#97c454')
BANLEAF=pal('#1f4d1e','#2c6a28','#3e8a33','#58a845','#7dc55e')
STRAWB=pal('#5c0f14','#8f1820','#c42a2c','#e2473f','#f57a64')
PINEFRUIT=pal('#6b3d0e','#9a5d14','#c98a1f','#e8b130','#f6d65a')
PINEFLESH=pal('#a77a10','#d6a51c','#f0c93a','#f8e06a','#fdf1a6')
CASSROOT=pal('#3a2413','#5a3a1f','#7a5230','#9c6d43','#bb8b5c')
CASSFLESH=pal('#b9a47a','#d6c497','#ebdcb3','#f6edd0','#fffaf0')
TAROROOT=pal('#2e2028','#4a3440','#6a4f5c','#8a6b78','#ab8e98')
BANANA=pal('#6a5512','#a88a1c','#dcbd2e','#f3dc4f','#fbf08e')
MUNG=pal('#2b4a13','#3f6a1a','#5a8c25','#7aad36','#a3cf58')
MUNGFLESH=pal('#9c8a2a','#c3b03a','#ddca52','#ecdc79','#f6ecab')
