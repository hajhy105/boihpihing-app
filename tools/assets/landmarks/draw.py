import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, HY = 160, 80, 56
K = 3
BLK = (24, 20, 28, 255)

def hx(s, a=255):
    s = s.lstrip('#'); return (int(s[0:2],16), int(s[2:4],16), int(s[4:6],16), a)

def outline(layer):
    a = np.array(layer)
    al = a[:, :, 3] > 0
    n = np.zeros_like(al)
    n[1:, :] |= al[:-1, :]; n[:-1, :] |= al[1:, :]
    n[:, 1:] |= al[:, :-1]; n[:, :-1] |= al[:, 1:]
    edge = n & ~al
    a[edge] = BLK
    return Image.fromarray(a)

class Scene:
    def __init__(s, sky, sea, dots=None):
        s.bg = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(s.bg)
        # sky bands
        n = len(sky); bh = HY / n
        for i, c in enumerate(sky):
            d.rectangle([0, int(i*bh), W, int((i+1)*bh)], fill=hx(c))
        if dots:
            for y in range(2, HY, 4):
                for x in range((y//4 % 2)*2, W, 4):
                    s.bg.putpixel((x, y), hx(dots))
        # sea with perspective stripes
        d.rectangle([0, HY, W, H], fill=hx(sea[0]))
        y = HY + 1; gap = 1; r = 0
        while y < H:
            for x in range(W):
                if (x + r*5) % (10 + r*2) < 4 + r:
                    s.bg.putpixel((x, y), hx(sea[1]))
            r += 1; gap += 1; y += gap
        d.line([0, HY, W, HY], fill=hx(sea[2]))
        s.L = Image.new('RGBA', (W, H)); s.d = ImageDraw.Draw(s.L)   # outlined layer
        s.top = Image.new('RGBA', (W, H)); s.t = ImageDraw.Draw(s.top)  # no outline
        s.back = Image.new('RGBA', (W, H)); s.b = ImageDraw.Draw(s.back)  # far, no outline

    def render(s):
        img = s.bg.copy()
        img.alpha_composite(s.back)
        img.alpha_composite(outline(s.L))
        img.alpha_composite(s.top)
        return img.resize((W*K, H*K), Image.NEAREST)

def refl(sc, x, c, y0=HY+1, n=10):
    for i in range(0, n, 2):
        if y0+i < H: sc.t.point((x + (i//2) % 2, y0+i), fill=hx(c))

def stars(sc, seed, c='#e8e8ff', n=30, ymax=40):
    rnd = random.Random(seed)
    for _ in range(n):
        sc.b.point((rnd.randrange(W), rnd.randrange(ymax)), fill=hx(c))

def pine(d, x, y, h, c1='#2e5a3a', c2='#1e3e2a', trunk='#5a3a2a'):
    d.rectangle([x, y-2, x, y], fill=hx(trunk))
    for i in range(h):
        w = (h - i) // 2 + 1
        d.line([x-w, y-2-i, x+w, y-2-i], fill=hx(c1 if i % 3 else c2))

# ---------------- 1 인천: 인천대교 (낮)
def incheon():
    sc = Scene(['#a8d8f0', '#c0e4f4', '#d8f0f8'], ['#3a78b0', '#68a0d0', '#88c0e8'], dots='#e8f8ff')
    # 송도 스카이라인 (멀리)
    for x, h in [(4,10),(10,16),(16,12),(130,14),(137,20),(144,11),(150,17)]:
        sc.b.rectangle([x, HY-h, x+5, HY-1], fill=hx('#98b8cc'))
    d, t = sc.d, sc.t
    deck = 44
    for px in range(8, W, 22):  # 교각
        d.rectangle([px, deck+2, px+2, HY-1], fill=hx('#c8ccd4'))
    for cx in (52, 108):
        # 역 Y 주탑
        d.polygon([(cx-7, HY-1), (cx-4, HY-1), (cx+1, 26), (cx-1, 26)], fill=hx('#eef0f4'))
        d.polygon([(cx+4, HY-1), (cx+7, HY-1), (cx+1, 26), (cx-1, 26)], fill=hx('#c4c8d4'))
        d.rectangle([cx-1, 10, cx+1, 27], fill=hx('#eef0f4'))
    d.rectangle([0, deck, W-1, deck+2], fill=hx('#d4d6dc'))
    d.line([0, deck+2, W-1, deck+2], fill=hx('#9098a8'))
    for cx in (52, 108):
        for i in range(7):
            ty = 12 + i*2
            for sgn in (-1, 1):
                ex = cx + sgn*(6 + i*4)
                t.line([cx, ty, ex, deck-1], fill=hx('#8a92a4'))
        t.point((cx, 9), fill=hx('#ff5040'))
    # 갈매기
    for gx, gy in [(80, 14), (88, 18), (30, 20)]:
        t.line([gx-2, gy, gx, gy+1], fill=hx('#ffffff')); t.line([gx, gy+1, gx+2, gy], fill=hx('#ffffff'))
    return sc.render()

# ---------------- 2 태안: 꽃지 할미·할아비바위 (노을)
def taean():
    sc = Scene(['#f0a050', '#f4b860', '#f8d070', '#fce08a'], ['#c86a48', '#f0a060', '#fce08a'], dots=None)
    b, d, t = sc.b, sc.d, sc.t
    b.ellipse([88, 38, 108, 58], fill=hx('#fff0a0'))
    for i, w in enumerate([10, 7, 9, 5, 6, 3]):
        y = HY + 2 + i*3
        if y < H: t.line([98-w, y, 98+w, y], fill=hx('#fff0a0'))
    rk, rs = '#6a4436', '#4a2e26'
    # 할아비 바위 (큰 바위)
    d.polygon([(22,HY), (26,44), (30,36), (36,30), (46,27), (58,28), (66,33), (70,40), (74,48), (78,HY)], fill=hx(rk))
    d.polygon([(52,HY), (56,40), (62,32), (66,33), (70,40), (74,48), (78,HY)], fill=hx(rs))
    for x, h in [(34,9),(40,12),(47,10),(54,11),(61,8)]:
        pine(d, x, 30 - (0 if x < 58 else -2), h, '#2e4a2e', '#1e3020', '#3a2418')
    # 할미 바위 (작은 바위)
    d.polygon([(118,HY), (121,46), (126,40), (134,38), (142,42), (146,50), (148,HY)], fill=hx(rk))
    d.polygon([(136,HY), (138,42), (142,42), (146,50), (148,HY)], fill=hx(rs))
    for x, h in [(127,7),(133,9),(140,6)]:
        pine(d, x, 40, h, '#2e4a2e', '#1e3020', '#3a2418')
    for gx, gy in [(84, 16), (90, 12)]:
        t.line([gx-2, gy, gx, gy+1], fill=hx('#3a2418')); t.line([gx, gy+1, gx+2, gy], fill=hx('#3a2418'))
    return sc.render()

# ---------------- 3 목포: 유달산 + 해상케이블카
def mokpo():
    sc = Scene(['#88c8f0', '#a8d8f4', '#c8e8f8'], ['#2a6a98', '#5898c8', '#7ab8e0'], dots='#d8f0ff')
    d, t = sc.d, sc.t
    # 유달산 바위 봉우리
    d.polygon([(0,HY), (0,34), (8,30), (14,22), (18,16), (22,20), (26,14), (31,19), (36,24), (42,22), (48,28), (58,34), (70,40), (84,46), (96,HY)], fill=hx('#b8a888'))
    d.polygon([(0,HY), (0,42), (14,38), (30,36), (50,38), (70,44), (84,48), (96,HY)], fill=hx('#5a8a4a'))
    for x, y in [(18,17),(26,15),(36,25)]:
        d.line([x, y+3, x-2, y+8], fill=hx('#8a7a60'))
    # 산 아래 시내
    for x in range(2, 80, 9):
        hh = 4 + (x * 7) % 5
        d.rectangle([x, HY-hh, x+6, HY-1], fill=hx('#f0ece0'))
        for wy in range(HY-hh+1, HY-1, 2):
            t.point((x+2, wy), fill=hx('#6a88a8')); t.point((x+4, wy), fill=hx('#6a88a8'))
    # 고하도 (오른쪽 섬)
    d.polygon([(116,HY), (124,48), (140,44), (154,46), (160,48), (160,HY)], fill=hx('#4a7a3e'))
    # 케이블카 철탑
    for tx, ty, base in [(26,12,16), (136,22,46)]:
        d.polygon([(tx-3, base), (tx+3, base), (tx+1, ty), (tx-1, ty)], fill=hx('#e0e4ea'))
        d.rectangle([tx-3, ty-1, tx+3, ty], fill=hx('#e0e4ea'))
    # 케이블
    def cab(x):
        u = (x-26)/(136-26); return 12 + (22-12)*u + 10*math.sin(math.pi*u)
    for x in range(26, 137):
        t.point((x, int(cab(x))), fill=hx('#303038'))
    for x in range(137, W):
        t.point((x, int(22 + (x-136)*0.35)), fill=hx('#303038'))
    for gx, c in [(52,'#e04040'), (80,'#f0c030'), (106,'#4080e0'), (150,'#e04040')]:
        gy = int(cab(gx)) if gx <= 136 else int(22 + (gx-136)*0.35)
        t.line([gx, gy, gx, gy+2], fill=hx('#303038'))
        d.rectangle([gx-2, gy+3, gx+2, gy+7], fill=hx(c))
        t.point((gx-1, gy+4), fill=hx('#d8f0ff')); t.point((gx+1, gy+4), fill=hx('#d8f0ff'))
    return sc.render()

# ---------------- 4 강릉: 경포대 정자 (겨울 아침)
def gangneung():
    sc = Scene(['#b8d4f0', '#cce0f4', '#e0ecf8'], ['#2e5e90', '#5a8cc0', '#88b4dc'], dots='#f0f6ff')
    b, d, t = sc.b, sc.d, sc.t
    b.polygon([(0,44), (30,30), (55,38), (80,26), (110,36), (140,28), (160,34), (160,HY), (0,HY)], fill=hx('#a8bcd4'))
    for x, y in [(30,30),(80,26),(140,28)]:
        b.polygon([(x-6,y+4),(x,y),(x+6,y+4)], fill=hx('#f4f8ff'))
    # 언덕
    d.ellipse([10, 40, 150, 76], fill=hx('#4a7a48'))
    d.rectangle([0, HY, W, H], fill=(0,0,0,0))
    for x, h in [(18,10),(26,13),(34,9),(126,12),(134,10),(142,13)]:
        pine(d, x, HY-1, h)
    # 정자: 기단
    d.rectangle([52, 42, 108, 46], fill=hx('#c8c0b0'))
    # 기둥
    for x in range(56, 106, 8):
        d.rectangle([x, 31, x+1, 41], fill=hx('#b03a2e'))
    d.rectangle([54, 30, 106, 31], fill=hx('#3a8a6a'))  # 단청
    # 지붕 (처마 들림)
    d.polygon([(44,30), (48,27), (58,20), (102,20), (112,27), (116,30), (110,28), (50,28)], fill=hx('#3c4e5e'))
    d.polygon([(60,20), (66,15), (94,15), (100,20)], fill=hx('#4a5e70'))
    d.line([66, 15, 94, 15], fill=hx('#f4f8ff'))
    t.line([60, 19, 100, 19], fill=hx('#f4f8ff'))  # 눈 쌓임
    t.line([46, 27, 58, 21], fill=hx('#f4f8ff')); t.line([102, 21, 114, 27], fill=hx('#f4f8ff'))
    # 눈송이
    rnd = random.Random(4)
    for _ in range(26):
        t.point((rnd.randrange(W), rnd.randrange(HY+20)), fill=hx('#ffffff'))
    return sc.render()

# ---------------- 5 포항: 영일대 해상누각 (밤)
def pohang():
    sc = Scene(['#141838', '#1c2448', '#28305a'], ['#101a38', '#2a3a6a', '#3a4a7a'])
    b, d, t = sc.b, sc.d, sc.t
    stars(sc, 5)
    b.ellipse([130, 6, 140, 16], fill=hx('#f4f0c8')); b.ellipse([133, 5, 143, 15], fill=hx('#1c2448'))
    # 건너편 제철소 실루엣
    b.rectangle([0, 46, W, HY-1], fill=hx('#2a2c44'))
    for x, h in [(6,18),(14,14),(24,22),(120,16),(132,24),(146,19),(154,13)]:
        b.rectangle([x, HY-h, x+2, HY-1], fill=hx('#2a2c44'))
        b.point((x+1, HY-h-1), fill=hx('#ff8040'))
        for k in range(3):
            b.point((x + k, HY-h-3-k*2), fill=hx('#4a4c64'))
    for x in range(2, W, 5):
        b.point((x, 50 + (x*3) % 4), fill=hx('#ffb050'))
    # 다리 (해변→누각)
    d.rectangle([0, 48, 80, 49], fill=hx('#8a7060'))
    for x in range(4, 80, 10):
        d.rectangle([x, 50, x+1, HY], fill=hx('#6a5448'))
        t.point((x, 46), fill=hx('#ffe080')); refl(sc, x, '#c8a040', n=8)
    # 누각
    d.rectangle([80, 44, 128, 48], fill=hx('#a08070'))
    for x in range(84, 128, 10):
        d.rectangle([x, 49, x+2, HY], fill=hx('#6a5448'))
    d.rectangle([86, 32, 122, 43], fill=hx('#ffd070'))
    for x in range(86, 124, 6):
        d.rectangle([x, 32, x+1, 43], fill=hx('#8a2a24'))
    d.polygon([(76,32), (82,26), (90,20), (118,20), (126,26), (132,32), (124,30), (84,30)], fill=hx('#2a3448'))
    d.polygon([(92,20), (98,15), (110,15), (116,20)], fill=hx('#344058'))
    for x in range(88, 122, 4):
        refl(sc, x, '#c8a040', n=14)
    return sc.render()

# ---------------- 6 부산: 광안대교 (밤)
def busan():
    sc = Scene(['#101430', '#181e44', '#242c58'], ['#0e1634', '#283868', '#384878'])
    b, d, t = sc.b, sc.d, sc.t
    stars(sc, 6, n=20, ymax=20)
    # 해운대 스카이라인
    rnd = random.Random(7)
    for x, h, w in [(2,18,7),(10,24,6),(17,14,8),(26,20,6),(120,22,6),(127,40,6),(134,36,5),(140,42,6),(148,26,7),(155,18,5)]:
        b.rectangle([x, HY-h, x+w, HY-1], fill=hx('#28305a'))
        for wy in range(HY-h+2, HY-2, 3):
            for wx in range(x+1, x+w, 2):
                if rnd.random() < .5: b.point((wx, wy), fill=hx('#f0d070'))
    deck = 42
    # 주탑
    for cx in (48, 112):
        d.rectangle([cx-4, 14, cx-2, HY-1], fill=hx('#d8dce8'))
        d.rectangle([cx+2, 14, cx+4, HY-1], fill=hx('#b0b6c8'))
        for yy in (14, 26, 36):
            d.rectangle([cx-2, yy, cx+2, yy+1], fill=hx('#d8dce8'))
    d.rectangle([0, deck, W-1, deck+1], fill=hx('#c0c4d4'))
    d.rectangle([0, deck+4, W-1, deck+5], fill=hx('#a0a6b8'))
    # 주케이블과 행어
    def cy(x):
        if x < 48: return 16 + (48 - x) * 0.5
        if x > 112: return 16 + (x - 112) * 0.5
        u = (x - 48) / 64; return 16 + 22 * 4 * u * (1 - u)
    cols = ['#ff60a0', '#60c0ff', '#a070ff', '#60ffb0', '#ffd060']
    for x in range(W):
        y = int(cy(x))
        if y < deck:
            if x % 3 == 0:
                t.line([x, y+1, x, deck-1], fill=hx('#5a6488'))
            t.point((x, y), fill=hx(cols[(x // 6) % 5]))
    for x in range(0, W, 4):
        t.point((x, deck-1), fill=hx('#fff0b0'))
    for x in range(2, W, 9):
        refl(sc, x, cols[(x // 6) % 5], n=14)
    return sc.render()

# ---------------- 7 통영: 거북선 + 동피랑 마을
def tongyeong():
    sc = Scene(['#90cce8', '#acdcf0', '#c8ecf8'], ['#2a7a98', '#58a8c8', '#80c8e0'], dots='#e0f6ff')
    d, t = sc.d, sc.t
    # 동피랑 언덕
    d.polygon([(70,HY), (84,40), (100,28), (116,21), (128,18), (138,19), (147,25), (153,34), (157,44), (159,HY)], fill=hx('#6a9a5a'))
    houses = ['#f0d050', '#f08060', '#60b0e0', '#f0f0e8', '#e070a0', '#70d0a0']
    rnd = random.Random(8)
    for row, (y, x0, xr) in enumerate([(48,82,150), (40,92,146), (32,104,142), (24,118,136)]):
        x = x0 + rnd.randrange(3)
        while x + 5 <= xr:
            c = houses[rnd.randrange(len(houses))]
            d.rectangle([x, y, x+5, y+5], fill=hx(c))
            d.polygon([(x-1, y), (x+3, y-3), (x+6, y)], fill=hx(rnd.choice(['#c04030', '#3060a0', '#2a8a7a'])))
            t.point((x+2, y+2), fill=hx('#3a4a5a'))
            x += 8 + rnd.randrange(3)
    # 거북선
    hull = [(20,46), (26,54), (80,54), (90,46)]
    d.polygon(hull, fill=hx('#8a5430'))
    d.rectangle([24, 47, 86, 48], fill=hx('#b07040'))
    d.polygon([(26,46), (32,38), (46,34), (66,34), (80,38), (86,46)], fill=hx('#4a5e52'))
    for x in range(32, 82, 4):  # 철침
        d.point((x, 36 if 40 < x < 74 else 39), fill=hx('#d0d4d8'))
    for x in range(36, 78, 8):
        d.line([x, 36 + (1 if 40 < x < 74 else 3), x+3, 44], fill=hx('#3a4a40'))
    # 용머리
    d.polygon([(20,46), (14,42), (12,38), (16,36), (22,40), (26,44)], fill=hx('#8a5430'))
    t.point((15,38), fill=hx('#ffe040'))
    t.line([12, 40, 15, 41], fill=hx('#e03030'))
    # 노
    for x in range(30, 82, 6):
        t.line([x, 52, x-3, HY+2], fill=hx('#5a3418'))
    # 돛대와 깃발
    d.rectangle([54, 20, 55, 33], fill=hx('#6a4024'))
    d.polygon([(56,20), (64,22), (56,25)], fill=hx('#e04030'))
    return sc.render()

# ---------------- 8 여수: 오동도 등대와 방파제 (해질녘)
def yeosu():
    sc = Scene(['#584a8a', '#8a5a98', '#c870a0', '#f0a0a0'], ['#3a3a78', '#6a5a98', '#c87aa0'])
    b, d, t = sc.b, sc.d, sc.t
    stars(sc, 9, n=12, ymax=14)
    # 방파제 길
    d.rectangle([0, 48, 84, 50], fill=hx('#b8b0c0'))
    d.rectangle([0, 51, 84, HY-1], fill=hx('#8a8098'))
    for x in range(6, 84, 12):
        d.rectangle([x, 43, x, 47], fill=hx('#5a5068'))
        t.point((x, 42), fill=hx('#fff0a0')); refl(sc, x, '#f0d080', n=10)
    # 오동도 섬
    d.polygon([(72,HY), (78,44), (88,34), (100,28), (118,26), (134,30), (146,40), (152,HY)], fill=hx('#2e5a3a'))
    rnd = random.Random(10)
    for _ in range(60):
        x, y = rnd.randrange(80, 148), rnd.randrange(30, 54)
        if sc.L.getpixel((x, y))[3]:
            sc.L.putpixel((x, y), hx(rnd.choice(['#e03048', '#1e4a2a', '#f0e0e8'])))
    # 등대
    d.polygon([(112,28), (114,12), (120,12), (122,28)], fill=hx('#f4f0f4'))
    d.rectangle([113, 18, 121, 19], fill=hx('#c0bcc8'))
    d.rectangle([112, 9, 122, 12], fill=hx('#4a4a5a'))
    d.rectangle([114, 6, 120, 9], fill=hx('#fff08a'))
    d.polygon([(113,6), (117,2), (121,6)], fill=hx('#c03040'))
    for i in range(0, 38, 3):
        t.point((122+i, 6 - i//8), fill=hx('#fff4b0')); t.point((122+i, 7 + i//7), fill=hx('#fff4b0'))
    return sc.render()

# ---------------- 9 제주: 이호테우 말등대 + 한라산 (해돋이)
def jeju():
    sc = Scene(['#f8c890', '#f8d8a0', '#fce8b8'], ['#3a88b0', '#6ab0d0', '#f8d8a0'], dots='#fff0d0')
    b, d, t = sc.b, sc.d, sc.t
    b.ellipse([144, 22, 160, 38], fill=hx('#fff4c0'))
    # 한라산 (뒤쪽에 흐리게, 겨울이라 꼭대기에 눈)
    hm = [(0,HY), (0,48), (20,44), (44,38), (66,32), (84,26), (96,23), (104,21), (118,21), (126,23), (138,28), (152,34), (160,37), (160,HY)]
    b.polygon(hm, fill=hx('#9aa8c0'))
    b.polygon([(84,26), (96,23), (104,21), (118,21), (126,23), (134,26), (126,27), (120,25), (112,28), (104,25), (96,28), (90,27)], fill=hx('#f4f6fa'))
    b.line([104, 21, 118, 21], fill=hx('#ffffff'))
    for ox, oy, r in [(30, 46, 6), (140, 44, 5), (60, 44, 4)]:  # 오름
        b.ellipse([ox-r*2, oy-r, ox+r*2, oy+r], fill=hx('#8a9ab4'))
    b.rectangle([0, 50, W, HY-1], fill=hx('#7a9070'))  # 해안 마을 줄
    for x in range(84, 158, 7):
        b.rectangle([x, 51, x+3, 53], fill=hx('#e8e4dc')); b.point((x+1, 50), fill=hx('#c86a50'))
    # 이호테우 말등대 (빨간 말·하얀 말, 방파제 끝)
    def horse(x0, c, cs, face):
        f = (lambda dx: x0 + dx) if face > 0 else (lambda dx: x0 - dx)
        def P(pts): return [(f(dx), y) for dx, y in pts]
        d.rectangle([min(f(-2), f(20)), 48, max(f(-2), f(20)), 51], fill=hx('#c8c4bc'))  # 받침
        for lx in (1, 4, 13, 16):  # 다리
            d.rectangle([min(f(lx), f(lx+1)), 36, max(f(lx), f(lx+1)), 47], fill=hx(cs if lx in (4, 16) else c))
        d.ellipse([min(f(0), f(18)), 28, max(f(0), f(18)), 38], fill=hx(c))  # 몸통
        d.polygon(P([(13, 31), (15, 22), (18, 16), (21, 16), (20, 24), (17, 32)]), fill=hx(c))  # 목
        d.polygon(P([(17, 15), (22, 13), (26, 18), (24, 20), (20, 19)]), fill=hx(c))  # 머리
        d.polygon(P([(16, 16), (18, 14), (19, 15), (15, 26), (14, 24)]), fill=hx(cs))  # 갈기
        d.polygon(P([(0, 30), (-4, 34), (-3, 40), (-1, 34)]), fill=hx(cs))  # 꼬리
        t.point((f(21), 16), fill=hx('#202020'))
        t.rectangle([min(f(18), f(20)), 12, max(f(18), f(20)), 13], fill=hx('#fff4a0'))  # 등불
    d.rectangle([8, 51, 40, HY-1], fill=hx('#9a968e'))
    d.rectangle([52, 51, 84, HY-1], fill=hx('#9a968e'))
    horse(16, '#f4f2ee', '#c8c6c2', 1)
    horse(78, '#d83a30', '#a82a24', -1)
    for gx, gy in [(84, 8), (92, 12)]:
        t.line([gx-2, gy, gx, gy+1], fill=hx('#5a4a3a')); t.line([gx, gy+1, gx+2, gy], fill=hx('#5a4a3a'))
    return sc.render()

ITEMS = [
    ('인천', '인천대교', incheon), ('태안', '꽃지 할미·할아비바위', taean), ('목포', '유달산 · 해상케이블카', mokpo),
    ('강릉', '경포대 (겨울)', gangneung), ('포항', '영일대 해상누각 (밤)', pohang), ('부산', '광안대교 (밤)', busan),
    ('통영', '거북선 · 동피랑 마을', tongyeong), ('여수', '오동도 등대 (해질녘)', yeosu), ('제주', '이호테우 말등대 · 한라산', jeju),
]

if __name__ == '__main__':
    font = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 22, index=1)
    font2 = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 18, index=1)
    PW, PH, LAB, G = W*K, H*K, 44, 16
    sheet = Image.new('RGB', (3*PW + 4*G, 3*(PH+LAB) + 4*G), (30, 28, 40))
    sd = ImageDraw.Draw(sheet)
    for i, (reg, name, fn) in enumerate(ITEMS):
        img = fn()
        img.save(f'/home/claude/landmarks/{i+1}_{reg}.png')
        cx, cy = G + (i % 3) * (PW + G), G + (i // 3) * (PH + LAB + G)
        sheet.paste(img, (cx, cy), img)
        sd.rectangle([cx-2, cy-2, cx+PW+1, cy+PH+1], outline=(240, 240, 248), width=2)
        sd.text((cx, cy + PH + 8), reg, font=font, fill=(255, 220, 120))
        sd.text((cx + 56, cy + PH + 11), name, font=font2, fill=(230, 230, 240))
    sheet.save('/home/claude/landmarks/지역 명소 도트 시안.png')
    print('ok')
