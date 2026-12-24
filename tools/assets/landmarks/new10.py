# 2026-12-25 전국 확장: 새 지역 명소 도트 10장 (첫 화면 160x320 + 낚시 화면 원경 160x80)
import sys,io,base64,json,math,random
sys.path.insert(0,'/home/claude/landmarks')
import draw as D
import numpy as np
from collections import Counter
from PIL import Image
D.K=1
W,H,HY,hx,Scene,pine,refl=D.W,D.H,D.HY,D.hx,D.Scene,D.pine,D.refl
FONT7='/tmp/na/galmuri7.ttf' # Galmuri7 (SIL OFL)
def gulls(sc,L,c='#ffffff'):
    for x,y in L: sc.t.line([x-2,y,x,y+1],fill=hx(c)); sc.t.line([x,y+1,x+2,y],fill=hx(c))
def light(d,t,x,base,h,c='#f4f4f4',cs='#c8ccd4',cap='#c03040'):
    d.polygon([(x-4,base),(x-2,base-h),(x+2,base-h),(x+4,base)],fill=hx(c)); d.polygon([(x+1,base),(x+1,base-h),(x+2,base-h),(x+4,base)],fill=hx(cs))
    d.rectangle([x-4,base-h-2,x+4,base-h-1],fill=hx('#4a4a5a')); d.rectangle([x-2,base-h-6,x+2,base-h-3],fill=hx('#fff08a')); d.polygon([(x-3,base-h-7),(x,base-h-10),(x+3,base-h-7)],fill=hx(cap))
def sokcho():
    sc=Scene(['#9cc8ee','#b8d8f4','#d8eaf8'],['#24588c','#4c84b8','#78acd8'],dots='#e8f4ff');b,d,t=sc.b,sc.d,sc.t
    b.polygon([(0,HY),(0,40),(24,34),(50,38),(80,32),(120,36),(160,30),(160,HY)],fill=hx('#8fa8c0'))
    # 울산바위: 톱니처럼 솟은 화강암
    P=[(18,48),(22,30),(26,24),(30,27),(33,17),(38,20),(41,12),(46,18),(50,14),(54,21),(59,15),(63,22),(68,19),(72,27),(77,25),(82,34),(88,48)]
    d.polygon(P,fill=hx('#d4ccbe'))
    for x,y0,y1 in[(26,27,42),(33,22,44),(38,24,38),(46,21,44),(54,24,42),(63,25,45),(72,30,44)]: t.line([x,y0,x+1,y1],fill=hx('#a49a8c'))
    for x,y in[(33,17),(41,12),(50,14),(59,15),(68,19)]: t.line([x-1,y+1,x+1,y+1],fill=hx('#ffffff')); t.point((x,y),fill=hx('#ffffff'))
    d.polygon([(0,HY),(0,46),(20,44),(50,45),(90,44),(108,50),(112,HY)],fill=hx('#4a7a50'))
    for x in(6,14,24,36,48,60,74,86,96): pine(d,x,50,7)
    # 영금정 해돋이정자
    d.polygon([(118,HY),(121,51),(128,48),(142,48),(150,51),(154,HY)],fill=hx('#7a6a58'))
    for x in(126,133,140,145): d.rectangle([x,37,x+1,47],fill=hx('#b03a2e'))
    d.rectangle([124,35,148,36],fill=hx('#3a8a6a')); d.polygon([(119,36),(124,31),(130,26),(142,26),(148,31),(153,36),(146,34),(126,34)],fill=hx('#3c4e5e'))
    d.rectangle([108,50,120,51],fill=hx('#c8c0b0'));gulls(sc,[(104,16),(112,20)]);return sc.render()
def uljin():
    sc=Scene(['#8cd0ee','#acdef4','#ccecf8'],['#1e78a0','#48a4c8','#80c8e0'],dots='#e4f8ff');b,d,t=sc.b,sc.d,sc.t
    d.polygon([(0,HY),(0,30),(12,25),(30,23),(44,27),(56,36),(64,46),(68,HY)],fill=hx('#4e8a4a')); d.polygon([(40,HY),(48,40),(58,40),(64,46),(68,HY)],fill=hx('#8a7a66'))
    for x,y in[(6,30),(36,27),(46,33)]: pine(d,x,y,8)
    light(d,t,21,24,11)
    # 등기산 스카이워크: 바다 위로 뻗은 다리
    d.rectangle([44,30,150,32],fill=hx('#e8ecf2')); 
    for x in range(46,150,4): t.line([x,27,x,29],fill=hx('#7a8a9c'))
    t.line([44,27,150,27],fill=hx('#9aa8b8'))
    for x in(76,104,132): d.polygon([(x-1,33),(x+2,33),(x+3,HY-1),(x-2,HY-1)],fill=hx('#c4ccd8'))
    d.ellipse([140,27,156,34],fill=hx('#dfe6ee')); d.rectangle([146,20,149,27],fill=hx('#6ab0d8'))
    for x in(80,96,120): t.rectangle([x,28,x+1,29],fill=hx('#e05040'))
    gulls(sc,[(90,14),(100,10),(70,18)]);return sc.render()
def ulsan():
    sc=Scene(['#f0a878','#f4c08c','#f8d8a4','#fce8b8'],['#2e6a94','#5a94b8','#f0c08c'],dots=None);b,d,t=sc.b,sc.d,sc.t
    b.ellipse([66,36,88,58],fill=hx('#fff4c0'))
    c,cs,ch='#b8794a','#8a5434','#d89a64'
    d.polygon([(0,HY),(0,36),(10,32),(20,36),(30,42),(36,HY)],fill=hx(c))
    for x in(4,12,20): pine(d,x,37,9)
    d.polygon([(44,HY),(46,44),(52,38),(58,42),(62,HY)],fill=hx(cs))
    d.polygon([(92,HY),(94,42),(99,33),(106,28),(111,20),(117,23),(122,15),(129,19),(134,28),(141,31),(147,40),(152,HY)],fill=hx(c))
    d.polygon([(122,HY),(124,34),(129,20),(134,28),(141,31),(147,40),(152,HY)],fill=hx(cs))
    for x0,y0,x1,y1 in[(99,36,103,44),(111,24,113,34),(107,36,111,48),(117,28,119,40)]: t.line([x0,y0,x1,y1],fill=hx(ch))
    # 대왕교 (철다리)
    d.rectangle([28,38,98,39],fill=hx('#e8ecf0'))
    for x in range(30,98,5): t.line([x,35,x,38],fill=hx('#6a6a78'))
    t.line([28,35,98,35],fill=hx('#6a6a78'))
    for i,w in enumerate([9,6,8,4,5]): t.line([77-w,HY+2+i*3,77+w,HY+2+i*3],fill=hx('#fff0b0'))
    gulls(sc,[(50,18),(58,14)],'#5a3a2a');return sc.render()
def geoje():
    sc=Scene(['#84c8f0','#a4d8f4','#c8eaf8'],['#1c7898','#48a4c0','#78c8dc'],dots='#def4ff');b,d,t=sc.b,sc.d,sc.t
    # 바람의 언덕
    d.polygon([(0,HY),(0,40),(16,34),(36,30),(56,31),(72,37),(86,46),(94,HY)],fill=hx('#74b45a')); d.polygon([(60,HY),(68,46),(80,45),(88,48),(94,HY)],fill=hx('#8a7a60'))
    for x,y in[(10,38),(24,34),(64,36)]: t.line([x,y,x+5,y-1],fill=hx('#9cd07a'))
    d.polygon([(38,31),(41,14),(49,14),(52,31)],fill=hx('#f0e8d8')); d.polygon([(46,31),(46,14),(49,14),(52,31)],fill=hx('#d0c4b0')); d.polygon([(39,14),(45,7),(51,14)],fill=hx('#a85a3a')); d.rectangle([44,25,46,30],fill=hx('#6a4024'))
    cx,cy=45,14
    for a in(20,110,200,290):
        r=math.radians(a);x,y=cx+15*math.cos(r),cy+15*math.sin(r);d.line([cx,cy,x,y],fill=hx('#6a4024'));nx,ny=-math.sin(r)*3,math.cos(r)*3
        d.polygon([(cx+4*math.cos(r),cy+4*math.sin(r)),(x,y),(x+nx,y+ny),(cx+4*math.cos(r)+nx,cy+4*math.sin(r)+ny)],fill=hx('#fffaf0'))
    # 해금강
    d.polygon([(104,HY),(107,40),(112,26),(118,18),(125,22),(129,33),(131,HY)],fill=hx('#a89880')); d.polygon([(120,HY),(121,30),(125,22),(129,33),(131,HY)],fill=hx('#7e6e5c'))
    d.polygon([(136,HY),(138,38),(143,29),(149,33),(154,44),(156,HY)],fill=hx('#a89880'))
    for x,y in[(114,24),(119,19),(125,24),(143,31),(148,34)]: pine(d,x,y,5)
    for x,y0,y1 in[(112,32,48),(117,28,50),(142,38,50)]: t.line([x,y0,x,y1],fill=hx('#867660'))
    gulls(sc,[(84,14),(92,18)]);return sc.render()
def namhae():
    sc=Scene(['#a4dcf0','#c0e8f4','#dcf2f8'],['#2484a4','#50acc4','#88d0dc'],dots='#eefaff');b,d,t=sc.b,sc.d,sc.t
    b.polygon([(0,HY),(0,24),(20,14),(40,20),(60,12),(86,24),(110,34),(130,HY)],fill=hx('#7aa890'))
    # 가천 다랭이논
    edge=lambda y:int(138-(HY-y)*1.9-(6*math.sin(y*.5)))
    cols=['#9cd05a','#7cb848','#c8dc60','#8cc850','#e8d458']
    y=26;i=0
    while y<HY-3:
        d.polygon([(0,y),(max(14,edge(y)-8),y+1),(edge(y+4),y+4),(0,y+4)],fill=hx(cols[i%5]));t.line([0,y+4,edge(y+4),y+4],fill=hx('#8a7a5a'));y+=5;i+=1
    d.polygon([(0,HY),(0,50),(120,50),(140,54),(142,HY)],fill=hx('#8a7a66'))
    for x,y,c in[(22,33,'#e06040'),(32,31,'#4080c0'),(40,35,'#e06040'),(28,38,'#e8a040'),(50,38,'#4080c0')]:
        d.rectangle([x,y,x+6,y+4],fill=hx('#f4f0e4'));d.polygon([(x-1,y),(x+3,y-3),(x+7,y)],fill=hx(c))
    for x,y in[(12,30),(62,36),(86,46)]: pine(d,x,y,6)
    d.polygon([(146,HY),(148,50),(153,47),(157,51),(158,HY)],fill=hx('#6a8a5a'))
    gulls(sc,[(118,18),(126,14)]);return sc.render()
def wando():
    sc=Scene(['#f4b49c','#f8ccac','#fce0c0'],['#4a5a90','#7a80a8','#f4c4ac'],dots=None);b,d,t=sc.b,sc.d,sc.t
    b.ellipse([112,34,126,48],fill=hx('#fff0c8')); b.polygon([(76,HY),(90,48),(106,44),(126,47),(142,43),(160,48),(160,HY)],fill=hx('#9a88a8'))
    d.polygon([(0,HY),(0,38),(16,30),(36,26),(56,30),(74,42),(88,HY)],fill=hx('#3e6a4c'))
    for x,y in[(8,35),(18,31),(54,31),(64,38)]: pine(d,x,y,7)
    # 완도타워
    d.polygon([(33,27),(35,8),(38,8),(40,27)],fill=hx('#e8e8f0'));d.rectangle([29,9,44,12],fill=hx('#d0d4e0'));d.rectangle([31,5,42,8],fill=hx('#5aa0c8'));d.rectangle([33,3,40,4],fill=hx('#e8e8f0'));d.line([36,-2,36,2],fill=hx('#d04030'))
    for x in range(31,43,2): t.point((x,6),fill=hx('#ffe8a0'))
    # 양식장 부표와 배
    for y,x0 in[(59,84),(62,78),(66,90)]:
        for x in range(x0,x0+60,6): t.point((x,y),fill=hx('#fff4e0'));t.point((x+1,y),fill=hx('#e06a3a'))
    d.polygon([(98,51),(101,55),(118,55),(121,51)],fill=hx('#f4f4f0'));d.rectangle([106,46,113,50],fill=hx('#4a80b0'))
    gulls(sc,[(70,14),(78,18)],'#5a4a5a');return sc.render()
def gunsan():
    sc=Scene(['#e87858','#f0946a','#f8b880','#fcd8a0'],['#8a4a58','#c0706a','#fcc890'],dots=None);b,d,t=sc.b,sc.d,sc.t
    b.ellipse([72,34,94,56],fill=hx('#fff0b0'))
    # 선유도 망주봉 두 봉우리
    d.polygon([(8,HY),(12,42),(20,26),(29,17),(37,18),(43,28),(48,40),(52,HY)],fill=hx('#7a5a58'));d.polygon([(30,HY),(34,30),(37,18),(43,28),(48,40),(52,HY)],fill=hx('#5a3e44'))
    d.polygon([(42,HY),(47,42),(53,32),(60,29),(66,38),(70,HY)],fill=hx('#7a5a58'));d.polygon([(58,HY),(60,29),(66,38),(70,HY)],fill=hx('#5a3e44'))
    for x,y in[(24,24),(33,18),(56,32)]: pine(d,x,y,5,'#4a4a3a','#34342c','#3a2420')
    for x0,y0,x1,y1 in[(22,30,20,46),(28,24,27,44),(52,38,51,50)]: t.line([x0,y0,x1,y1],fill=hx('#94706a'))
    # 고군산대교 (외줄 주탑)
    d.rectangle([96,45,159,46],fill=hx('#e8d8d0'));d.polygon([(124,HY-1),(128,12),(130,12),(130,HY-1)],fill=hx('#f4ece8'))
    for i in range(6): t.line([128,14+i*2,122-i*4,44],fill=hx('#b08a88')); t.line([129,14+i*2,135+i*4,44],fill=hx('#b08a88'))
    for x in(102,152): d.rectangle([x,47,x+1,HY-1],fill=hx('#c8b0a8'))
    for i,w in enumerate([9,6,8,5,4]): t.line([83-w,HY+2+i*3,83+w,HY+2+i*3],fill=hx('#fff0b0'))
    gulls(sc,[(104,20),(110,24)],'#5a2a2a');return sc.render()
def boryeong():
    sc=Scene(['#90ccf0','#b0dcf4','#d4eef8'],['#2f7488','#5a9cac','#94c8cc'],dots='#e6f6ff');b,d,t=sc.b,sc.d,sc.t
    from PIL import ImageFont
    R=lambda x0,y0,x1,y1,c:t.rectangle([x0,y0,x1,y1],fill=hx(c))
    # 멀리 원산도와 이어진 섬들
    b.polygon([(86,HY),(98,49),(110,46),(122,49),(134,45),(150,48),(160,46),(160,HY)],fill=hx('#8fb0ac'))
    # 산
    d.polygon([(0,HY),(0,9),(8,5),(22,2),(40,1),(56,3),(70,8),(80,17),(88,30),(95,44),(99,HY)],fill=hx('#5f9c52'))
    t.polygon([(76,16),(80,18),(88,31),(95,45),(98,HY-1),(86,HY-1),(84,34)],fill=hx('#4b8444'))
    rnd=random.Random(2)
    for _ in range(70):
        x,y=rnd.randrange(1,92),rnd.randrange(4,50)
        if sc.L.getpixel((x,y))[3]:t.line([x,y,x+1,y],fill=hx(rnd.choice(['#74b262','#508c48'])))
    for x,y,h in[(5,8,7),(14,6,7),(68,10,7),(77,18,7),(88,33,6)]: pine(d,x,y,h)
    # 콘크리트 정면 벽 (가운데가 살짝 높은 아치형)
    for x in range(3,82):
        y=int(13+((x-42)/39)**2*7);t.line([x,y,x,49],fill=hx('#dcd8cc'));t.point((x,y),fill=hx('#f6f3ea'));t.point((x,y-1),fill=hx('#3a3a40'))
    t.line([2,20,2,49],fill=hx('#3a3a40'));t.line([82,20,82,49],fill=hx('#3a3a40'))
    for y in(30,37,44):
        for x in range(3,82):
            if sc.top.getpixel((x,y))[:3]==(220,216,204):t.point((x,y),fill=hx('#c9c4b5'))
    # 간판
    R(15,15,69,24,'#1d4f91');R(15,15,69,15,'#3b78c4')
    f=ImageFont.truetype(FONT7,8);t.fontmode='1';w=t.textlength('보령해저터널',font=f);t.text((42-w/2+1,17),'보령해저터널',font=f,fill=(255,255,255,255))
    # 쌍굴
    def arch(cx,top,r,bot,c): t.pieslice([cx-r,top,cx+r,top+2*r],180,360,fill=hx(c));R(cx-r,top+r,cx+r,bot,c)
    for cx,vx in((24,27),(60,57)):
        arch(cx,26,14,49,'#8f8a7e');arch(cx,27,13,49,'#f1eee4');arch(cx,29,11,49,'#5b5148')
        for k,(r,c) in enumerate([(9,'#4a423c'),(7,'#3a3433'),(5,'#2a272b'),(3,'#17171d')]):
            x=round(cx+(vx-cx)*(k+1)/4);arch(x,30+k*2,r,49-k*2,c)
        # 바닥 도로
        t.polygon([(cx-11,49),(cx+11,49),(vx+3,42),(vx-3,42)],fill=hx('#55565e'))
        t.line([cx,49,vx,43],fill=hx('#f4f4ee'))
        # 천장 조명 두 줄
        for s0 in(-1,1):
            for q in(0,.4,.7,.9): t.point((round(cx+s0*6*(1-q)+(vx-cx)*q),round(32+6*q)),fill=hx('#ffe27a'))
        # 차로 신호 (초록)
        R(cx-1,27,cx+1,28,'#35c46a')
    # 두 입구 사이 기둥 벽, 소화전
    R(41,40,43,42,'#d8413a')
    # 앞 도로와 옹벽
    R(0,49,97,53,'#5f6068');R(0,49,97,49,'#8a8b92')
    for x in range(2,96,8): R(x,51,x+3,51,'#f7e07a')
    R(0,53,98,53,'#d9dade')
    for x in range(1,98,6): R(x,52,x,53,'#eceef2')
    d.rectangle([0,54,98,HY-1],fill=hx('#a9a59b'));t.rectangle([0,54,98,HY-1],fill=hx('#a9a59b'))
    for x in range(3,98,7): t.line([x,54,x,HY-1],fill=hx('#8d897f'))
    # 나오는 빨간 차, 들어가는 버스
    R(18,45,28,49,'#d8413a');R(20,42,26,45,'#d8413a');R(20,43,26,44,'#bfe4f4');R(18,47,19,47,'#fff3b0');R(27,47,28,47,'#fff3b0');R(19,50,20,50,'#22222a');R(26,50,27,50,'#22222a');R(17,44,17,49,'#22222a');R(29,44,29,49,'#22222a')
    R(72,43,94,50,'#f6f6f2');R(72,46,94,47,'#2f7ac0');R(74,44,92,45,'#7fc0dc')
    for x in(78,83,88): R(x,44,x,45,'#f6f6f2')
    for x in(76,89): R(x,50,x+2,52,'#22222a')
    t.line([72,42,94,42],fill=hx('#22222a'));t.line([95,43,95,50],fill=hx('#22222a'));t.line([71,43,71,50],fill=hx('#22222a'))
    # 대천항 등대와 낚싯배
    d.rectangle([134,51,158,HY-1],fill=hx('#a8a4a0'));light(d,t,147,50,20,'#e04a3a','#b03028','#f4f4f4')
    d.polygon([(105,50),(109,55),(125,55),(129,49)],fill=hx('#f8f8f4'));d.rectangle([111,44,119,49],fill=hx('#3a80c0'));t.rectangle([113,45,117,46],fill=hx('#cfeaf6'));d.line([115,37,115,43],fill=hx('#6a6a70'));t.line([108,53,126,53],fill=hx('#e04a3a'))
    gulls(sc,[(108,18),(118,24),(130,14)]);return sc.render()
def ulleung():
    sc=Scene(['#6cb8ec','#8cccf2','#b4e0f8'],['#0e4c84','#2e78b0','#60a8d4'],dots='#cceaff');b,d,t=sc.b,sc.d,sc.t
    d.polygon([(0,HY),(0,14),(8,20),(14,8),(20,18),(27,2),(34,16),(42,12),(50,24),(58,22),(66,36),(76,44),(82,HY)],fill=hx('#4a8048'))
    d.polygon([(26,HY),(24,30),(27,4),(34,18),(38,34),(44,HY)],fill=hx('#6a6a5e'))
    d.polygon([(0,HY),(0,46),(20,44),(48,46),(70,48),(84,HY)],fill=hx('#5a5650'))
    for x,y in[(6,24),(18,24),(46,26),(58,30)]: pine(d,x,y,6)
    # 코끼리바위 (공암)
    d.polygon([(98,HY),(98,38),(102,28),(110,22),(124,20),(134,24),(140,32),(142,42),(142,HY)],fill=hx('#7a7264'))
    d.polygon([(126,HY),(128,30),(134,24),(140,32),(142,42),(142,HY)],fill=hx('#5a5248'))
    d.polygon([(98,40),(95,42),(93,48),(94,HY),(98,HY)],fill=hx('#7a7264'))
    # 뚫린 구멍
    px=sc.L.load()
    for y in range(40,HY):
        for x in range(103,113):
            if y>=43 or 105<=x<=110: px[x,y]=(0,0,0,0)
    for x in range(114,140,4): t.line([x,28+(x%3),x-1,50],fill=hx('#948a78'))
    for x in(112,120,128): t.line([x-2,22,x+2,21],fill=hx('#5a9a50'))
    d.polygon([(150,HY),(151,46),(154,42),(157,47),(158,HY)],fill=hx('#5a5650'))
    gulls(sc,[(84,16),(92,12),(76,22)]);return sc.render()
def hangang():
    sc=Scene(['#141a40','#202858','#303a70'],['#121a40','#2a3a70','#40508a']);b,d,t=sc.b,sc.d,sc.t
    D.stars(sc,3,n=16,ymax=18)
    # 남산과 서울타워
    b.polygon([(40,HY),(52,42),(66,34),(80,30),(94,33),(108,42),(122,HY)],fill=hx('#1e3a34'))
    d.rectangle([78,16,81,31],fill=hx('#d8dcec'));d.rectangle([74,13,85,17],fill=hx('#8ab0f0'));d.line([79,0,79,12],fill=hx('#e06050'));t.point((79,1),fill=hx('#ff6050'))
    rnd=random.Random(3)
    for x,h,w in[(0,20,7),(8,28,6),(15,16,8),(24,24,6),(31,14,8),(114,16,7),(122,26,6),(129,34,6),(136,20,8),(145,30,6),(152,18,8)]:
        b.rectangle([x,HY-h,x+w,HY-1],fill=hx('#2a3260'))
        for wy in range(HY-h+2,HY-2,3):
            for wx in range(x+1,x+w,2):
                if rnd.random()<.55:b.point((wx,wy),fill=hx('#f0d070'))
    # 반포대교 달빛무지개분수
    d.rectangle([0,47,W-1,49],fill=hx('#b8c0d4'))
    for x in range(8,W,24): d.rectangle([x,50,x+2,HY-1],fill=hx('#8a92a8'))
    C=['#ff6a6a','#ffb050','#ffe860','#70e080','#60b0ff','#b080ff']
    for i,x in enumerate(range(3,W-2,3)):
        c=C[(x//27)%6]
        for k in range(7): t.point((x+(k*k)//18,49+k),fill=hx(c))
        for y in range(HY+1,HY+13,2): t.point((x+(y%2),y),fill=hx(c,150))
    for x in range(0,W,5): t.point((x,46),fill=hx('#fff0b0'))
    return sc.render()
ITEMS=[('sokcho','울산바위 · 영금정',sokcho,(10,0)),('uljin','등기산 스카이워크',uljin,(12,0)),('ulsan','대왕암공원',ulsan,(10,0)),('geoje','바람의 언덕 · 해금강',geoje,(10,0)),('namhae','가천 다랭이마을',namhae,(12,0)),('wando','완도타워',wando,(10,8)),('gunsan','선유도 망주봉',gunsan,(0,8)),('boryeong','보령해저터널 · 대천항',boryeong,(6,8)),('ulleung','코끼리바위',ulleung,(14,0)),('hangang','반포대교 달빛무지개분수',hangang,(14,14))]
KILL={'ulsan':['#fff4c0','#fff0b0'],'gunsan':['#fff0b0'],'wando':['#fff0c8']}
def tall(im,seed):
    TH=320;Y0=176-HY;T=Image.new('RGBA',(W,TH));T.paste(im,(0,Y0));px=T.load();top=Counter(im.getpixel((x,y)) for y in range(8) for x in range(W)).most_common(1)[0][0]
    dc=im.getpixel((0,2));dc=dc if dc!=top else None;rnd=random.Random(seed)
    for yy in range(Y0):
        for x in range(W):px[x,yy]=top
        if dc and (yy-Y0)%4==2:
            for x in range((((yy-Y0)//4)%2)*2,W,4):px[x,yy]=dc
    if sum(top[:3])<200:
        for _ in range(int(Y0*W/260)):px[rnd.randrange(W),rnd.randrange(Y0)]=(232,232,255,255)
    cs=Counter(im.getpixel((x,H-1)) for x in range(W)).most_common(2);c0=cs[0][0];c1=cs[1][0] if len(cs)>1 else c0
    for yy in range(Y0+H,TH):
        for x in range(W):px[x,yy]=c0
    r=8;y=Y0+H;gap=9
    while y<TH:
        for x in range(W):
            if (x+r*5)%(10+r*2)<4+r:px[x,y]=c1
        r+=1;gap+=1;y+=gap
    return T
def b64(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return base64.b64encode(b.getvalue()).decode()
full0=Scene.render
def objr(s):
    img=s.bg.copy();img.alpha_composite(s.back);img.alpha_composite(D.outline(s.L));img.alpha_composite(s.top);a=np.array(img);bg=np.array(s.bg);a[(a==bg).all(axis=2)]=0;return Image.fromarray(a)
out={};sheet=Image.new('RGBA',(170*5,2*330+2*90),(255,255,255,255))
st=D.stars
for i,(rid,nm,fn,E) in enumerate(ITEMS):
    Scene.render=full0;D.stars=st;T=tall(fn().convert('RGBA'),rid)
    Scene.render=objr;D.stars=lambda *a,**k:None;a=np.array(fn())
    for c in KILL.get(rid,[]):
        rgb=hx(c)[:3];m=(a[:,:,0]==rgb[0])&(a[:,:,1]==rgb[1])&(a[:,:,2]==rgb[2]);a[m]=0
    for side in(0,1):
        for k in range(E[side]):
            x=k if side==0 else 159-k;tp=56-int((k+1)*1.6);a[0:max(0,tp),x]=0
            if tp>0 and k%2==0:a[tp,x]=0
    O=Image.fromarray(a);out[rid]=[nm,b64(T),b64(O)]
    sheet.paste(T,((i%5)*170,(i//5)*330));bgc=Image.new('RGBA',(160,80),(120,160,200,255));bgc.alpha_composite(O);sheet.paste(bgc,((i%5)*170,660+(i//5)*90))
json.dump(out,open('/home/claude/s2/lm/new10.json','w'),ensure_ascii=False);sheet.resize((sheet.width*2,sheet.height*2),Image.NEAREST).save('/tmp/lm/new10.png')
print({k:len(v[1])+len(v[2]) for k,v in out.items()})
