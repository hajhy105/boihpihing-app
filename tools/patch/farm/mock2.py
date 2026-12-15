exec(open('mock.py').read().split('# ---------- 화면 1')[0])
from PIL import Image,ImageDraw
# ---------- 화면 A: 채널에서 다른 유저 카드
im=Image.new('RGB',(SW,SH));sky_sea(im,70);d=ImageDraw.Draw(im);cbs=[]
d.rectangle([0,250,SW,SH],fill=hx('#9a988f'));d.line([0,250,SW,250],fill=hx('#c4c2bc'))
for i,(x,lk) in enumerate([(14,'basicn'),(66,'vetn'),(118,'captainn')]):
    try:
        a=Image.open(f'/home/claude/icon2/{lk}.png').convert('RGBA')
    except: a=Image.open('/home/claude/icon2/basicn.png').convert('RGBA')
    im.paste(a,(x,216),a)
d=ImageDraw.Draw(im)
# 선택 표시
d.rectangle([64,212,98,254],outline=hx('#ffd23f'))
T.box(d,10,40,150,206,fill=hx('#fff8e6'))
f=Image.open('/home/claude/icon2/vetf.png').convert('RGBA');im.paste(f,(18,48),f)
def cbA(big):
    T.text(big,54*K,48*K,'바다사나이',24,f=T.FB)
    T.text(big,54*K,60*K,'통영 · 삼덕항 방파제 1채널',15,col=hx('#4a5566'))
    T.text(big,54*K,70*K,'베테랑 조사 · 시마나 라디우스 +3',15,col=hx('#4a5566'))
    T.text(big,18*K,90*K,'최대어  돌돔 4.2kg (5짜)',18)
    T.text(big,18*K,102*K,'도감  9지역 중 4지역 · 61종',18)
    T.text(big,18*K,114*K,'양식장  통영 가두리 Lv.3 · 여수 Lv.1',18,col=hx('#2f6fb0'))
cbs.append(cbA)
for i,(t,c) in enumerate([('친구 추가','#ffffff'),('양식장 구경','#7cc8f0')]):
    x=16+i*66;T.box(d,x,128,x+62,146,fill=hx(c))
def cbB(big):
    for i,t in enumerate(['친구 추가','양식장 구경 ▶']):T.text(big,(47+i*66)*K,131*K,t,18,center=True)
cbs.append(cbB)
T.box(d,16,152,144,198,fill=hx('#ffffff'))
cbs.append(lambda big:T.text(big,80*K,165*K,'손인사 · 최고 · 대박 · ㅋㅋ',20,center=True))
cbs.append(lambda big:T.text(big,80*K,184*K,'이모티콘 보내기',14,col=hx('#8a94a2'),center=True))
cbs.append(lambda big:T.text(big,80*K,22*K,'채널에서 다른 사람을 누르면',18,col=hx('#ffffff'),center=True,stroke=3))
bA=T.finish(im,cbs)
# ---------- 화면 B: 남의 양식장 구경
im=Image.new('RGB',(SW,SH));sky_sea(im,52);d=ImageDraw.Draw(im);cbs=[]
T.box(d,4,4,156,22,fill=hx('#f8f8f0'))
cbs.append(lambda big:T.text(big,10*K,6*K,'바다사나이 님의 양식장 (구경 중)',20))
T.box(d,4,26,156,40,fill=hx('#ffffff'))
cbs.append(lambda big:T.text(big,80*K,28*K,'통영 가두리 Lv.3   |   여수 Lv.1',17,center=True,col=hx('#2f6fb0')))
raft(d,10,60,140);hut(d,120,46)
cage(d,12,66,34,24,8,'#30303a');cage(d,50,66,34,24,10,'#d05060');cage(d,88,66,34,24,6,'#30303a')
raft(d,10,92,140)
cage(d,12,98,34,24,9,'#5a6a80');cage(d,50,98,34,24,5,'#d05060')
d.rectangle([88,98,122,122],fill=hx('#3a78b0'),outline=hx('#9ab4c8'))
raft(d,10,124,140)
d.rectangle([128,66,134,90],fill=hx('#c8ccd2'),outline=BLK);d.rectangle([126,62,136,67],fill=hx('#e04030'),outline=BLK)
def cbC(big):
    for (x,y,t,g) in [(12,66,'우럭',.9),(50,66,'참돔',.6),(88,66,'우럭',.3),(12,98,'농어',.75),(50,98,'참돔',1.0)]:
        T.text(big,(x+2)*K,(y+1)*K,t,15,col=hx('#ffffff'),stroke=3)
        dd=ImageDraw.Draw(big);bx,by=(x+1)*K,(y+20)*K
        dd.rectangle([bx,by,bx+32*K,by+3*K],fill=(20,30,40));dd.rectangle([bx,by,bx+int(32*K*g),by+3*K],fill=(80,200,110) if g<1 else (255,200,60))
    T.text(big,105*K,107*K,'빈 칸',15,col=hx('#e0f0ff'),center=True)
cbs.append(cbC)
T.box(d,4,132,156,190,fill=hx('#fff8e6'))
def cbD(big):
    T.text(big,10*K,135*K,'가두리 5칸 · 양식 중 37마리',19)
    T.text(big,10*K,146*K,'설비: 자동 급이기 · 산소 공급기 Lv.2 · 그물 Lv.2',14,col=hx('#4a5566'))
    T.text(big,10*K,156*K,'지금까지 출하  우럭 120마리 · 참돔 44마리',14,col=hx('#4a5566'))
    T.text(big,10*K,168*K,'구경만 할 수 있어요 (먹이·출하·낚시는 주인만)',14,col=hx('#c04030'))
cbs.append(cbD)
T.box(d,4,196,156,214,fill=hx('#ffd23f'))
cbs.append(lambda big:T.text(big,80*K,199*K,'멋진 양식장이에요! (응원 12)',18,center=True))
T.box(d,4,218,156,236,fill=hx('#ffffff'))
cbs.append(lambda big:T.text(big,80*K,221*K,'← 내 양식장으로',18,center=True))
bB=T.finish(im,cbs)
W=bA.width*2+60;out=Image.new('RGB',(W,bA.height+80),(26,22,34))
out.paste(bA,(20,60));out.paste(bB,(bA.width+40,60))
T.text(out,20,8,'① 다른 유저 정보 카드',36,col=(255,210,63),f=T.FB)
T.text(out,bA.width+40,8,'② 그 유저의 양식장 구경',36,col=(255,210,63),f=T.FB)
out.save('/home/claude/out/양식장 구경 시안.png')
