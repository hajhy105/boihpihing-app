import sys,random
sys.path.insert(0,'/home/claude/landmarks')
import title_mockups as T
from PIL import Image,ImageDraw
hx=T.hx;BLK=T.BLK;SW,SH,K=T.SW,T.SH,T.K
def sky_sea(im,hz):
    d=ImageDraw.Draw(im)
    for i,c in enumerate(['#3466c4','#4a82d6','#68a1e6','#93c3f2','#c9e4f7']):d.rectangle([0,i*hz//5,SW,(i+1)*hz//5],fill=hx(c))
    T.sea_fill(im,hz,SH,'#2f78a8','#5aa2cf')
    d.line([0,hz,SW,hz],fill=hx('#c8ecf8'))
    # islands
    d.polygon([(0,hz),(14,hz-8),(30,hz-10),(48,hz-4),(60,hz)],fill=hx('#4e7a5a'))
    d.polygon([(110,hz),(126,hz-6),(150,hz-7),(160,hz-3),(160,hz)],fill=hx('#5a8a64'))
def cage(d,x,y,w,h,fish,col):
    # 가두리: 노란 부표 테두리 + 그물 + 물고기 그림자
    d.rectangle([x,y,x+w,y+h],fill=hx('#2a6a98'))
    for gx in range(x+2,x+w,4):d.line([gx,y+1,gx,y+h-1],fill=hx('#3e86b4'))
    for gy in range(y+2,y+h,4):d.line([x+1,gy,x+w-1,gy],fill=hx('#3e86b4'))
    d.rectangle([x,y,x+w,y+h],outline=hx('#e8c040'))
    d.rectangle([x-1,y-1,x+w+1,y+h+1],outline=BLK)
    for bx in range(x,x+w+1,6):d.rectangle([bx-1,y-1,bx+1,y+1],fill=hx('#f0d050'))
    r=random.Random(x*7+y)
    for i in range(fish):
        fx=x+3+r.randrange(w-8);fy=y+3+r.randrange(h-6)
        d.rectangle([fx,fy,fx+4,fy+1],fill=hx(col));d.point((fx+5,fy),fill=hx(col))
def raft(d,x,y,w):
    d.rectangle([x,y,x+w,y+3],fill=hx('#8a6a44'),outline=BLK)
def hut(d,x,y):
    d.rectangle([x,y,x+18,y+12],fill=hx('#e8e2d0'),outline=BLK)
    d.polygon([(x-2,y),(x+9,y-7),(x+20,y)],fill=hx('#2f5fa8'),outline=BLK)
    d.rectangle([x+3,y+4,x+7,y+8],fill=hx('#5a7aa8'));d.rectangle([x+11,y+5,x+15,y+12],fill=hx('#8a6a44'))
# ---------- 화면 1: 양식장
im=Image.new('RGB',(SW,SH));sky_sea(im,52);d=ImageDraw.Draw(im)
cbs=[]
# 위 칩
T.box(d,4,4,156,22,fill=hx('#f8f8f0'))
def cb_top(big):
    T.text(big,10*K,6*K,'통영 가두리 양식장 · Lv.2',22,col=BLK)
    T.text(big,108*K,7*K,'1,240',20,col=hx('#b07a00'))
cbs.append(cb_top)
# 뗏목+가두리 2x2 + 관리사
raft(d,10,60,140)
hut(d,120,46)
cage(d,12,66,34,24,6,'#30303a');cage(d,50,66,34,24,9,'#d05060');cage(d,88,66,34,24,4,'#5a6a80')
raft(d,10,92,140)
cage(d,12,98,34,24,7,'#30303a')
d.rectangle([50,98,84,122],fill=hx('#3a78b0'),outline=hx('#9ab4c8'))
d.rectangle([88,98,122,122],fill=hx('#3a78b0'),outline=hx('#9ab4c8'))
raft(d,10,124,140)
# 자동 급이기 기둥
d.rectangle([128,66,134,90],fill=hx('#c8ccd2'),outline=BLK);d.rectangle([126,62,136,67],fill=hx('#e04030'),outline=BLK)
def cb_cage(big):
    for (x,y,t,s,g) in [(12,66,'우럭',"18마리",.82),(50,66,'참돔',"24마리",.45),(88,66,'농어',"10마리",.2),(12,98,'우럭',"15마리",1.0)]:
        T.text(big,(x+2)*K,(y+1)*K,t,15,col=hx('#ffffff'),stroke=3)
        dd=ImageDraw.Draw(big);bx,by=(x+1)*K,(y+20)*K
        dd.rectangle([bx,by,bx+32*K,by+3*K],fill=(20,30,40));dd.rectangle([bx,by,bx+int(32*K*g),by+3*K],fill=(80,200,110) if g<1 else (255,200,60))
    T.text(big,67*K,108*K,'+ 빈 칸',15,col=hx('#e0f0ff'),center=True)
    T.text(big,105*K,104*K,'잠김',14,col=hx('#e0f0ff'),center=True);T.text(big,105*K,113*K,'Lv.3',13,col=hx('#e0f0ff'),center=True)
    T.text(big,29*K,110*K,'출하!',18,col=hx('#ffe060'),center=True,stroke=3)
cbs.append(cb_cage)
# 정보 상자
T.box(d,4,132,156,196,fill=hx('#fff8e6'))
def cb_info(big):
    T.text(big,10*K,135*K,'참돔 가두리 · 24마리',20)
    T.text(big,10*K,145*K,'평균 0.6kg → 출하 1.2kg (45%)',16,col=hx('#4a5566'))
    T.text(big,10*K,153*K,'먹이 3시간 전 · 다음 먹이까지 성장 ×1.0',15,col=hx('#4a5566'))
    T.text(big,10*K,163*K,'자동 급이기  산소 공급기 Lv.1',15,col=hx('#2f6fb0'))
    T.text(big,10*K,174*K,'수온 17℃ · 통영 실제 바다 날씨',15,col=hx('#4a5566'))
cbs.append(cb_info)
# 버튼 4개
labels=[('먹이 주기','#ffd23f'),('치어 사기','#ffffff'),('잡은 고기 넣기','#ffffff'),('설비','#ffffff')]
for i,(t,c) in enumerate(labels):
    x=4+(i%2)*77;y=200+(i//2)*22
    T.box(d,x,y,x+75,y+19,fill=hx(c))
def cb_btn(big):
    for i,(t,c) in enumerate(labels):
        x=4+(i%2)*77;y=200+(i//2)*22
        T.text(big,(x+37)*K,(y+3)*K,t,18,center=True)
cbs.append(cb_btn)
T.box(d,4,246,156,264,fill=hx('#7cc8f0'))
cbs.append(lambda big:T.text(big,80*K,249*K,'가두리에서 낚시하기 ▶',20,center=True))
b1=T.finish(im,cbs)
# ---------- 화면 2: 가두리 낚시
im=Image.new('RGB',(SW,SH));sky_sea(im,60);d=ImageDraw.Draw(im);cbs=[]
T.box(d,4,4,156,22,fill=hx('#f8f8f0'))
cbs.append(lambda big:T.text(big,10*K,6*K,'통영 가두리 낚시 · 내 양식장',20))
# far cages
for i,x in enumerate([20,70,118]):
    d.rectangle([x,96,x+30,104],fill=hx('#2a6a98'),outline=hx('#e8c040'))
    for bx in range(x,x+31,6):d.rectangle([bx-1,95,bx+1,97],fill=hx('#f0d050'))
# near cage (big) bottom
d.rectangle([0,190,SW,250],fill=hx('#245e8a'))
for gx in range(0,SW,6):d.line([gx,190,gx,250],fill=hx('#3a7aa8'))
for gy in range(194,250,6):d.line([0,gy,SW,gy],fill=hx('#3a7aa8'))
r=random.Random(3)
for i in range(14):
    fx=r.randrange(10,150);fy=r.randrange(196,244);c=r.choice(['#30303a','#d05060'])
    d.rectangle([fx,fy,fx+6,fy+2],fill=hx(c));d.point((fx+7,fy+1),fill=hx(c))
# raft foreground
d.rectangle([0,250,SW,262],fill=hx('#8a6a44'),outline=BLK)
for x in range(0,SW,12):d.line([x,251,x,261],fill=hx('#6a4c2c'))
for bx in range(0,SW,10):d.rectangle([bx,188,bx+4,191],fill=hx('#f0d050'),outline=BLK)
# angler (back view sprite)
a=Image.open('/home/claude/icon2/basicn.png').convert('RGBA')
im.paste(a,(30,214),a)
d=ImageDraw.Draw(im)
d.line([52,230,96,150],fill=hx('#2b2c33'),width=1);d.line([96,150,104,214],fill=hx('#e8e8f0'))
d.rectangle([103,213,105,216],fill=hx('#ff4030'))
# bite exclamation
T.box(d,98,196,110,208,fill=hx('#ffffff'))
cbs.append(lambda big:T.text(big,104*K,196*K,'!',28,col=hx('#e03030'),center=True))
T.box(d,4,26,156,58,fill=hx('#fff8e6'))
def cb2(big):
    T.text(big,10*K,29*K,'가두리 안: 우럭 18 · 참돔 24',17)
    T.text(big,10*K,39*K,'가두리 밖: 자연산 우럭·노래미·도다리가 사료 냄새에 모여요',13,col=hx('#4a5566'))
    T.text(big,10*K,48*K,'내 양식 물고기를 낚으면 그 칸 마릿수가 줄어요',13,col=hx('#c04030'))
cbs.append(cb2)
b2=T.finish(im,cbs)
W=b1.width*2+60;out=Image.new('RGB',(W,b1.height+80),(26,22,34))
out.paste(b1,(20,60));out.paste(b2,(b1.width+40,60))
T.text(out,20,8,'① 양식장 (통영 해상 가두리)',36,col=(255,210,63),f=T.FB)
T.text(out,b1.width+40,8,'② 내 가두리에서 낚시',36,col=(255,210,63),f=T.FB)
out.save('/home/claude/out/양식장 시안.png')
