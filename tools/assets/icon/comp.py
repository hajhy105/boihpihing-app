import sys
sys.path.insert(0,'/home/claude/icon2');sys.argv=['x']
exec(open('mapicon.py').read().split('# V1')[0])
from PIL import Image,ImageDraw,ImageFont
def line(d,x0,y0,x1,y1,c,w=1):
    n=max(abs(x1-x0),abs(y1-y0))
    for i in range(n+1):
        x=round(x0+(x1-x0)*i/n);y=round(y0+(y1-y0)*i/n);d.rectangle([x,y,x+w-1,y+w-1],fill=c)
def make(sprite,cx,cy,mapdx,name,face_left=False):
    k=14
    im,r=base(k=k,ox=64-(127.85-125.8)*k+mapdx,oy=2);pins(im,r)
    d=ImageDraw.Draw(im)
    sp=Image.open(sprite).convert('RGBA')
    if face_left: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    # rod: from hand to back-up
    if not face_left:
        hx_,hy_=cx+17,cy+22;tx,ty=cx-4,cy-24
    else:
        hx_,hy_=cx+12,cy+22;tx,ty=cx+33,cy-24
    line(d,hx_,hy_,tx,ty,(43,44,51),2)
    line(d,hx_-1,hy_-1,tx,ty,(200,160,100),1)
    d.rectangle([tx-1,ty-1,tx,ty],fill=(224,58,42))
    # line + bobber dangling
    by=ty+14
    line(d,tx,ty,tx,by,(240,240,240))
    d.rectangle([tx-1,by,tx+1,by+2],fill=(224,58,42));d.rectangle([tx-1,by+3,tx+1,by+3],fill=(250,250,250))
    d.rectangle([tx-2,by-1,tx+2,by+4],outline=(42,30,36))
    d.rectangle([tx-1,by,tx+1,by+2],fill=(224,58,42))
    im.alpha_composite(sp,(cx,cy))
    # 발 먼지
    dx=-1 if not face_left else 1
    bx=cx+(2 if not face_left else 27)
    for (ox,oy) in [(0,0),(-3*dx*-1,-2),(-6*dx*-1,1)]:
        d.rectangle([bx+ox,cy+33+oy,bx+ox+1,cy+34+oy],fill=(220,235,245))
    big=im.convert('RGB').resize((512,512),Image.NEAREST);dd=ImageDraw.Draw(big)
    f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',54,index=1)
    t='전국 탐험';w=dd.textlength(t,font=f)
    dd.rounded_rectangle([256-w/2-28,404,256+w/2+28,484],10,fill=(240,120,50),outline=(24,20,28),width=8)
    dd.text((256-w/2,408),t,font=f,fill=(255,250,230))
    big.save(name)
make('side1.png',84,66,-12,'walk_A.png')          # 오른쪽 보고 걷기, 지도 오른쪽
make('side1.png',72,66,-14,'walk_B.png',face_left=True)  # 지도 쪽 보고 걷기
