# 명소 도트 v2 (2026-12-25): 전 지역 — 바위 결·숲·물그림자·구름 + 민물 지역 8곳 새 그림
import sys,io,base64,json,math,random
sys.path.insert(0,'/home/claude/landmarks');sys.path.insert(0,'/home/claude/s2/lm')
import draw as D, numpy as np
from collections import Counter
from PIL import Image,ImageDraw
D.K=1;W,H,HY,hx,Scene,pine=D.W,D.H,D.HY,D.hx,D.Scene,D.pine
CUR={'obj':False,'cfg':{}}
def rgb(c):return np.array(hx(c)[:3],float)
def shade(c,f):
    v=rgb(c);return tuple(int(max(0,min(255,x))) for x in (v*f if f<1 else v+(255-v)*(f-1)))
def tex(a,colors,kind,seed=1):
    """a: 그림 배열, colors: 이 색으로 칠한 면을 결이 있는 면으로 바꿈"""
    m=np.zeros(a.shape[:2],bool)
    for c in colors:
        r=hx(c)[:3];m|=(a[:,:,0]==r[0])&(a[:,:,1]==r[1])&(a[:,:,2]==r[2])&(a[:,:,3]>0)
    if not m.any():return a
    rnd=np.random.RandomState(seed);ys,xs=np.nonzero(m);out=a.copy()
    if kind=='forest':
        base=a.copy();v=np.full(m.shape,.86)
        for _ in range(int(m.sum()/7)):
            k=rnd.randint(len(ys));cy,cx=ys[k],xs[k];r=rnd.choice([2,2,3])
            for y in range(cy-r,cy+r+1):
                for x in range(cx-r,cx+r+1):
                    if 0<=y<H and 0<=x<W and (y-cy)**2+(x-cx)**2<=r*r+.5:
                        q=(x-cx)+(y-cy)*1.3;v[y,x]=1.16 if q<-r*.7 else (.72 if q>r*.8 else .96)
        for y,x in zip(ys,xs):out[y,x,:3]=shade('#%02x%02x%02x'%tuple(a[y,x,:3]),v[y,x]*(1-.12*(y/HY)))
        return out
    n=max(5,int(m.sum()/(26 if kind=='rock' else 40)));k=rnd.randint(len(ys),size=n);P=np.stack([ys[k],xs[k]],1).astype(float);B=rnd.uniform(-.17,.17,n)
    sy,sx=(.42,1.) if kind=='column' else (.8,1.) if kind=='rock' else (1.6,.35)
    for y in range(H):
        r=np.nonzero(m[y])[0]
        if not len(r):continue
        # 이어진 덩어리마다 왼쪽은 밝게, 오른쪽은 어둡게
        for seg in np.split(r,np.nonzero(np.diff(r)>1)[0]+1):
            L=len(seg)
            for x in seg:
                u=(x-seg[0]+.5)/L;i=np.argmin(((P[:,0]-y)*sy)**2+((P[:,1]-x)*sx)**2)
                f=1.12-.3*u+B[i]
                if kind=='column' and (x+int(B[i]*20))%4==0:f-=.16
                if y>=HY-3:f-=.12
                f=round(f*8)/8;out[y,x,:3]=shade('#%02x%02x%02x'%tuple(a[y,x,:3]),max(.5,min(1.35,f)))
    return out
def cloud(px,cx,cy,s,c=(255,255,255),c2=(222,238,248)):
    for dx,dy,r in((-s,1,s*.6),(0,-s*.35,s*.85),(s*.95,.6,s*.65),(s*1.7,1.6,s*.4)):
        for y in range(int(cy+dy-r),int(cy+2)):
            for x in range(int(cx+dx-r),int(cx+dx+r)+1):
                if 0<=x<W and 0<=y<HY and (x-cx-dx)**2+((y-cy-dy)*1.15)**2<=r*r:px[x,y]=c2+(255,) if y>=cy else c+(255,)
def render(s):
    g=CUR['cfg'];L=np.array(s.L)
    for cols,kind,seed in g.get('tex',[]):L=tex(L,cols,kind,seed)
    BK=np.array(s.back)
    for cols,kind,seed in g.get('btex',[]):BK=tex(BK,cols,kind,seed)
    O=Image.new('RGBA',(W,H));O.alpha_composite(Image.fromarray(BK));O.alpha_composite(D.outline(Image.fromarray(L)));O.alpha_composite(s.top)
    if CUR['obj']:
        a=np.array(O);a[HY+1:]=0
        for c in g.get('kill',[]):
            r=hx(c)[:3];a[(a[:,:,0]==r[0])&(a[:,:,1]==r[1])&(a[:,:,2]==r[2])]=0
        E=g.get('taper',(0,0))
        for side in(0,1):
            for k in range(E[side]):
                x=k if side==0 else W-1-k;tp=HY-int((k+1)*(1.6 if E[side]<18 else 1.15)+(k*k*.02 if E[side]>=18 else 0));a[0:max(0,tp),x]=0
                if tp>0 and k%2==0:a[tp,x]=0
        return Image.fromarray(a)
    bg=s.bg.copy();px=bg.load()
    for c in g.get('cloud',[]):cloud(px,*c)
    o=np.array(O);b=np.array(bg)
    # 물그림자
    for i in range(1,17):
        y=HY+i;src=HY-1-int(i*1.5)
        if y>=H or src<0:break
        for x in range(W):
            sx=x+[0,1,0,-1][(i+x//9)%4]
            if 0<=sx<W and o[src,sx,3]>0 and i%4!=3:
                q=.5-.022*i;b[y,x,:3]=(o[src,sx,:3]*q*.8+b[y,x,:3]*(1-q)).astype(int)
    im=Image.fromarray(b);im.alpha_composite(O)
    p=im.load()
    # 물가 흰 포말
    for x in range(W):
        if o[HY-1,x,3]>0 and (x*7+x//5)%5<3:p[x,HY]=tuple(int(v*.45+255*.55) for v in p[x,HY][:3])+(255,)
    return im
Scene.render=render
def R(t,x0,y0,x1,y1,c):t.rectangle([x0,y0,x1,y1],fill=hx(c))
def ln(t,p,c):t.line(p,fill=hx(c))
def gulls(sc,L,c='#ffffff'):
    for x,y in L:ln(sc.t,[x-2,y,x,y+1],c);ln(sc.t,[x,y+1,x+2,y],c)
def light(d,t,x,base,h,c='#f6f6f2',cs='#c4cad4',cap='#c83040',band=None):
    d.polygon([(x-5,base),(x-3,base-h),(x+3,base-h),(x+5,base)],fill=hx(c))
    for y in range(base-h,base+1):
        w=3+2*(y-base+h)/h;ln(t,[x+1,y,x+int(w),y],cs)
        if band and ((base-y)//5)%2:ln(t,[x-int(w),y,x+int(w),y],band);ln(t,[x+1,y,x+int(w),y],'#a82a30')
    d.rectangle([x-5,base-h-2,x+5,base-h],fill=hx('#3c4050'));ln(t,[x-5,base-h-2,x+5,base-h-2],'#8a90a4')
    d.rectangle([x-3,base-h-7,x+3,base-h-3],fill=hx('#fff0a0'));ln(t,[x,base-h-7,x,base-h-3],'#e0b848');t.point((x-2,base-h-6),fill=hx('#ffffff'))
    d.polygon([(x-4,base-h-8),(x,base-h-11),(x+4,base-h-8)],fill=hx(cap));d.line([x,base-h-13,x,base-h-12],fill=hx('#3c4050'))
    R(t,x-1,base-3,x+1,base,'#6a4a34');t.point((x-1,base-h//2),fill=hx('#4a6a8a'))
def boat(d,t,x,y,c='#3a80c0',st='#e04a3a',f=1):
    P=lambda L:[(x+f*a,y+b) for a,b in L]
    d.polygon(P([(0,-6),(3,0),(22,0),(27,-7),(20,-5)]),fill=hx('#fafaf6'));ln(t,P([(3,-2),(23,-2)])[0]+P([(23,-2)])[0],st)
    a,b=sorted((x+f*6,x+f*15));d.rectangle([a,y-11,b,y-6],fill=hx('#fafaf6'));R(t,a+1,y-10,b-1,y-8,'#8fd0ec');d.rectangle([a-1,y-13,b+1,y-12],fill=hx(c));m=(a+b)//2;d.line([m,y-19,m,y-14],fill=hx('#6a6a70'));t.point((m,y-19),fill=hx('#ff5040'));ln(t,[m,y-18,x+f*25,y-8],'#8a8f9a')
def man(t,x,y,c='#e05040',h='#3a2a20'):R(t,x,y-4,x+1,y-3,'#f2c49a');t.point((x,y-4),fill=hx(h));t.point((x+1,y-4),fill=hx(h));R(t,x,y-2,x+1,y-1,c);R(t,x,y,x+1,y,'#2a3040')
def roof(d,t,x0,x1,y,h,c='#3c4e5e',hi='#5d7486',lift=3):
    m=(x0+x1)//2;q=(x1-x0)//4
    d.polygon([(x0,y-lift),(x0+5,y-3),(x0+q,y-h),(x1-q,y-h),(x1-5,y-3),(x1,y-lift),(x1-3,y),(x0+3,y)],fill=hx(c));ln(t,[x0+q,y-h,x1-q,y-h],hi)
    for x in range(x0+q,x1-q+1,3):ln(t,[x,y-h+1,x+(x-m)*q//max(1,(x1-x0)//2-2),y-1],hi)
def pav(d,t,x0,x1,base,h=11):
    d.rectangle([x0,base-1,x1,base+1],fill=hx('#cfc6b4'));
    for x in range(x0+2,x1-1,max(5,(x1-x0)//5)):d.rectangle([x,base-h,x+1,base-2],fill=hx('#b03a2e'));t.point((x,base-h),fill=hx('#e8a040'))
    ln(t,[x0+1,base-4,x1-1,base-4],'#8a2a24');d.rectangle([x0,base-h-2,x1,base-h-1],fill=hx('#2f8a68'))
    for x in range(x0+1,x1,3):t.point((x,base-h-1),fill=hx('#f0c050'))
    roof(d,t,x0-6,x1+6,base-h-2,9)
def wave(sc,L):
    for x,y in L:
        for a,b in((0,0),(1,-1),(2,0),(-1,-1),(3,-2),(-2,0),(1,-3)):sc.t.point((x+a,y+b),fill=hx('#ffffff'))
# ---------------------------------------------------------------- 바다
def sokcho():
    sc=Scene(['#8ec4ee','#aed6f4','#d2e8f8'],['#1e5688','#4680b4','#78acd8'],dots='#c4e0f6');b,d,t=sc.b,sc.d,sc.t
    b.polygon([(0,HY),(0,36),(20,28),(44,34),(74,26),(110,36),(136,30),(160,34),(160,HY)],fill=hx('#9db6cc'))
    d.polygon([(8,50),(12,36),(16,28),(20,31),(23,18),(27,21),(30,12),(34,17),(37,6),(41,12),(45,8),(49,16),(53,5),(58,13),(62,9),(66,18),(70,14),(75,24),(80,22),(85,33),(92,50)],fill=hx('#d8d0c0'))
    for x,y in[(23,18),(30,12),(37,6),(45,8),(53,5),(62,9),(70,14),(80,22)]:R(t,x-1,y+1,x+1,y+1,'#ffffff');t.point((x,y),fill=hx('#ffffff'));t.point((x-1,y+2),fill=hx('#ffffff'))
    d.polygon([(0,HY),(0,42),(18,40),(46,42),(84,40),(100,46),(110,HY)],fill=hx('#4a7e50'))
    for x in(4,97):pine(d,x,47,8)
    d.polygon([(112,HY),(116,50),(122,46),(148,46),(154,50),(158,HY)],fill=hx('#8a7862'))
    pav(d,t,122,148,45,12);ln(t,[100,52,116,52],'#e8e4da');ln(t,[100,50,116,50],'#b8b0a0')
    for x in(103,108,113):ln(t,[x,50,x,54],'#9a9284')
    man(t,140,43);wave(sc,[(113,54),(156,53)]);gulls(sc,[(100,16),(108,11),(116,18)]);return sc.render()
def uljin():
    sc=Scene(['#80caee','#a2daf4','#c8ebf8'],['#187298','#40a0c4','#80c8e0'],dots='#b8e4f6');b,d,t=sc.b,sc.d,sc.t
    d.polygon([(0,HY),(0,24),(10,19),(26,17),(42,20),(54,30),(62,42),(67,HY)],fill=hx('#4e8e4c'));d.polygon([(44,HY),(47,40),(55,34),(62,43),(67,HY)],fill=hx('#9a8a74'))
    light(d,t,22,21,7,cap='#c83040')
    d.polygon([(40,28),(150,26),(150,29),(40,31)],fill=hx('#eef2f6'))
    for x in range(42,150,4):ln(t,[x,24,x,26],'#5f7286')
    ln(t,[42,23,150,22],'#9ab0c4')
    for x in range(60,150,10):R(t,x,28,x+5,28,'#8fd4ec')
    for x in(72,100,128):
        d.polygon([(x-2,31),(x+2,31),(x+3,HY-1),(x-3,HY-1)],fill=hx('#d2d8e0'));ln(t,[x+1,31,x+2,HY-1],'#98a4b4');d.rectangle([x-5,30,x+5,31],fill=hx('#b4bcc8'))
    d.ellipse([141,23,159,31],fill=hx('#e6ecf2'));t.ellipse([144,25,156,29],fill=hx('#8fd4ec'));d.polygon([(148,24),(150,11),(153,15),(152,24)],fill=hx('#58a8d0'));t.point((150,13),fill=hx('#ffffff'))
    for x,c in((66,'#e05040'),(86,'#3a70c0'),(90,'#f0b030'),(112,'#e05040'),(134,'#4aa060')):man(t,x,25,c)
    d.polygon([(82,HY),(84,52),(89,50),(93,53),(95,HY)],fill=hx('#9a8a74'));wave(sc,[(80,54),(68,53)]);boat(d,t,108,54);gulls(sc,[(84,12),(94,7),(110,14)]);return sc.render()
def ulsan():
    sc=Scene(['#f09c74','#f4b484','#f8d09c','#fce4b4'],['#2a6490','#5a94b8','#f0c08c']);b,d,t=sc.b,sc.d,sc.t
    b.ellipse([64,34,90,60],fill=hx('#fff4c0'));c='#c4844e'
    d.polygon([(0,HY),(0,31),(8,27),(20,29),(30,36),(36,46),(40,HY)],fill=hx(c))
    for x,y,h in((4,31,10),(12,29,11),(21,31,9)):pine(d,x,y,h)
    d.polygon([(48,HY),(50,45),(55,39),(60,43),(65,HY)],fill=hx(c))
    d.polygon([(90,HY),(92,42),(96,32),(102,28),(106,19),(111,22),(115,10),(121,15),(125,9),(130,17),(136,25),(142,28),(148,38),(156,HY)],fill=hx(c))
    for x,y,h in((104,24,5),(137,28,6)):pine(d,x,y,h)
    for x in(34,92):d.rectangle([x,24,x+2,40],fill=hx('#f4f4f0'))
    for x in range(36,93):
        y=int(25+9*4*((x-35)/58)*(1-(x-35)/58));t.point((x,y),fill=hx('#5a5a68'))
        if x%4==0:ln(t,[x,y,x,38],'#8a8a96')
    d.rectangle([28,38,98,39],fill=hx('#f0f0ea'));ln(t,[28,40,98,40],'#8a7a70')
    for x,k in((52,'#e05040'),(70,'#3a70c0'),(74,'#f0f0f0')):man(t,x,37,k)
    wave(sc,[(46,54),(88,54),(66,53),(154,54)]);gulls(sc,[(50,14),(58,9),(76,17)],'#5a3a2a');return sc.render()
def geoje():
    sc=Scene(['#7cc4f0','#9cd4f4','#c2e6f8'],['#18708e','#44a0bc','#78c8dc'],dots='#b0def6');b,d,t=sc.b,sc.d,sc.t
    d.polygon([(0,HY),(0,38),(14,32),(34,28),(56,29),(74,35),(88,45),(96,HY)],fill=hx('#7cbc5c'));d.polygon([(66,HY),(72,47),(84,45),(92,50),(96,HY)],fill=hx('#9a8a70'))
    ln(t,[62,33,70,44],'#e8dcc0');ln(t,[63,33,71,44],'#c8b898')
    for x,k in((14,'#e05040'),(66,'#3a70c0'),(70,'#f0b030')):man(t,x,32 if x<20 else 38 if x<68 else 42,k)
    d.polygon([(37,30),(40,12),(50,12),(53,30)],fill=hx('#f6eede'))
    for y in range(13,31):ln(t,[46,y,49+(y-12)//6,y],'#d2c4aa')
    for y in(17,22,27):ln(t,[40-(y-12)//7,y,50+(y-12)//7,y],'#c0ae90')
    d.polygon([(38,12),(41,6),(45,3),(49,6),(52,12)],fill=hx('#b0583a'));ln(t,[41,7,49,7],'#d47a54');R(t,43,24,46,30,'#6a4024');R(t,43,17,45,19,'#4a88b8')
    for a in(18,108,198,288):
        r=math.radians(a);ux,uy=math.cos(r),math.sin(r);nx,ny=-uy*4,ux*4;f=lambda k,n:(45+ux*k+nx*n,10+uy*k+ny*n)
        d.polygon([f(4,0),f(19,0),f(19,1),f(4,1)],fill=hx('#fffaf0'));ln(t,f(0,0)+f(19,0),'#6a4024')
        for k in range(6,19,3):ln(t,f(k,0)+f(k,1),'#c8b8a0')
    R(t,44,9,46,11,'#4a2a18')
    c='#b8a68c';d.polygon([(104,HY),(106,42),(110,28),(114,20),(119,12),(124,16),(127,24),(131,30),(134,HY)],fill=hx(c));d.polygon([(138,HY),(139,38),(143,26),(148,22),(152,30),(156,42),(158,HY)],fill=hx(c))
    for x,y,h in((113,24,6),(119,15,6),(125,21,5),(147,25,6),(153,33,5)):pine(d,x,y,h)
    R(t,120,48,123,HY-1,'#3a3430');boat(d,t,74,HY-1,'#e0a030','#3a80c0');wave(sc,[(103,54),(136,54),(157,53)]);gulls(sc,[(78,12),(88,18),(96,8)]);return sc.render()
def namhae():
    sc=Scene(['#98d6f0','#b8e4f4','#d8f0f8'],['#1c7c9e','#4aa8c2','#88d0dc'],dots='#d4eefa');b,d,t=sc.b,sc.d,sc.t
    d.polygon([(0,30),(0,10),(14,4),(30,9),(50,3),(70,10),(92,20),(112,34),(124,40),(80,40)],fill=hx('#5e9a62'))
    cols=['#8ecc50','#b4d858','#74b444','#ecd84c','#9cd05a','#c8dc60'];y=20;i=0
    while y<51:
        e=lambda q:int(96+(q-20)*1.35+5*math.sin(q*.45+1));x0=0
        d.polygon([(0,y+1),(e(y)*.5,y-1),(e(y),y+1),(e(y+4),y+4),(0,y+4)],fill=hx(cols[i%6]))
        for x in range(1,e(y+4)-2):
            if (x*3+y)%7<2:t.point((x,y+1+(x%2)),fill=hx(shade_hex(cols[i%6],1.18)))
            t.point((x,y+4),fill=hx('#9a8868' if x%5 else '#7a6a50'))
        y+=5;i+=1
    d.polygon([(0,HY),(0,51),(136,51),(146,54),(149,HY)],fill=hx('#9a8a74'))
    for x,y0,c in[(20,26,'#d85a3a'),(32,24,'#3a78c0'),(44,27,'#d85a3a'),(27,33,'#e8a040'),(40,34,'#4a9a6a'),(54,32,'#3a78c0'),(64,28,'#d85a3a')]:
        d.rectangle([x,y0,x+8,y0+5],fill=hx('#faf6ea'));d.polygon([(x-1,y0),(x+1,y0-3),(x+7,y0-3),(x+9,y0)],fill=hx(c));R(t,x+2,y0+2,x+3,y0+3,'#5a88a8');R(t,x+6,y0+2,x+6,y0+5,'#8a5a3a')
    for x,y0 in((10,28),(76,32),(98,42)):pine(d,x,y0,7)
    boat(d,t,150,HY-1,'#3a80c0','#e04a3a',-1) if False else None
    d.polygon([(132,HY),(136,53),(141,51),(146,53),(148,HY)],fill=hx('#9a8a74'));wave(sc,[(130,54),(150,54)]);gulls(sc,[(118,14),(128,9),(138,17)]);return sc.render()
def shade_hex(c,f):return '#%02x%02x%02x'%shade(c,f)
def wando():
    sc=Scene(['#f0a48c','#f6c0a0','#fcdcbc'],['#46568c','#7a80a8','#f4c4ac']);b,d,t=sc.b,sc.d,sc.t
    b.ellipse([110,30,130,50],fill=hx('#fff0c8'));b.polygon([(70,HY),(84,47),(100,41),(118,46),(136,40),(160,47),(160,HY)],fill=hx('#a08cac'))
    d.polygon([(0,HY),(0,36),(14,29),(34,25),(56,28),(74,39),(90,HY)],fill=hx('#467a54'))
    d.polygon([(30,26),(33,12),(43,12),(46,26)],fill=hx('#f2f2f6'))
    for y in range(13,26):ln(t,[40,y,43+(y-12)//5,y],'#b8c0d0')
    for y in(16,20,24):ln(t,[33-(y-12)//5,y,43+(y-12)//5,y],'#a8b0c4')
    d.polygon([(24,12),(27,9),(49,9),(52,12),(48,14),(28,14)],fill=hx('#dfe3ec'));d.rectangle([27,4,49,8],fill=hx('#4e9ac8'));ln(t,[27,5,49,5],'#b8e4f6')
    for x in range(29,49,4):ln(t,[x,4,x,8],'#eef4f8')
    for x in range(28,49,2):t.point((x,10),fill=hx('#ffe8a0'))
    d.polygon([(27,3),(31,1),(45,1),(49,3)],fill=hx('#dfe3ec'));d.line([38,-2,38,0],fill=hx('#d84030'))
    for x in range(48,86,7):
        d.rectangle([x,50,x+5,HY-1],fill=hx('#f6ece0'));d.polygon([(x-1,50),(x+2,48),(x+6,50)],fill=hx(['#d8604a','#4a78b0','#d8604a','#e0a040','#4a78b0','#d8604a'][(x-48)//7]));R(t,x+1,52,x+2,53,'#ffe08a')
    boat(d,t,98,HY-1,'#4a80b0');boat(d,t,136,54,'#d8604a','#3a70b0') if False else None
    gulls(sc,[(66,12),(76,17),(90,9)],'#6a4a5a');return sc.render()
def gunsan():
    sc=Scene(['#e47050','#ee9062','#f8b478','#fcd89c'],['#824454','#bc6c68','#fcc890']);b,d,t=sc.b,sc.d,sc.t
    b.ellipse([70,30,96,56],fill=hx('#fff0b0'));b.polygon([(90,HY),(104,51),(120,48),(136,51),(160,47),(160,HY)],fill=hx('#b8707a'))
    c='#8c6660';d.polygon([(4,HY),(8,42),(14,28),(20,16),(27,9),(35,11),(41,20),(46,32),(50,44),(53,HY)],fill=hx(c));d.polygon([(44,HY),(48,38),(54,26),(61,21),(67,29),(72,42),(75,HY)],fill=hx(c))
    for x,y,h in((18,22,6),(28,11,6),(36,14,5),(57,26,6),(63,24,5),(12,40,6),(46,44,6)):pine(d,x,y,h,'#5a5a3e','#3c3c30','#3a2420')
    R(t,0,53,80,54,'#f0d8a0');R(t,0,55,86,55,'#d8b880')
    for x in(24,30,60):man(t,x,53,'#4a4a80')
    d.rectangle([92,44,159,46],fill=hx('#f0e0d8'));ln(t,[92,43,159,43],'#a87a78');d.polygon([(121,HY-1),(126,6),(129,6),(130,HY-1)],fill=hx('#fbf2ec'));ln(t,[128,7,129,HY-1],'#d0b0a8')
    for i in range(9):
        q='#f8e0d0' if i%2 else '#b88a86';ln(t,[126,9+i*3,123-i*4,43],q);ln(t,[129,9+i*3,133+i*3,43],q)
    for x in(98,150):d.rectangle([x,47,x+2,HY-1],fill=hx('#d8c0b8'))
    R(t,140,42,143,43,'#4a70b0');R(t,104,42,106,43,'#f4f4f4')
    for i,w in enumerate([11,8,10,6,7,4]):ln(t,[83-w,HY+2+i*3,83+w,HY+2+i*3],'#fff0b0')
    wave(sc,[(80,55)]);gulls(sc,[(102,18),(112,12),(96,10)],'#5a2a2a');return sc.render()
def boryeong():
    import new10 as N
    f=N.boryeong
    return f()
def ulleung():
    sc=Scene(['#5eb0ea','#82c6f2','#aedcf8'],['#0c467c','#2a72ac','#60a8d4'],dots='#98d0f4');b,d,t=sc.b,sc.d,sc.t
    b.polygon([(40,HY),(56,34),(66,28),(76,34),(90,48),(100,HY)],fill=hx('#7ea8b8'))
    d.polygon([(0,HY),(0,12),(5,17),(11,5),(17,15),(24,3),(30,11),(36,5),(42,17),(50,14),(58,28),(68,38),(78,HY)],fill=hx('#4e8a4c'))
    c='#9a8e7a';d.polygon([(19,44),(20,24),(24,5),(28,14),(31,28),(34,44)],fill=hx(c));d.polygon([(0,HY),(0,44),(16,41),(40,44),(62,45),(74,49),(82,HY)],fill=hx(c))
    # 코끼리바위: 주상절리 덩어리 + 코처럼 내려온 아치
    d.polygon([(92,HY),(91,46),(93,36),(97,27),(104,20),(114,15),(126,14),(136,18),(143,26),(146,38),(148,HY)],fill=hx(c))
    px=sc.L.load()
    for y in range(34,HY):
        for x in range(99,111):
            if ((x-104.5)/5.6)**2+((min(y,41)-41)/7)**2<=1:px[x,y]=(0,0,0,0)
    for x0,x1,y in((106,133,15),(102,112,20),(130,140,21)):
        for x in range(x0,x1):
            if x%3:t.point((x,y+(x%2)),fill=hx('#6aa858' if x%4 else '#4e8a4c'))
    t.point((97,33),fill=hx('#2a2622'));t.point((98,33),fill=hx('#2a2622'))
    d.polygon([(151,HY),(152,42),(155,33),(158,42),(159,HY)],fill=hx(c));boat(d,t,60,HY+1,'#e0a030')
    wave(sc,[(90,54),(112,54),(149,54),(88,52)]);gulls(sc,[(76,14),(86,8),(98,12),(150,12)]);return sc.render()
def hangang():
    sc=Scene(['#101638','#1a2250','#2a3468'],['#101838','#28366a','#40508a']);b,d,t=sc.b,sc.d,sc.t
    if not CUR['obj']:D.stars(sc,3,n=16,ymax=16)
    rnd=random.Random(3)
    for x,h,w,c in[(0,18,8,0),(9,30,7,1),(17,15,8,0),(26,26,6,1),(33,13,9,0),(112,15,8,0),(121,28,6,1),(128,42,8,2),(137,20,7,0),(145,32,7,1),(153,17,7,0)]:
        b.rectangle([x,HY-h,x+w,HY-1],fill=hx(['#28305e','#323c70','#54486a'][c]));ln(b,[x+w,HY-h,x+w,HY-1],'#1c2248')
        if h>27:b.line([x+w//2,HY-h-4,x+w//2,HY-h],fill=hx('#4a5488'));b.point((x+w//2,HY-h-5),fill=hx('#ff6050'))
        for wy in range(HY-h+2,HY-12,3):
            for wx in range(x+1,x+w,2):
                if rnd.random()<.6:b.point((wx,wy),fill=hx(rnd.choice(['#f8d878','#ffeab0','#a8c8f0'])))
    b.polygon([(36,HY),(50,42),(64,33),(78,29),(94,32),(108,41),(122,HY)],fill=hx('#234438'))
    d.polygon([(77,30),(78,17),(82,17),(83,30)],fill=hx('#e4e8f4'));ln(t,[81,18,82,30],'#a8b0c8');d.rectangle([73,12,87,16],fill=hx('#dfe4f0'));ln(t,[73,13,87,13],'#6cc8ff');ln(t,[73,14,87,14],'#3a90e0');d.rectangle([75,10,85,11],fill=hx('#b8c0d4'));d.line([80,-2,80,9],fill=hx('#e8e8f0'))
    for y in(0,3,6):t.point((80,y),fill=hx('#ff5a4a'))
    d.rectangle([0,41,W-1,43],fill=hx('#c4ccdc'));ln(t,[0,43,W-1,43],'#7a84a0');d.rectangle([0,48,W-1,49],fill=hx('#9aa4bc'))
    for x in range(10,W,28):d.rectangle([x,44,x+3,HY-1],fill=hx('#aab2c8'));ln(t,[x+3,44,x+3,HY-1],'#707a98')
    for x in range(2,W,7):t.point((x,39),fill=hx('#fff4c0'));t.point((x,40),fill=hx('#8a90a8'))
    for x,c in((20,'#ff6050'),(24,'#fff'),(66,'#fff'),(100,'#ff6050'),(134,'#fff')):R(t,x,40,x+2,40,'#ffffff' if c=='#fff' else c)
    C=['#ff5a6a','#ff9a40','#ffe050','#58e078','#50b8ff','#7a78ff','#d070ff']
    for x in range(1,W,2):
        c=C[min(6,x*7//W)]
        for k in range(13):
            q=x+int(k*k*.035);y=44+k
            if q<W and (k<9 or (x+k)%4<2):t.point((q,y),fill=hx(c if k%4 else '#ffffff'))
    for x in range(0,W,3):t.point((x,HY-1),fill=hx('#e8f4ff'))
    return sc.render()
# ---------------------------------------------------------------- 기존 9곳: 원래 그림 + 결·그림자·소품
def old(fn,extra=None):
    def f():
        if CUR['obj']:D.stars=lambda *a,**k:None
        CUR['extra']=extra;return fn()
    return f
_r=Scene.render
def render2(s):
    e=CUR.pop('extra',None)
    if e:e(s)
    return _r(s)
Scene.render=render2
def x_incheon(s):
    boat(s.d,s.t,70,HY+1,'#3a80c0')
    for x,c in((20,'#e05040'),(34,'#ffffff'),(86,'#3a70c0'),(128,'#f0c030'),(146,'#ffffff')):R(s.t,x,42,x+3,43,c)
def x_taean(s):
    wave(s,[(20,54),(80,54),(116,54),(149,54)]);boat(s.d,s.t,84,HY-1,'#7a4a3a','#7a4a3a') if False else None
def x_mokpo(s):boat(s.d,s.t,88,HY+1,'#e0a030')
def x_gn(s):
    for x in range(48,113,3):s.t.point((x,29),fill=hx('#f0c050'))
    for x in(60,68,76,84,92,100):R(s.t,x,37,x+5,37,'#8a2a24')
    man(s.t,80,41,'#3a70c0')
def x_ph(s):
    for x in range(78,131,3):s.t.point((x,30),fill=hx('#ffd070'))
    for x in(20,34,56):man(s.t,x,47,'#8a90c0')
def x_bs(s):
    for x in range(6,W,13):R(s.t,x,41,x+1,41,'#ff6a5a' if x%2 else '#fff6d0')
    boat(s.d,s.t,66,HY+1,'#6a70a0','#f0d070')
def x_ty(s):
    for x in(34,42,50,58,66,74):s.d.rectangle([x,50,x+2,51],fill=hx('#3a2418'))
    s.t.point((12,41),fill=hx('#ffb040'));s.t.point((10,42),fill=hx('#ff7030'));s.t.point((9,41),fill=hx('#ffd060'))
    for x,y in((102,24),(120,17),(150,34)):pine(s.d,x,y,6)
def x_ys(s):
    for x,c in((22,'#e05060'),(46,'#f0c050'),(50,'#6080c0')):man(s.t,x,47,c)
    wave(s,[(70,54),(154,54)])
def x_jj(s):
    man(s.t,45,50,'#3a70c0');wave(s,[(6,54),(43,54),(88,54)]);boat(s.d,s.t,118,HY+1,'#e06040')
# ---------------------------------------------------------------- 민물
def lake(sky,sea,dots=None):return Scene(sky,sea,dots=dots)
DAY=(['#8accf0','#aadcf4','#d0ecf8'],['#2c7480','#5a9ea4','#a0ccc4'],'#c4e8f8')
def hills(sc,back='#8fb4a8',front='#4f8c50',b1=None,f1=None):
    sc.b.polygon([(0,HY)]+(b1 or [(0,26),(20,16),(44,26),(66,13),(92,25),(116,12),(140,24),(160,17)])+[(160,HY)],fill=hx(back))
    if f1 is not False:sc.d.polygon([(0,HY)]+(f1 or [(0,38),(18,31),(38,40),(56,47),(66,HY)]),fill=hx(front))
def cable(t,x0,y0,x1,y1,sag,deck,c,hc,st=4):
    for x in range(x0,x1+1):
        u=(x-x0)/(x1-x0);y=int(y0+(y1-y0)*u+sag*4*u*(1-u));t.point((x,y),fill=hx(c))
        if x%st==0 and y<deck:ln(t,[x,y+1,x,deck],hc)
def chuncheon():
    sc=lake(*DAY);b,d,t=sc.b,sc.d,sc.t;hills(sc,f1=[(0,34),(16,26),(34,32),(50,42),(62,50),(70,HY)])
    d.polygon([(112,HY),(126,46),(142,38),(160,34),(160,HY)],fill=hx('#4f8c50'))
    d.rectangle([44,44,118,46],fill=hx('#eef2f4'))
    for x in range(46,118,7):R(t,x,45,x+4,45,'#8fdcec')
    for x in range(45,118,4):ln(t,[x,41,x,43],'#6a8494')
    ln(t,[44,41,118,41],'#a8bcc8')
    for x in(54,72,90,108):d.rectangle([x,47,x+2,HY-1],fill=hx('#b8c4cc'))
    d.ellipse([107,42,127,48],fill=hx('#eef2f4'));t.ellipse([110,43,124,46],fill=hx('#8fdcec'))
    # 쏘가리 상
    spr=["..........oo....",".........oOOOo..","....f...oOOeOOo.","...ff..oOOOOOOOo","..fff.oOsOOOwww.","..ffffOOOOsOww..",".ffffOOsOOOww...","...foOOOOOOw....","....oOsOOOwff...","....oOOOsww.ff..","....oOOOOw......","...oOsOOw.......","...oOOOw........","..ooOOo.........",".ooo.oo.........","ooo..ooo........","oo....oo........"]
    K={'o':'#a87a20','O':'#e0b43c','s':'#7a5214','w':'#f6e4a4','e':'#1a1408','f':'#c0902c'}
    for yy,row in enumerate(spr):
        for xx,ch in enumerate(row):
            if ch in K:d.point((79+xx,24+yy),fill=hx(K[ch]))
    d.rectangle([80,41,93,43],fill=hx('#8a8f98'))
    for x,c in((58,'#e05040'),(64,'#3a70c0'),(102,'#f0b030')):man(t,x,43,c)
    d.ellipse([20,52,34,55],fill=hx('#e0903a'));man(t,26,52,'#e05040');ln(t,[30,48,34,55],'#6a4a2a');gulls(sc,[(60,16),(70,12)]);return sc.render()
def paro():
    sc=lake(['#a8c8e4','#c0d8ec','#dce8f2'],['#23606e','#4c8c98','#94bcc0'],'#d0e0f0');b,d,t=sc.b,sc.d,sc.t
    hills(sc,'#90acc0','#3f7a4e',[(0,20),(18,10),(34,22),(54,6),(76,22),(98,8),(120,20),(142,5),(160,16)],[(0,30),(16,20),(34,28),(52,38),(68,48),(78,HY)])
    for x,y in((18,10),(54,6),(98,8),(142,5)):b.polygon([(x-5,y+4),(x,y),(x+5,y+4),(x+1,y+3),(x-2,y+5)],fill=hx('#f6faff'))
    d.polygon([(96,HY),(110,46),(126,36),(144,28),(160,32),(160,HY)],fill=hx('#3f7a4e'));d.polygon([(66,HY),(80,51),(100,52),(108,HY)],fill=hx('#4a8656'))
    # 물빛 유람선
    d.polygon([(56,49),(60,HY-1),(98,HY-1),(103,49)],fill=hx('#fafaf6'));d.rectangle([62,42,95,48],fill=hx('#fafaf6'))
    for x in range(64,94,5):R(t,x,44,x+3,46,'#7cc4e0')
    d.rectangle([68,37,86,41],fill=hx('#eef0f2'));R(t,70,38,84,39,'#7cc4e0');d.rectangle([60,41,97,42],fill=hx('#2f7ac0'));ln(t,[59,52,101,52],'#2f7ac0');d.line([77,31,77,36],fill=hx('#6a6a70'));t.polygon([(78,31),(83,32),(78,34)],fill=hx('#e04a3a'))
    for x in(65,72,90):man(t,x,41,'#e05040')
    gulls(sc,[(84,18),(92,24)],'#5a6a7a');return sc.render()
def yedang():
    sc=lake(['#94d0f0','#b4e0f4','#d8eff8'],['#3a7c74','#68a498','#acd0c0'],'#cceaf8');b,d,t=sc.b,sc.d,sc.t
    hills(sc,'#9cc0a8','#5a9450',[(0,40),(24,34),(50,40),(80,33),(110,40),(136,34),(160,38)],[(0,42),(14,38),(28,46),(36,HY)]);d.polygon([(126,HY),(136,46),(148,39),(160,41),(160,HY)],fill=hx('#5a9450'))
    # 예당호 출렁다리: 가운데 큰 주탑
    d.polygon([(76,HY-1),(79,3),(82,3),(85,HY-1),(82,HY-1),(80,16),(79,HY-1)],fill=hx('#fafafa'));ln(t,[82,5,84,HY-1],'#b8c0cc');d.rectangle([76,41,85,43],fill=hx('#e4e8ee'))
    for i in range(10):
        ln(t,[79,5+i,74-i*5,43],'#e8f0f4');ln(t,[82,5+i,87+i*5,43],'#e8f0f4')
    d.rectangle([22,44,140,45],fill=hx('#e06a3a'))
    for x in range(24,140,3):t.point((x,43),fill=hx('#fff0d8'))
    for x,c in((44,'#e05040'),(52,'#3a70c0'),(104,'#f0b030'),(116,'#e05040')):man(t,x,42,c)
    for x0 in(6,118):
        d.rectangle([x0+20,51,x0+36,HY-1] if x0<50 else [x0+2,51,x0+18,HY-1],fill=hx('#a87848'));a=x0+22 if x0<50 else x0+4;d.rectangle([a,46,a+9,50],fill=hx('#f0e4c8'));d.polygon([(a-2,46),(a+4,42),(a+11,46)],fill=hx('#4a8a5a'));R(t,a+2,47,a+3,50,'#6a4a30')
    gulls(sc,[(50,14),(110,20)]);return sc.render()
def chungju():
    sc=lake(*DAY);b,d,t=sc.b,sc.d,sc.t;hills(sc,'#94b8b0','#4f8c50',f1=[(0,30),(12,24),(28,34),(40,46),(46,HY)])
    c='#cfc2a8';d.polygon([(34,HY),(37,40),(42,24),(47,13),(52,8),(57,14),(61,11),(66,22),(71,34),(75,46),(78,HY)],fill=hx(c));d.polygon([(124,HY),(127,40),(132,27),(138,18),(143,14),(149,21),(154,30),(160,36),(160,HY)],fill=hx(c))
    for x,y,h in((46,18,6),(53,11,6),(62,14,6),(70,34,6),(40,38,6),(137,22,6),(144,17,6),(152,30,6)):pine(d,x,y,h)
    d.polygon([(80,49),(84,HY-1),(116,HY-1),(121,48)],fill=hx('#fafaf6'));d.rectangle([86,42,113,48],fill=hx('#fafaf6'))
    for x in range(88,112,4):R(t,x,44,x+2,46,'#7cc4e0')
    d.rectangle([84,40,115,41],fill=hx('#e06a3a'));ln(t,[83,52,119,52],'#e06a3a')
    for x,c in((90,'#3a70c0'),(97,'#e05040'),(106,'#f0b030')):man(t,x,39,c)
    d.line([112,33,112,39],fill=hx('#6a6a70'));gulls(sc,[(92,16),(104,22),(112,12)]);return sc.render()
def daecheong():
    sc=lake(['#f4c8a4','#f8dab8','#fcecd4'],['#4a7a88','#7aa4ac','#f0d8b8']);b,d,t=sc.b,sc.d,sc.t
    hills(sc,'#b0b4b0','#5a8a50',f1=[(0,34),(14,27),(30,33),(44,43),(54,HY)]);d.polygon([(110,HY),(122,44),(138,34),(152,30),(160,32),(160,HY)],fill=hx('#5a8a50'))
    # 아치 다리
    for off,c in((1,'#a83a30'),(0,'#e0584a')):
        for x in range(40,125):
            u=(x-40)/84;y=int(44-30*4*u*(1-u))+off;d.point((x,y),fill=hx(c));d.point((x,y+1),fill=hx(c))
            if x%7==0:ln(t,[x,y+3,x,43],'#f8d8c8')
    d.rectangle([24,44,140,46],fill=hx('#f0ece4'));ln(t,[24,46,140,46],'#a8a49c')
    for x in(40,122):d.rectangle([x,47,x+4,HY-1],fill=hx('#d8d4cc'))
    R(t,60,42,64,43,'#3a70c0');R(t,96,41,102,43,'#fafafa');R(t,97,42,101,42,'#7cc4e0')
    for i,x in enumerate(range(2,50,2)):ln(t,[x,HY-1,x+(i%3)-1,HY-4-(i*7)%4],'#c8b060' if i%2 else '#8a9a4a')
    d.polygon([(70,52),(73,HY-1),(89,HY-1),(92,52)],fill=hx('#7a5a3a'));man(t,80,52,'#3a70c0');ln(t,[82,49,96,42],'#5a3a20');gulls(sc,[(74,24),(84,30)],'#6a5a4a');return sc.render()
def andong():
    sc=Scene(['#141a44','#20285a','#323a70'],['#16204a','#2c3c70','#4a5a90']);b,d,t=sc.b,sc.d,sc.t
    if not CUR['obj']:D.stars(sc,8,n=22,ymax=22)
    b.ellipse([112,4,126,18],fill=hx('#fff6cc'));b.point((117,9),fill=hx('#e8dca8'));b.point((121,13),fill=hx('#e8dca8'))
    sc.b.polygon([(0,HY),(0,32),(26,24),(54,34),(84,26),(116,35),(140,26),(160,32),(160,HY)],fill=hx('#2a3a62'))
    d.polygon([(0,HY),(0,40),(12,37),(22,46),(28,HY)],fill=hx('#2e5a4a'));d.polygon([(136,HY),(144,46),(152,40),(160,41),(160,HY)],fill=hx('#2e5a4a'))
    d.rectangle([14,46,146,48],fill=hx('#a8744a'));ln(t,[14,46,146,46],'#d8a068')
    for x in range(16,146,4):ln(t,[x,42,x,45],'#8a5a38')
    ln(t,[14,42,146,42],'#c08a58')
    for x in range(22,146,12):d.rectangle([x,49,x+1,HY-1],fill=hx('#6a4630'));ln(t,[x-4,54,x+4,49],'#5a3a28')
    for x in range(18,146,10):t.point((x,41),fill=hx('#ffe89a'));t.point((x,40),fill=hx('#fff8d8'))
    R(t,66,31,94,41,'#ffcf70');pav(d,t,66,94,44,13)
    for x in(34,38,112):man(t,x,45,'#c04858')
    for x in range(18,146,5):
        for y in range(HY+3,HY+14,3):t.point((x+(y%2),y),fill=hx('#f0c868'))
    return sc.render()
def jangseong():
    sc=lake(*DAY);b,d,t=sc.b,sc.d,sc.t;hills(sc,'#94bca4','#4f8c50',f1=[(0,28),(14,20),(30,26),(40,40),(46,HY)]);d.polygon([(114,HY),(120,42),(132,26),(146,18),(160,24),(160,HY)],fill=hx('#4f8c50'))
    y='#f4c22e'
    for x in(36,120):
        d.polygon([(x-3,HY-1),(x-1,12),(x+1,12),(x+1,HY-1)],fill=hx(y));d.polygon([(x+3,HY-1),(x+3,12),(x+5,12),(x+7,HY-1)],fill=hx(y))
        for q in(18,28):d.rectangle([x,q,x+4,q+1],fill=hx(y))
        ln(t,[x+5,14,x+6,HY-1],'#c08a18')
    cable(t,39,13,121,13,24,44,'#e8a818','#f8e0a0',3);cable(t,14,38,36,13,2,44,'#e8a818','#f8e0a0');cable(t,124,13,146,36,2,44,'#e8a818','#f8e0a0')
    d.rectangle([14,45,146,46],fill=hx(y));ln(t,[14,47,146,47],'#a87818')
    for x,c in((56,'#e05040'),(62,'#3a70c0'),(84,'#ffffff'),(100,'#e05040')):man(t,x,44,c)
    gulls(sc,[(74,12),(84,18)]);return sc.render()
def gurye():
    sc=lake(['#a4d8f0','#c4e6f4','#e2f2f6'],['#3a8a8c','#6cb0ac','#b8dccc'],'#d4eef8');b,d,t=sc.b,sc.d,sc.t
    b.polygon([(0,HY),(0,24),(22,12),(44,20),(66,4),(86,14),(104,8),(130,22),(160,14),(160,HY)],fill=hx('#86a8b8'));b.polygon([(0,HY),(0,38),(30,28),(62,36),(94,26),(126,36),(160,30),(160,HY)],fill=hx('#6a9a7c'))
    d.polygon([(0,HY),(0,48),(50,49),(92,52),(110,HY)],fill=hx('#7cb458'));R(t,0,54,108,55,'#e8dab0')
    rnd=random.Random(6)
    for x0,y0,r in((8,34,11),(28,37,9),(48,40,8),(66,43,7),(82,46,5)):
        d.rectangle([x0-1,y0+4,x0+1,52],fill=hx('#6a4a3a'))
        for _ in range(16):
            a=rnd.random()*6.28;q=rnd.random()*r*.75;x,y=x0+math.cos(a)*q,y0+math.sin(a)*q*.7;s=r*.42;d.ellipse([x-s,y-s,x+s,y+s],fill=hx('#fbc8d8'))
        for _ in range(r*9):
            a=rnd.random()*6.28;q=rnd.random()*r*1.05;x,y=int(x0+math.cos(a)*q),int(y0+math.sin(a)*q*.75)
            if 0<=x<W and sc.L.getpixel((x,y))[:3]==hx('#fbc8d8')[:3]:t.point((x,y),fill=hx(rnd.choice(['#ffffff','#f4a4bc','#ffe4ec'])))
    for _ in range(26):t.point((rnd.randrange(10,120),rnd.randrange(30,64)),fill=hx('#ffd0de'))
    d.polygon([(124,HY),(130,52),(140,50),(152,52),(158,HY)],fill=hx('#b8b0a0'));man(t,138,49,'#4a7a4a');ln(t,[140,47,124,36],'#5a3a20');ln(t,[124,36,118,57],'#eef4f4');wave(sc,[(122,55)]);gulls(sc,[(110,16)]);return sc.render()
F='forest';RK='rock'
C={ # id:(이름, 함수, 설정)
'incheon':('인천대교',old(D.incheon,x_incheon),dict(cloud=[(30,16,9),(128,10,7)],taper=(14,14))),
'taean':('꽃지 할미·할아비바위',old(D.taean,x_taean),dict(tex=[(['#6a4436','#4a2e26'],RK,3)],kill=['#fff0a0'])),
'boryeong':('보령해저터널 · 대천항',boryeong,dict(tex=[(['#5f9c52'],F,2)],cloud=[(124,12,7)],taper=(5,8))),
'gunsan':('선유도 망주봉',gunsan,dict(tex=[(['#8c6660'],RK,5)],kill=['#fff0b0'],taper=(0,8))),
'mokpo':('유달산 해상케이블카',old(D.mokpo,x_mokpo),dict(tex=[(['#b8a888'],RK,4),(['#5a8a4a','#4a7a3e'],F,4)],cloud=[(96,36,6)],taper=(12,8))),
'wando':('완도타워',wando,dict(tex=[(['#467a54'],F,6)],kill=['#fff0c8'],taper=(10,8))),
'yeosu':('오동도 등대',old(D.yeosu,x_ys),dict(tex=[(['#2e5a3a'],F,7)],taper=(14,0))),
'namhae':('가천 다랭이마을',namhae,dict(tex=[(['#5e9a62'],F,8),(['#9a8a74'],RK,8)],cloud=[(134,28,7)],taper=(12,0))),
'tongyeong':('거북선 · 동피랑',old(D.tongyeong,x_ty),dict(tex=[(['#6a9a5a'],F,9)],cloud=[(20,18,8),(92,12,6)],taper=(0,10))),
'geoje':('바람의 언덕 · 해금강',geoje,dict(tex=[(['#b8a68c','#9a8a70'],RK,10),(['#7cbc5c'],'grass',10)],cloud=[(14,14,7),(140,12,6)],taper=(10,0))),
'busan':('광안대교',old(D.busan,x_bs),dict(taper=(14,14))),
'ulsan':('대왕암공원',ulsan,dict(tex=[(['#c4844e'],RK,11)],kill=['#fff4c0','#fff0b0'],taper=(10,0))),
'pohang':('영일대 해상누각',old(D.pohang,x_ph),dict(kill=['#f4f0c8','#1c2448'],taper=(14,14))),
'uljin':('등기산 스카이워크',uljin,dict(tex=[(['#4e8e4c'],F,12),(['#9a8a74'],RK,12)],cloud=[(60,12,7),(126,14,6)],taper=(12,0))),
'gangneung':('경포대',old(D.gangneung,x_gn),dict(tex=[(['#4a7a48'],F,13)],btex=[(['#a8bcd4'],RK,13)],taper=(18,18))),
'sokcho':('울산바위 · 영금정',sokcho,dict(tex=[(['#d8d0c0'],'column',14),(['#4a7e50'],F,14),(['#8a7862'],RK,14)],cloud=[(134,16,7)],taper=(10,0))),
'ulleung':('코끼리바위',ulleung,dict(tex=[(['#9a8e7a'],'column',15),(['#4e8a4c'],F,15)],cloud=[(120,8,6)],taper=(14,0))),
'jeju':('이호테우 말등대',old(D.jeju,x_jj),dict(btex=[(['#9aa8c0'],RK,16)],kill=['#fff4c0'],taper=(10,16))),
'hangang':('반포대교 달빛무지개분수',hangang,dict(btex=[(['#234438'],F,17)],taper=(14,14))),
'chuncheon':('의암호 스카이워크',chuncheon,dict(tex=[(['#4f8c50'],F,18)],btex=[(['#8fb4a8'],F,18)],cloud=[(36,14,7),(130,14,6)],taper=(28,28))),
'paro':('파로호 유람선',paro,dict(tex=[(['#3f7a4e','#4a8656'],F,19)],btex=[(['#90acc0'],RK,19)],taper=(28,28))),
'yedang':('예당호 출렁다리',yedang,dict(tex=[(['#5a9450'],F,20)],btex=[(['#9cc0a8'],F,20)],cloud=[(28,14,8),(126,12,6)],taper=(28,28))),
'chungju':('충주호 유람선 · 옥순봉',chungju,dict(tex=[(['#cfc2a8'],'column',21),(['#4f8c50'],F,21)],btex=[(['#94b8b0'],F,21)],cloud=[(96,8,6)],taper=(28,28))),
'daecheong':('대청호 회남 물길',daecheong,dict(tex=[(['#5a8a50'],F,22)],btex=[(['#b0b4b0'],F,22)],taper=(28,28))),
'andong':('월영교',andong,dict(tex=[(['#2e5a4a'],F,23)],btex=[(['#2a3a62'],F,23)],kill=['#fff6cc','#e8dca8'],taper=(20,20))),
'jangseong':('장성호 옐로우 출렁다리',jangseong,dict(tex=[(['#4f8c50'],F,24)],btex=[(['#94bca4'],F,24)],cloud=[(82,8,5)],taper=(28,28))),
'gurye':('섬진강 벚꽃길 · 지리산',gurye,dict(tex=[(['#b8b0a0'],RK,25),(['#7cb458'],'grass',25)],btex=[(['#86a8b8'],RK,25),(['#6a9a7c'],F,25)],taper=(20,28))),
}
def tall(im,seed):
    TH=320;Y0=176-HY;T=Image.new('RGBA',(W,TH));T.paste(im,(0,Y0));px=T.load();row=[im.getpixel((x,y)) for y in range(4) for x in range(W)];top=Counter(row).most_common(1)[0][0]
    dc=None;q=Counter(im.getpixel((x,2)) for x in range(0,W)).most_common(3)
    for v,_ in q:
        if v!=top and sum(v[:3])>sum(top[:3]) and sum(top[:3])>250:dc=v
    rnd=random.Random(seed)
    for yy in range(Y0):
        for x in range(W):px[x,yy]=top
        if dc and (yy-Y0)%4==2:
            for x in range((((yy-Y0)//4)%2)*2,W,4):px[x,yy]=dc
    if sum(top[:3])<200:
        for _ in range(int(Y0*W/260)):px[rnd.randrange(W),rnd.randrange(Y0)]=(232,232,255,255)
    sea=CUR['sea'];c0,c1=hx(sea[0]),hx(sea[1])
    for yy in range(Y0+H,TH):
        for x in range(W):px[x,yy]=c0
    r=8;y=Y0+H;gap=9
    while y<TH:
        for x in range(W):
            if (x+r*5)%(10+r*2)<4+r:px[x,y]=c1
        r+=1;gap+=1;y+=gap
    # 긴 화면에서 맨 윗줄·아랫줄을 늘려 채우므로 별이나 물결이 있으면 줄로 늘어남 → 비움
    for x in range(W):px[x,0]=top;px[x,TH-1]=c0
    return T
_i=Scene.__init__
def init(s,sky,sea,dots=None):CUR['sea']=sea;_i(s,sky,sea,dots)
Scene.__init__=init
def b64(im,n=0):
    b=io.BytesIO()
    if n:
        a=im.quantize(n,method=Image.FASTOCTREE if im.mode=='RGBA' else Image.MEDIANCUT,dither=0);a.save(b,'PNG',optimize=True)
    else:im.save(b,'PNG',optimize=True)
    return base64.b64encode(b.getvalue()).decode()
if __name__=='__main__':
    st=D.stars;out={};n=len(C);sh=Image.new('RGB',(170*5,((n+4)//5)*174),'white')
    for i,(k,(nm,fn,cfg)) in enumerate(C.items()):
        CUR.update(obj=False,cfg=cfg);D.stars=st;T=tall(fn().convert('RGBA'),k);CUR['obj']=True;O=fn();D.stars=st
        out[k]=[nm,b64(T.convert('RGB'),200),b64(O)]
        sh.paste(T.crop((0,113,160,193)).convert('RGB'),((i%5)*170,(i//5)*174));g=Image.new('RGBA',(160,80),(120,160,200,255));g.alpha_composite(O);sh.paste(g.convert('RGB'),((i%5)*170,(i//5)*174+84))
    json.dump(out,open('/home/claude/s2/lm/marks.json','w'),ensure_ascii=False);print({k:len(v[1])+len(v[2]) for k,v in out.items()},sum(len(v[1])+len(v[2]) for v in out.values()))
    sh.resize((sh.width*2,sh.height*2),0).save('/tmp/lm/marks.png')
