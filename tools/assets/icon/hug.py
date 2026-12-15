import sys
from PIL import Image,ImageDraw,ImageFont
O=(42,30,36);SK=(255,214,178);SL=(70,140,220);SL2=(59,119,187)
def holder(fishfile,flip=False):
    ch=Image.open('basicf.png').convert('RGBA')   # 30x36
    fi=Image.open(fishfile).convert('RGBA')
    if flip: fi=fi.transpose(Image.FLIP_LEFT_RIGHT)
    W=max(60,fi.width+12);H=18+fi.height+2
    im=Image.new('RGBA',(W,H));cx=(W-30)//2
    im.alpha_composite(ch,(cx,1))
    fx=(W-fi.width)//2;fy=18
    im.alpha_composite(fi,(fx,fy))
    d=ImageDraw.Draw(im)
    # arms: from shoulders (cx+7,22)/(cx+22,22) down-out to hands on fish belly
    hl=(cx+2,fy+fi.height//2+1);hr=(cx+24,fy+fi.height//2+1)
    for (sx,hx_) in [(cx+8,hl),(cx+21,hr)]:
        pass
    for (x,y) in [hl,hr]:
        d.rectangle([x-1,y-1,x+4,y+4],fill=O);d.rectangle([x,y,x+3,y+3],fill=SK)
        d.point((x+1,y+3),fill=(234,176,140));d.point((x+2,y+3),fill=(234,176,140))
    return im
def bg_scene(size=64,hz=34):
    im=Image.new('RGBA',(size,size));d=ImageDraw.Draw(im)
    sky=[(52,102,196),(74,130,214),(104,161,230),(147,195,242),(201,228,247)]
    for i,c in enumerate(sky):d.rectangle([0,i*hz//5,size,(i+1)*hz//5],fill=c)
    sea=[(111,195,227),(74,166,212),(55,144,196),(43,125,179)]
    for i,c in enumerate(sea):d.rectangle([0,hz+i*(size-hz)//4,size,hz+(i+1)*(size-hz)//4],fill=c)
    d.line([0,hz,size,hz],fill=(200,235,248))
    for y in range(hz+3,size,4):
        for x in range((y*5)%9,size,9):d.line([x,y,x+2,y],fill=(225,242,252))
    for cx,cy in[(4,6),(44,12)]:
        d.rectangle([cx,cy,cx+12,cy+2],fill=(255,255,255));d.rectangle([cx+3,cy-2,cx+8,cy],fill=(255,255,255))
    return im
outs=[]
for fid,flip in [('cd',False),('dl',False),('by',False)]:
    h=holder(f'fish_{fid}.png',flip)
    bg=bg_scene(64,30)
    # pier
    d=ImageDraw.Draw(bg);d.rectangle([0,58,64,64],fill=(150,148,142));d.line([0,58,64,58],fill=(196,194,188))
    x=(64-h.width)//2
    # crop holder to fit 64
    bg.alpha_composite(h.crop((max(0,-x),0,h.width,h.height)) if x<0 else h,(max(0,x),62-h.height))
    # sparkles
    for sx,sy in[(8,22),(56,20),(52,30)]:
        d.point((sx,sy),fill=(255,250,200));d.point((sx-1,sy),fill=(255,240,150));d.point((sx+1,sy),fill=(255,240,150));d.point((sx,sy-1),fill=(255,240,150));d.point((sx,sy+1),fill=(255,240,150))
    big=bg.convert('RGB').resize((512,512),Image.NEAREST);big.save(f'hug_{fid}.png');outs.append(f'hug_{fid}.png')
s=Image.new('RGB',(512*3+40,512),(240,240,240))
for i,n in enumerate(outs):s.paste(Image.open(n),(i*532,0))
s.save('hsheet.png')
