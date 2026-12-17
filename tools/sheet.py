import os,sys
from PIL import Image, ImageDraw
D='/tmp/fd/gardendelight/src/main/resources/assets/gardendelight/textures/'+sys.argv[1]+'/'
fs=sorted(f for f in os.listdir(D) if f.endswith('.png'))
S=5;cols=8
rows=(len(fs)+cols-1)//cols
sh=Image.new('RGBA',(cols*(16*S+110),rows*(16*S+12)),(90,110,90,255)); d=ImageDraw.Draw(sh)
for i,f in enumerate(fs):
    im=Image.open(D+f).convert('RGBA').resize((16*S,16*S),Image.NEAREST)
    x=(i%cols)*(16*S+110);y=(i//cols)*(16*S+12)
    sh.alpha_composite(im,(x,y)); d.text((x+16*S+3,y+30),f[:-4][:18],fill=(255,255,255,255))
sh.save('/tmp/gd_'+sys.argv[1]+'.png')
