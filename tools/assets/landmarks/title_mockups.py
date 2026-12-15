import sys, math, random
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/claude/landmarks')
import draw as D

K = 3
SW, SH = 160, 288
BLK = (24, 20, 28)
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
FBo = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(sz, f=FBo): return ImageFont.truetype(f, sz, index=1)

def hx(s):
    s = s.lstrip('#'); return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))

def box(d, x0, y0, x1, y1, fill=(248, 248, 240)):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=BLK)
    d.rectangle([x0+2, y0+2, x1-2, y1-2], outline=(120, 120, 136))

def scene1x(fn):
    return fn().resize((D.W, D.H), Image.NEAREST).convert('RGB')

def portrait_bg(fn, top=70):
    sc = scene1x(fn)
    im = Image.new('RGB', (SW, SH))
    # 하늘 위로 늘리기: 장면 왼쪽 위 8x8 무늬를 반복
    for y in range(top):
        for x in range(SW):
            im.putpixel((x, y), sc.getpixel((x % 8, (y - top) % 8)))
    im.paste(sc, (0, top))
    # 바다 아래로 늘리기
    seaA, seaB = sc.getpixel((3, 70)), None
    for y in range(top + 80, SH):
        for x in range(SW):
            r = (y - top - 56)
            im.putpixel((x, y), sc.getpixel((x, 64 + (y % 16))))
    return im

def logo(big, cx, y, sub=True, col=(255, 255, 255)):
    d = ImageDraw.Draw(big)
    f = F(60, FB)
    t = '보이흐피힝'
    w = d.textlength(t, font=f)
    d.text((cx - w/2 + 4, y + 5), t, font=f, fill=(24, 20, 28))
    d.text((cx - w/2, y), t, font=f, fill=col, stroke_width=4, stroke_fill=(24, 20, 28))
    if sub:
        f2 = F(30, FB); t2 = '전 국  탐 험'
        w2 = d.textlength(t2, font=f2)
        d.rounded_rectangle([cx - w2/2 - 18, y + 84, cx + w2/2 + 18, y + 128], 6, fill=(240, 120, 50), outline=(24, 20, 28), width=3)
        d.text((cx - w2/2, y + 86), t2, font=f2, fill=(255, 250, 230))

def text(big, x, y, t, sz=20, col=BLK, f=FBo, center=False, stroke=0, sf=(24, 20, 28)):
    d = ImageDraw.Draw(big); ff = F(sz, f)
    if center: x -= d.textlength(t, font=ff) / 2
    d.text((x, y), t, font=ff, fill=col, stroke_width=stroke, stroke_fill=sf)

def tabbar(im, big_cb):
    d = ImageDraw.Draw(im)
    d.rectangle([0, SH-22, SW, SH], fill=(248, 248, 240), outline=BLK)
    for i in range(4):
        box(d, 4 + i*39, SH-19, 38 + i*39, SH-4)
    def cb(big):
        for i, t in enumerate(['상점', '도감', '퀘스트', '설정']):
            text(big, (21 + i*39) * K, (SH-17) * K, t, 22, center=True)
    big_cb.append(cb)

def fisher(im, x, y, coat='#e05040'):
    d = ImageDraw.Draw(im)
    d.rectangle([x+2, y, x+7, y+2], fill=hx('#3060b0'))        # 털모자
    d.rectangle([x+2, y+3, x+7, y+6], fill=hx('#f8d0a8'))      # 얼굴
    d.point((x+3, y+4), fill=BLK); d.point((x+6, y+4), fill=BLK)
    d.rectangle([x+1, y+7, x+8, y+12], fill=hx(coat))          # 옷
    d.rectangle([x+2, y+13, x+3, y+15], fill=hx('#303848')); d.rectangle([x+6, y+13, x+7, y+15], fill=hx('#303848'))
    d.rectangle([x+1, y-1, x+8, y+15], outline=None)
    d.line([x+8, y+9, x+18, y-6], fill=hx('#6a4024'))          # 낚싯대
    d.line([x+18, y-6, x+22, y+14], fill=hx('#e8e8f0'))       # 줄
    d.rectangle([x+21, y+14, x+23, y+16], fill=hx('#ff4030'))  # 찌

# ---------- 한반도 지도
REG = [('인천', 126.6, 37.45, 'sun', 12), ('태안', 126.25, 36.75, 'cloud', 4), ('목포', 126.38, 34.8, 'rain', 7),
       ('강릉', 128.9, 37.75, 'snow', 9), ('포항', 129.37, 36.03, 'sun', 6), ('부산', 129.1, 35.15, 'moon', 23),
       ('통영', 128.43, 34.85, 'cloud', 5), ('여수', 127.66, 34.74, 'sun', 11), ('제주', 126.5, 33.45, 'wave', 18)]
COAST = [(126.55,38.9),(126.6,37.8),(126.65,37.4),(126.4,37.0),(126.1,36.75),(126.3,36.5),(126.55,36.2),(126.7,35.95),(126.45,35.6),(126.3,35.15),
         (126.4,34.8),(126.25,34.55),(126.5,34.3),(126.9,34.4),(127.35,34.5),(127.7,34.68),(128.0,34.88),(128.4,34.82),(128.65,35.0),(129.05,35.08),
         (129.35,35.45),(129.45,35.95),(129.57,36.08),(129.42,36.5),(129.38,37.0),(129.1,37.55),(128.7,38.05),(128.4,38.6),(128.3,38.9)]
def proj(lon, lat, ox, oy, k):
    return ox + (lon - 125.8) * k, oy + (38.9 - lat) * k * 1.18

def korea_map(im, ox, oy, k, big_cbs, labels=True, small=False):
    d = ImageDraw.Draw(im)
    pts = [proj(lo, la, ox, oy, k) for lo, la in COAST]
    land = Image.new('RGBA', im.size); ld = ImageDraw.Draw(land)
    ld.polygon(pts, fill=hx('#7ab858') + (255,))
    jx, jy = proj(126.55, 33.38, ox, oy, k)
    ld.ellipse([jx - .38*k, jy - .16*k*1.18, jx + .38*k, jy + .16*k*1.18], fill=hx('#7ab858') + (255,))
    for lo, la, r in [(130.87, 37.5, .07), (131.87, 37.24, .03)]:
        ux, uy = proj(lo, la, ox, oy, k); ld.ellipse([ux - max(1, r*k), uy - max(1, r*k), ux + max(1, r*k), uy + max(1, r*k)], fill=hx('#7ab858') + (255,))
    # 산줄기 (동쪽)
    if not small:
        rnd = random.Random(2)
        for i in range(60):
            t = rnd.random()
            lo = 128.9 - t * 1.6 + rnd.uniform(-.25, .25); la = 37.9 - t * 2.6 + rnd.uniform(-.15, .15)
            x, y = proj(lo, la, ox, oy, k)
            if land.getpixel((int(x), int(y)))[3]:
                ld.polygon([(x-2, y+1), (x, y-1), (x+2, y+1)], fill=hx('#4e8a3c') + (255,))
    land = D.outline(land)
    im.paste(land, (0, 0), land)
    out = []
    for name, lo, la, wx, n in REG:
        x, y = proj(lo, la, ox, oy, k); x, y = int(x), int(y)
        out.append((name, x, y, wx, n))
    return out

def wx_icon(d, x, y, kind):
    if kind == 'sun':
        d.ellipse([x, y, x+5, y+5], fill=hx('#ffd040'), outline=BLK)
    elif kind == 'moon':
        d.ellipse([x, y, x+5, y+5], fill=hx('#f4f0c0'), outline=BLK); d.rectangle([x+3, y+1, x+4, y+3], fill=hx('#f4f0c0'))
    elif kind in ('cloud', 'rain', 'snow'):
        d.ellipse([x, y+1, x+7, y+5], fill=hx('#f0f0f4'), outline=BLK)
        if kind == 'rain':
            for i in (1, 4, 6): d.point((x+i, y+7), fill=hx('#3070e0'))
        if kind == 'snow':
            for i in (1, 4, 6): d.point((x+i, y+7), fill=hx('#ffffff')); d.point((x+i, y+8), fill=hx('#a0b0d0'))
    elif kind == 'wave':
        d.line([x, y+4, x+2, y+2, x+4, y+4, x+6, y+2], fill=hx('#2060c0'), width=1)
        d.line([x, y+6, x+2, y+4, x+4, y+6, x+6, y+4], fill=hx('#ffffff'), width=1)

def sea_fill(im, y0, y1, a='#3a78b0', b='#5a98d0'):
    d = ImageDraw.Draw(im); d.rectangle([0, y0, SW, y1], fill=hx(a))
    for y in range(y0 + 2, y1, 5):
        for x in range((y * 3) % 10, SW, 10):
            d.line([x, y, x+3, y], fill=hx(b))

def finish(im, cbs):
    big = im.resize((SW*K, SH*K), Image.NEAREST)
    for cb in cbs: cb(big)
    return big

def fireworks_small(d, cx, cy, r, c):
    for j in range(12):
        a = 2*math.pi*j/12
        d.point((int(cx + math.cos(a)*r), int(cy + math.sin(a)*r)), fill=hx(c))
    d.point((cx, cy), fill=(255, 255, 255))

# ============ 1. 전국 지도
def screen_map():
    im = Image.new('RGB', (SW, SH)); cbs = []
    sea_fill(im, 0, SH)
    d = ImageDraw.Draw(im)
    regs = korea_map(im, 40, 60, 19.5, cbs)
    d = ImageDraw.Draw(im)
    for name, x, y, wx, n in regs:
        d.ellipse([x-3, y-3, x+3, y+3], fill=hx('#ff5a3a'), outline=BLK)
        d.point((x-1, y-1), fill=(255, 220, 200))
    bx, by = [r for r in regs if r[0] == '부산'][0][1:3]
    fireworks_small(d, bx + 6, by - 14, 4, '#ff70b0'); fireworks_small(d, bx + 14, by - 8, 3, '#70d0ff')
    # 라벨 칩 위치 (지도 밖 바다 쪽)
    LBL = {'인천': (-46, -6), '태안': (-46, -4), '목포': (-46, -2), '강릉': (8, -8), '포항': (8, -6), '부산': (8, 2),
           '통영': (-14, 10), '여수': (-44, 8), '제주': (14, -4)}
    for name, x, y, wx, n in regs:
        lx, ly = LBL[name]; lx += x; ly += y
        box(d, lx, ly, lx + 38, ly + 11)
        wx_icon(d, lx + 3, ly + 2, wx)
    # 위 제목, 아래 안내
    box(d, 6, SH - 50, SW - 7, SH - 27)
    tabbar(im, cbs)
    def cb(big):
        logo(big, SW*K/2, 18)
        for name, x, y, wx, n in regs:
            lx, ly = LBL[name]; lx += x; ly += y
            text(big, (lx + 13)*K, (ly + 0.6)*K, name, 20)
            text(big, (lx + 28)*K, (ly + 1.6)*K, f'{n}', 16, col=(200, 60, 40))
        text(big, SW*K/2, (SH-47)*K, '지역을 눌러 출항!', 26, center=True)
        text(big, SW*K/2, (SH-37)*K, '★ 토요일 밤 9시 부산 · 광안 불꽃 밤', 18, col=(200, 70, 40), center=True)
    cbs.insert(0, cb)
    return finish(im, cbs)

# ============ 2. 명소 슬라이드쇼
def screen_slide():
    im = portrait_bg(D.yeosu, top=96); cbs = []
    d = ImageDraw.Draw(im)
    for i in range(9):
        x = SW//2 - 36 + i*9
        d.rectangle([x, 186, x+4, 190], fill=hx('#ffd040') if i == 7 else hx('#f0f0f4'), outline=BLK)
    box(d, 30, 198, 130, 222, fill=hx('#ffd040'))
    box(d, 6, 228, SW-7, 260)
    tabbar(im, cbs)
    def cb(big):
        logo(big, SW*K/2, 40)
        text(big, SW*K/2, 166*K, '여수 · 오동도', 26, col=(255, 255, 255), center=True, stroke=3)
        text(big, SW*K/2, 201*K, '게임하기 ▶', 34, center=True, f=FB)
        text(big, 12*K, 231*K, '3초마다 다른 지역 명소로 바뀌어요', 20)
        text(big, 12*K, 242*K, '(9곳 순서대로, 지금 시간대 색으로)', 18, col=(90, 90, 110))
    cbs.insert(0, cb)
    return finish(im, cbs)

# ============ 3. 마지막에 간 지역
def screen_last():
    im = portrait_bg(D.busan, top=96); cbs = []
    d = ImageDraw.Draw(im)
    # 앞쪽 방파제 + 캐릭터
    d.rectangle([0, 196, SW, 206], fill=hx('#9a9aa8'), outline=BLK)
    for x in range(0, SW, 8): d.line([x, 197, x, 205], fill=hx('#7a7a88'))
    fisher(im, 70, 180)
    d = ImageDraw.Draw(im)
    box(d, 6, 214, SW-7, 260)
    d.rectangle([12, 236, SW-13, 256], fill=hx('#ffd040'), outline=BLK)
    box(d, 4, 4, 92, 18)
    wx_icon(d, 8, 8, 'moon')
    tabbar(im, cbs)
    def cb(big):
        logo(big, SW*K/2, 66)
        text(big, 17*K, 6*K, '부산 · 맑음 · 6℃ · 밤', 20)
        text(big, 12*K, 217*K, '어서 와요! 지난번 그 자리예요', 22)
        text(big, 12*K, 226*K, '부산 · 방파제 1채널 (5/8명)', 18, col=(90, 90, 110))
        text(big, SW*K/2, 238*K, '이어서 낚시하기 ▶', 30, center=True, f=FB)
    cbs.insert(0, cb)
    return finish(im, cbs)

# ============ 4. 1번+3번 섞기 (내 지역 배경 + 전국 지도 버튼)
def screen_mix():
    im = portrait_bg(D.jeju, top=96); cbs = []
    d = ImageDraw.Draw(im)
    d.rectangle([0, 196, SW, 206], fill=hx('#9a9aa8'), outline=BLK)
    for x in range(0, SW, 8): d.line([x, 197, x, 205], fill=hx('#7a7a88'))
    fisher(im, 96, 180, coat='#3a9a6a')
    d = ImageDraw.Draw(im)
    box(d, 4, 4, 92, 18); wx_icon(d, 8, 9, 'wave')
    # 미니 전국 지도 카드
    box(d, 6, 212, 62, 262, fill=hx('#3a78b0'))
    sub = Image.new('RGB', (52, 46)); sea_fill(sub, 0, 46)
    sd_regs = korea_map(sub, -1, 2, 7.2, [], small=True)
    sd = ImageDraw.Draw(sub)
    for name, x, y, wx, n in sd_regs:
        c = '#ffd040' if name == '제주' else '#ff5a3a'
        sd.rectangle([x-1, y-1, x+1, y+1], fill=hx(c), outline=BLK if name == '제주' else None)
    im.paste(sub, (8, 214))
    d = ImageDraw.Draw(im)
    box(d, 66, 212, SW-7, 262)
    d.rectangle([71, 240, SW-12, 257], fill=hx('#ffd040'), outline=BLK)
    tabbar(im, cbs)
    def cb(big):
        logo(big, SW*K/2, 66)
        text(big, 17*K, 6*K, '제주 · 파도 높음 · 9℃', 20)
        text(big, 34*K, 252*K, '전국 지도', 18, col=(255, 255, 255), center=True, stroke=3)
        text(big, 71*K, 215*K, '제주 · 방파제 2채널', 20)
        text(big, 71*K, 224*K, '파도 높음 · 대물 2배!', 18, col=(200, 70, 40))
        text(big, (66 + SW - 7)/2*K, 242*K, '이어서 낚시 ▶', 26, center=True, f=FB)
    cbs.insert(0, cb)
    return finish(im, cbs)

if __name__ == '__main__':
    items = [('① 전국 지도', '지역 고르기와 첫 화면이 하나로', screen_map()),
             ('② 명소 슬라이드쇼', '9곳 명소가 돌아가며 바뀜', screen_slide()),
             ('③ 마지막에 간 지역', '내 지역 + 실제 날씨·시간', screen_last()),
             ('④ ①+③ 섞기', '내 지역 배경 + 전국 지도 버튼', screen_mix())]
    PW, PH, G, LAB = SW*K, SH*K, 24, 90
    sheet = Image.new('RGB', (4*PW + 5*G, PH + LAB + 2*G), (30, 28, 40))
    sd = ImageDraw.Draw(sheet)
    for i, (t, s, img) in enumerate(items):
        x = G + i*(PW + G)
        sheet.paste(img, (x, G + LAB))
        sd.rectangle([x-3, G+LAB-3, x+PW+2, G+LAB+PH+2], outline=(240, 240, 248), width=3)
        sd.text((x, G), t, font=F(34, FB), fill=(255, 220, 120))
        sd.text((x, G + 46), s, font=F(24), fill=(230, 230, 240))
        img.save(f'/home/claude/landmarks/첫화면_{i+1}.png')
    sheet.save('/home/claude/landmarks/첫화면 시안 4종.png')
    print('ok')
