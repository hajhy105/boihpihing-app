import sys
exec(open('mapicon.py').read().split('# V1')[0])
from PIL import Image,ImageDraw,ImageFont
# figure from hug2 (64-grid figure h)
src=open('hug2.py').read().split("bg=bg_scene")[0]
exec(src)   # defines h (figure RGBA)
def build(k=19.6,mapdx=3,oy=-7,fig_xy=(34,50),out='final_nomap.png'):
    im=Image.new('RGBA',(128,128),hx('#3a78b0')+(255,));d0=ImageDraw.Draw(im)
    for y in range(2,128,5):
        for x in range((y*3)%10,128,10):d0.line([x,y,x+3,y],fill=hx('#5a98d0'))
    d=ImageDraw.Draw(im)
    fx,fy=fig_xy
    # 작은 방파제 조각
    # 발밑 그림자
    d.ellipse([fx+18,fy+h.height-3,fx+42,fy+h.height+1],fill=(40,70,40) if False else (30,60,100))
    im.alpha_composite(h,(fx,fy))
    for sx,sy in[(fx+2,fy+14),(fx+58,fy+10),(fx+55,fy+24)]:
        for p,c in[((0,0),(255,250,200)),((-1,0),(255,240,150)),((1,0),(255,240,150)),((0,-1),(255,240,150)),((0,1),(255,240,150))]:d.point((sx+p[0],sy+p[1]),fill=c)
    big=im.convert('RGB').resize((512,512),Image.NEAREST);dd=ImageDraw.Draw(big)
    f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',44,index=1)
    t='전국 탐험';w=dd.textlength(t,font=f)
    dd.rounded_rectangle([256-w/2-24,12,256+w/2+24,80],10,fill=(240,120,50),outline=(24,20,28),width=7)
    dd.text((256-w/2,15),t,font=f,fill=(255,250,230))
    big.save(out);return big
b=build()
from PIL import ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s,index=1)
s=Image.new('RGB',(2*340+40,380),(245,245,245))
im=b.resize((300,300),Image.NEAREST);s.paste(im,(20,20))
m=Image.new('L',(300,300),0);ImageDraw.Draw(m).rounded_rectangle([0,0,299,299],radius=70,fill=255);s.paste(im,(360,20),m)
s.save('/home/claude/out/시즌2 아이콘 지도 없음.png')
print(h.size)
