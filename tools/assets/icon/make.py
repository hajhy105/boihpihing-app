from PIL import Image,ImageDraw
import random
L='/home/claude/s2/lm/'
def grad(d,cols,y0,y1,W=128):
    n=len(cols)
    for i,c in enumerate(cols):
        a=y0+(y1-y0)*i//n;b=y0+(y1-y0)*(i+1)//n;d.rectangle([0,a,W,b],fill=c)
def line(d,x0,y0,x1,y1,c,w=1):
    n=max(abs(x1-x0),abs(y1-y0))
    for i in range(n+1):
        x=round(x0+(x1-x0)*i/n);y=round(y0+(y1-y0)*i/n);d.rectangle([x,y,x+w-1,y+w-1],fill=c)
def scene(sky,sea,obj,crop,hz=70,night=False,fw=False,sun=None,look='basicn',seed=1):
    im=Image.new('RGBA',(128,128));d=ImageDraw.Draw(im)
    grad(d,sky,0,hz)
    random.seed(seed)
    if night:
        for i in range(30):d.point((random.randrange(128),random.randrange(hz-10)),fill=(230,235,255))
    if sun:
        cx,cy,r,col=sun
        for y in range(-r,r+1):
            for x in range(-r,r+1):
                if x*x+y*y<=r*r and cy+y<hz:d.point((cx+x,cy+y),fill=col)
    if fw:
        for (cx,cy,col) in fw:
            for a in range(16):
                import math
                for rr in (6,9,12):
                    x=cx+round(math.cos(a*math.pi/8)*rr);y=cy+round(math.sin(a*math.pi/8)*rr)
                    d.point((x,y),fill=col)
            d.point((cx,cy),fill=(255,255,255))
    else:
        for cx,cy in[(10,14),(80,24)]:
            c=(255,255,255) if not night else (60,70,120)
            d.rectangle([cx,cy,cx+22,cy+3],fill=c);d.rectangle([cx+5,cy-3,cx+15,cy],fill=c)
    o=Image.open(L+f'obj_{obj}.png').convert('RGBA').crop(crop)
    im.alpha_composite(o,(0,hz-(56-crop[1])))
    grad(d,sea,hz,128)
    d.rectangle([0,hz,128,hz],fill=(200,235,248) if not night else (90,110,160))
    for r in range(10):
        y=hz+3+int((r/10)**1.4*(128-hz-8))
        for x in range((r*13)%17,128,18+r*2):d.rectangle([x,y,x+2+r//3,y],fill=(225,242,252) if not night else (120,140,200))
    # pier
    d.rectangle([0,112,128,128],fill=(150,148,142));d.rectangle([0,112,128,113],fill=(196,194,188));
    for x in range(0,128,22):d.line([x,114,x,128],fill=(128,126,120))
    a=Image.open(look+'.png').convert('RGBA').resize((60,72),Image.NEAREST)
    ax,ay=22,128-72+2
    # rod behind? draw rod from hand to tip
    hx,hy=ax+44,ay+30
    tip=(112,30)
    line(d,hx,hy,tip[0],tip[1],(40,34,30),2)
    line(d,hx+1,hy-1,tip[0],tip[1]+1,(190,150,90),1)
    d.rectangle([tip[0]-1,tip[1]-1,tip[0],tip[1]],fill=(230,60,50))
    # line to bobber
    bx,by=104,hz+16
    line(d,tip[0],tip[1],bx,by,(235,235,235),1)
    d.rectangle([bx-1,by-3,bx+1,by-1],fill=(230,60,50));d.rectangle([bx-1,by,bx+1,by],fill=(255,255,255))
    im.alpha_composite(a,(ax,ay))
    return im
A=scene([(52,102,196),(74,130,214),(104,161,230),(147,195,242),(201,228,247)],[(111,195,227),(74,166,212),(55,144,196),(43,125,179),(36,112,163)],'busan',(10,0,138,80))
B=scene([(58,44,110),(120,62,130),(200,90,110),(240,140,90),(250,190,110)],[(120,90,140),(90,80,140),(70,70,130),(55,60,120),(45,50,105)],'jeju',(0,0,128,80),sun=(64,60,12,(255,210,110)),seed=2)
C=scene([(11,16,48),(17,26,66),(24,36,90),(32,49,112),(44,63,128)],[(42,63,110),(31,51,96),(24,42,82),(19,34,70),(15,28,60)],'busan',(10,0,138,80),night=True,fw=[(30,22,(255,120,160)),(70,14,(120,220,255)),(104,26,(255,220,90))],seed=3)
for n,im in [('A',A),('B',B),('C',C)]:
    im.resize((512,512),Image.NEAREST).save(f'icon_{n}.png')
s=Image.new('RGB',(512*3+40,512),(240,240,240))
for i,n in enumerate('ABC'):s.paste(Image.open(f'icon_{n}.png'),(i*532,0))
s.save('sheet.png')
