exec(open('hug3.py').read().split("bg=bg_scene")[0])
from PIL import Image,ImageDraw,ImageFont
G=96;off=16
bg=bg_scene(G,30+off);dd=ImageDraw.Draw(bg)
dd.rectangle([0,61+off,G,G],fill=(150,148,142));dd.line([0,61+off,G,61+off],fill=(196,194,188))
for x in range(0,G,11):dd.line([x,63+off,x,G],fill=(128,126,120))
bg.alpha_composite(h,(2+off,62-h.height+1+off+2))
for sx,sy in[(8,24),(56,22),(52,32)]:
    sx+=off;sy+=off
    for p,c in[((0,0),(255,250,200)),((-1,0),(255,240,150)),((1,0),(255,240,150)),((0,-1),(255,240,150)),((0,1),(255,240,150))]:dd.point((sx+p[0],sy+p[1]),fill=c)
for cx,cy in[(2,8),(80,6)]:
    dd.rectangle([cx,cy,cx+12,cy+2],fill=(255,255,255));dd.rectangle([cx+3,cy-2,cx+8,cy],fill=(255,255,255))
S=8;big=bg.convert('RGB').resize((G*S,G*S),Image.NEAREST);d=ImageDraw.Draw(big)
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',34,index=1)
t='전국 탐험';w=d.textlength(t,font=f);cx=G*S/2;y0=off*S+12
d.rounded_rectangle([cx-w/2-18,y0,cx+w/2+18,y0+52],9,fill=(240,120,50),outline=(24,20,28),width=5)
d.text((cx-w/2,y0+3),t,font=f,fill=(255,250,230))
big.save('adaptive_bg_full.png')
W=big.width;v=W*72//108;o=(W-v)//2
vis=big.crop((o,o,o+v,o+v))
vis.resize((512,512),Image.LANCZOS).save('store_icon_512.png')
s=Image.new('RGB',(3*320+20,320),(245,245,245))
v3=vis.resize((300,300),Image.LANCZOS)
for i,shape in enumerate(['circle','squircle','square']):
    m=Image.new('L',(300,300),0);dm=ImageDraw.Draw(m)
    if shape=='circle':dm.ellipse([0,0,299,299],fill=255)
    elif shape=='squircle':dm.rounded_rectangle([0,0,299,299],radius=90,fill=255)
    else:dm.rounded_rectangle([0,0,299,299],radius=30,fill=255)
    s.paste(v3,(10+i*320,10),m)
s.save('/home/claude/out/아이콘 폰 모양 미리보기.png')
