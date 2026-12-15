import sys
sys.path.insert(0,'/home/claude/landmarks')
import title_mockups as T
from PIL import Image,ImageDraw
hx=T.hx;BLK=T.BLK
def base(k=15.5,ox=None,oy=6):
    im=Image.new('RGBA',(128,128),hx('#3a78b0')+(255,));d=ImageDraw.Draw(im)
    for y in range(2,128,5):
        for x in range((y*3)%10,128,10):d.line([x,y,x+3,y],fill=hx('#5a98d0'))
    if ox is None: ox=64-(127.85-125.8)*k
    regs=T.korea_map(im,ox,oy,k,[],labels=False,small=False)
    return im,regs
def pins(im,regs):
    d=ImageDraw.Draw(im)
    for name,x,y,wx,n in regs:
        d.ellipse([x-3,y-3,x+3,y+3],fill=hx('#e03a2a'),outline=BLK);d.point((x-1,y-1),fill=(255,190,180))
def bobber(im,x,y,s=2):
    d=ImageDraw.Draw(im)
    d.ellipse([x-6*s,y-1*s,x+6*s,y+3*s],outline=hx('#d8ecf8'))
    d.rectangle([x-2*s,y-5*s,x+2*s-1,y],fill=hx('#e03a2a'),outline=BLK)
    d.rectangle([x-2*s,y,x+2*s-1,y+2*s],fill=(250,250,250),outline=BLK)
    d.line([x,y-5*s-6,x,y-5*s],fill=BLK)
def fisher(im,x,y,sc=1):
    a=Image.open('/home/claude/icon2/basicf.png').convert('RGBA')
    a=a.resize((30*sc,36*sc),Image.NEAREST);im.alpha_composite(a,(x,y))
# V1: map + pins
im1,r=base();pins(im1,r)
# V2: map + pins + character fishing in east sea
im2,r=base(k=14.5,ox=8);pins(im2,r);d=ImageDraw.Draw(im2)
fisher(im2,74,70,1)
# rod from hand to east
hx0,hy0=74+24,70+22
d.line([hx0,hy0,120,52],fill=hx('#2b2c33'),width=2);d.point((120,52),fill=hx('#e03a2a'))
d.line([120,52,118,96],fill=(235,235,235))
bobber(im2,118,98,1)
# V3: map + pins + big bobber east sea
im3,r=base(k=15,ox=6);pins(im3,r);d=ImageDraw.Draw(im3)
d.line([112,8,104,70],fill=(235,235,235));bobber(im3,104,76,3)
for n,im in [('1',im1),('2',im2),('3',im3)]:
    im.convert('RGB').resize((512,512),Image.NEAREST).save(f'/home/claude/icon2/map_{n}.png')
from PIL import ImageFont
# M1 centered larger
a,r=base(k=17,ox=64-(127.85-125.8)*17,oy=4);pins(a,r)
# M3 map + band
b,r=base(k=14,ox=64-(127.85-125.8)*14,oy=2);pins(b,r)
big=b.convert('RGB').resize((512,512),Image.NEAREST);d=ImageDraw.Draw(big)
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',54,index=1)
t='전국 탐험';w=d.textlength(t,font=f)
d.rounded_rectangle([256-w/2-28,404,256+w/2+28,484],10,fill=(240,120,50),outline=(24,20,28),width=8)
d.text((256-w/2,408),t,font=f,fill=(255,250,230))
a.convert('RGB').resize((512,512),Image.NEAREST).save('map_1.png');big.save('map_3.png')
