# 전국 도트 지도 (해안선: Natural Earth 1:10m, 퍼블릭 도메인)
import json,random,math,io,base64
import numpy as np
from PIL import Image,ImageDraw
G=json.load(open('kr.json'));W,H,B=180,258,2;LON0,LAT1=125.45,38.65;KX,KY=74.3/B,92/B
def P(lon,lat):return((lon-LON0)*KX,(LAT1-lat)*KY)
S=4
def mask(polys,skip=None):
    m=Image.new('L',(W*S,H*S),0);d=ImageDraw.Draw(m)
    for p in polys:
        if skip and skip(p):continue
        q=[(x*S,y*S) for x,y in(P(*c) for c in p)]
        if len(q)>2:d.polygon(q,fill=255)
    return np.array(m.resize((W,H),Image.BOX))>95
sk=mask(G['410'],lambda p:sum(c[0] for c in p)/len(p)>130.3);nk=mask(G['408'])&~sk
rnd=random.Random(5);im=np.zeros((H,W,3),np.uint8);hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
land=sk|nk
def grow(m,n):
    for _ in range(n):
        g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];m=g
    return m
im[:]=hx('#4aa3d8');im[grow(land,9)]=hx('#5db4e2');im[grow(land,4)]=hx('#7ccaec')
for y in range(5,H,9):
    for x in range((y*7)%13,W-5,21):
        if not grow(land,1)[y,x:x+4].any():im[y,x:x+4]=np.minimum(255,im[y,x:x+4].astype(int)+32)
im[nk]=hx('#c3cfc0');im[sk]=hx('#9ad672')
# 땅 무늬: 들판 점, 산맥
for _ in range(900):
    x,y=rnd.randrange(W),rnd.randrange(H)
    if sk[y,x]:im[y,x]=hx(rnd.choice(['#8ccb64','#a8e080']))
edge=lambda m:m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1))
im[edge(sk)]=hx('#f2e2a4')
pil=Image.fromarray(im);d=ImageDraw.Draw(pil)
def line(pts,c,w=1):d.line([P(*p) for p in pts],fill=hx(c),width=w)
R='#5db4e2'
line([(126.65,37.72),(126.85,37.58),(127.05,37.52),(127.3,37.53),(127.5,37.4),(127.75,37.2),(127.95,37.0),(128.3,37.05),(128.5,37.2)],R,2)
line([(127.35,37.53),(127.55,37.75),(127.72,37.9),(127.8,38.12)],R)
line([(128.95,35.1),(128.9,35.35),(128.5,35.4),(128.4,35.7),(128.35,36.2),(128.35,36.5),(128.75,36.58),(128.95,36.85)],R,2)
line([(126.72,36.0),(127.0,36.2),(127.3,36.42),(127.55,36.35),(127.7,36.05)],R,1)
line([(127.75,34.98),(127.6,35.15),(127.45,35.2),(127.2,35.4)],R)
line([(126.42,34.8),(126.7,35.0),(126.85,35.3)],R)
def mt(lon,lat,s,snow=False):
    x,y=map(round,P(lon,lat))
    for i in range(s):
        for k in range(-i,i+1):
            if 0<=y+i<H and 0<=x+k<W and sk[y+i,x+k]:pil.putpixel((x+k,y+i),hx('#4f9a52' if k<=0 else '#3b7f47'))
    if snow:pil.putpixel((x,y),(255,255,255));[pil.putpixel((x+k,y+1),(255,255,255)) for k in(-1,0,1)]
for a in[(128.42,38.18,6,1),(128.55,37.95,5,0),(128.35,37.8,5,0),(128.65,37.65,5,0),(128.9,37.25,6,1),(129.0,36.95,5,0),(129.15,36.7,5,0),(128.5,37.05,4,0),(128.2,36.8,4,0),(127.95,36.55,5,0),(127.8,36.2,4,0),(127.72,35.88,5,0),(127.7,35.45,6,1),(127.45,35.6,4,0),(127.05,35.5,4,0),(126.98,35.2,4,0),(129.05,35.65,5,0),(128.85,36.2,4,0),(127.2,36.4,3,0),(127.5,38.0,4,0),(126.75,34.8,3,0),(126.53,33.42,7,1),(128.1,35.85,4,0),(127.55,37.62,3,0)]:mt(*a)
im=np.array(pil);im[edge(sk)]=hx('#f2e2a4')
dark=grow(land,1)&~land;im[dark]=hx('#2a6f9e')
# 울릉도는 가까이 당겨서 점선 상자 안에
def blob(x,y):
    for dy,(a,b) in enumerate([(-1,2),(-3,3),(-4,4),(-4,5),(-4,4),(-3,4),(-1,2)]):
        for k in range(a-1,b+2):im[y+dy,x+k]=hx('#2a6f9e')
        im[y+dy,x+a:x+b+1]=hx('#4f9a52' if dy in(2,3) else '#9ad672')
    im[y-1,x-1:x+3]=hx('#2a6f9e');im[y+7,x-1:x+3]=hx('#2a6f9e');im[y+2,x]=(255,255,255)
blob(161,46);im[53,173:175]=hx('#4f7a52')
for k in range(148,180,1):
    if k%4<2:im[38,k]=im[72,k]=(255,255,255)
for k in range(38,73):
    if k%4<2:im[k,148]=(255,255,255)
o=Image.fromarray(im).quantize(48,method=Image.MEDIANCUT,dither=0);b=io.BytesIO();o.save(b,'PNG',optimize=True);open('map.b64','w').write(base64.b64encode(b.getvalue()).decode());print(len(b.getvalue()))
Image.fromarray(im).resize((W*4,H*4),0).save('/tmp/lm/map.png')
