from PIL import Image,ImageDraw
exec(open('hug.py').read().split('outs=[]')[0])
O=(42,30,36);SK=(255,214,178);SKD=(234,176,140)
ch=Image.open('vetf.png').convert('RGBA');fi=Image.open('fish_dl.png').convert('RGBA')
bot={x:max([y for y in range(fi.height) if fi.getpixel((x,y))[3]>0] or [0]) for x in range(fi.width)}
W=60;cx=(W-30)//2;fx=(W-fi.width)//2;fy=18;H=fy+fi.height+5
h=Image.new('RGBA',(W,H));h.alpha_composite(ch,(cx,1));h.alpha_composite(fi,(fx,fy))
d=ImageDraw.Draw(h)
def hand(x,side):  # x = fish-local column; palm under belly, fingers curling up onto it
    by=fy+bot[x]
    X=fx+x
    # 손바닥(아래) 5x3 + 손가락 끝 2줄이 배 위로 살짝 올라옴
    d.rectangle([X-3,by-1,X+3,by+3],fill=O)
    d.rectangle([X-2,by,X+2,by+2],fill=SK)
    d.line([X-2,by+2,X+2,by+2],fill=SKD)
    # 소매: 손 바깥쪽에서 물고기 옆구리 쪽으로
    SL=(255,214,178)
    for i in range(4):
        sx=X-4-i if side<0 else X+4+i
        sy=by-i
        d.rectangle([sx-1,sy-1,sx+1,sy+2],fill=O)
    for i in range(4):
        sx=X-4-i if side<0 else X+4+i
        sy=by-i
        d.rectangle([sx,sy,sx,sy+1],fill=SL)
    d.rectangle([X-2,by,X+2,by+2],fill=SK);d.line([X-2,by+2,X+2,by+2],fill=SKD)
    for k in (-2,0,2):
        d.rectangle([X+k,by-2,X+k,by-1],fill=SK);d.point((X+k,by-3),fill=O)
# 다리·신발 (물고기 아래)
P=(90,90,90);R=(120,80,50)
ly=fy+fi.height-3
for lx in (cx+9,cx+16):
    d.rectangle([lx-1,ly,lx+5,ly+5],fill=O);d.rectangle([lx,ly,lx+4,ly+3],fill=P)
    d.rectangle([lx-1,ly+4,lx+5,ly+6],fill=O);d.rectangle([lx,ly+4,lx+4,ly+5],fill=R)
h.alpha_composite(fi,(fx,fy))
hand(17,-1);hand(30,1)
bg=bg_scene(64,30);dd=ImageDraw.Draw(bg);dd.rectangle([0,61,64,64],fill=(150,148,142));dd.line([0,61,64,61],fill=(196,194,188))
bg.alpha_composite(h,(2,62-H+1))
for sx,sy in[(8,22),(56,20),(52,30)]:
    for p,c in[((0,0),(255,250,200)),((-1,0),(255,240,150)),((1,0),(255,240,150)),((0,-1),(255,240,150)),((0,1),(255,240,150))]:dd.point((sx+p[0],sy+p[1]),fill=c)
big=bg.convert('RGB').resize((512,512),Image.NEAREST);big.save('hug_vet.png')
from PIL import ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s,index=1)
s=Image.new('RGB',(2*340+40,380),(245,245,245))
im=big.resize((300,300),Image.NEAREST);s.paste(im,(20,20))
m=Image.new('L',(300,300),0);ImageDraw.Draw(m).rounded_rectangle([0,0,299,299],radius=70,fill=255);s.paste(im,(360,20),m)
s.save('/home/claude/out/시즌2 아이콘 돌돔.png')
big.resize((1024,1024),Image.NEAREST).save('zoom.png')
