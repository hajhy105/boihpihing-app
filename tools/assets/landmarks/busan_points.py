import sys, math, random
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/landmarks')
import draw as D
import title_mockups as T
from title_mockups import SW, SH, K, BLK, hx, box, text, finish, FB, F
from mockups2 import dim

W, H, HY = D.W, D.H, D.HY

# ---------- 새 원경: 오륙도 (이기대에서 보는 쪽, 낮)
def oryukdo():
    sc = D.Scene(['#90c8ee', '#a8d6f2', '#c4e4f6'], ['#2c6c9c', '#5a98c8', '#7cb8e0'], dots='#dcf0ff')
    b, d, t = sc.b, sc.d, sc.t
    # 왼쪽 멀리 해운대 빌딩
    for x, h in [(2, 10), (8, 16), (14, 12), (20, 8)]:
        b.rectangle([x, HY-h, x+5, HY-1], fill=hx('#9ab4cc'))
    # 이기대 절벽 (왼쪽 가까이)
    d.polygon([(0, HY), (0, 30), (10, 28), (22, 32), (34, 40), (44, 48), (52, HY)], fill=hx('#6a5a4a'))
    d.polygon([(0, 30), (10, 28), (22, 32), (26, 36), (12, 34), (0, 36)], fill=hx('#4e8a46'))
    for x, h in [(6, 8), (14, 9), (22, 7)]:
        D.pine(d, x, 31, h)
    # 오륙도 섬들
    isl = [(70, 82, 44), (86, 100, 38), (104, 114, 46), (118, 128, 42), (134, 156, 40)]
    for x0, x1, top in isl:
        mx = (x0 + x1) // 2
        d.polygon([(x0, HY), (x0 + 2, top + 4), (mx, top), (x1 - 2, top + 3), (x1, HY)], fill=hx('#7a6a58'))
        d.line([mx, top + 1, x1 - 3, top + 5], fill=hx('#5a8a46'))
    # 등대섬 (가장 오른쪽, 평평한 꼭대기 + 흰 등대)
    d.rectangle([138, 36, 152, 40], fill=hx('#7a6a58'))
    d.rectangle([143, 22, 147, 35], fill=hx('#f4f4f4'))
    d.rectangle([142, 19, 148, 22], fill=hx('#d03030'))
    d.rectangle([144, 17, 146, 19], fill=hx('#fff08a'))
    for gx, gy in [(96, 16), (104, 12)]:
        t.line([gx-2, gy, gx, gy+1], fill=hx('#ffffff')); t.line([gx, gy+1, gx+2, gy], fill=hx('#ffffff'))
    return sc.render()

# ---------- 새 원경: 가덕도 + 거가대교 (오후)
def gadeok():
    sc = D.Scene(['#f4c888', '#f6d8a0', '#f8e6bc'], ['#3a7aa0', '#68a4c8', '#f6d8a0'], dots='#fff0d0')
    b, d, t = sc.b, sc.d, sc.t
    b.ellipse([20, 14, 32, 26], fill=hx('#fff2c0'))
    # 가덕도 연대봉
    d.polygon([(0, HY), (0, 34), (14, 24), (26, 18), (36, 22), (50, 30), (66, 40), (80, 48), (90, HY)], fill=hx('#4e8a4a'))
    d.polygon([(26, 18), (36, 22), (40, 26), (30, 24)], fill=hx('#8a7a60'))
    for x, y in [(10, 30), (20, 25), (44, 30), (56, 37)]:
        D.pine(d, x, y + 2, 6)
    # 거가대교 사장교 (주탑 2개)
    deck = 44
    for cx in (108, 140):
        d.polygon([(cx-5, HY-1), (cx-3, HY-1), (cx, 18), (cx-1, 18)], fill=hx('#e8e8ee'))
        d.polygon([(cx+3, HY-1), (cx+5, HY-1), (cx+1, 18), (cx, 18)], fill=hx('#c4c8d4'))
        d.rectangle([cx-2, 30, cx+2, 31], fill=hx('#e8e8ee'))
    d.rectangle([84, deck, W-1, deck+1], fill=hx('#d8d8e0'))
    for cx in (108, 140):
        for i in range(5):
            for s in (-1, 1):
                t.line([cx, 20 + i*2, cx + s*(5 + i*3), deck-1], fill=hx('#8a92a4'))
    for x in range(92, W, 14):
        d.rectangle([x, deck+2, x+1, HY-1], fill=hx('#c0c4cc'))
    return sc.render()

SCENES = {'minrak': D.busan, 'igidae': oryukdo, 'gadeok': gadeok}

def back_fisher(im, x, y, coat, by, bx=None, bite=False):
    d = ImageDraw.Draw(im)
    d.rectangle([x+2, y, x+7, y+2], fill=hx('#3060b0'))
    d.rectangle([x+2, y+3, x+7, y+6], fill=hx('#4a3020'))     # 뒷머리
    d.rectangle([x+1, y+7, x+8, y+12], fill=hx(coat))
    d.rectangle([x+2, y+13, x+3, y+15], fill=hx('#303848')); d.rectangle([x+6, y+13, x+7, y+15], fill=hx('#303848'))
    tipx, tipy = x + 13, y - 14
    d.line([x+7, y+8, tipx, tipy], fill=hx('#6a4024'))
    bx = bx if bx is not None else tipx + 4
    d.line([tipx, tipy, bx, by], fill=hx('#e8e8f0'))
    d.rectangle([bx-1, by-1, bx+1, by+1], fill=hx('#ff4030'))
    d.point((bx, by-2), fill=(255, 255, 255))
    d.line([bx-3, by+2, bx+3, by+2], fill=hx('#a8d0f0'))
    if bite:
        d.rectangle([bx-3, by-12, bx+3, by-4], fill=(255, 255, 255), outline=BLK)
        d.line([bx, by-11, bx, by-7], fill=hx('#e03030')); d.point((bx, by-5), fill=hx('#e03030'))

def fore_pier(d):
    d.rectangle([0, 178, SW, 190], fill=hx('#b8b8c4'), outline=BLK)
    d.rectangle([0, 191, SW, 200], fill=hx('#8a8a98'), outline=BLK)
    for x in range(0, SW, 10): d.line([x, 179, x, 189], fill=hx('#a0a0ac'))
    for x in range(-4, SW, 14):  # 테트라포드
        d.polygon([(x, 210), (x+6, 201), (x+12, 210), (x+6, 213)], fill=hx('#9a9aa6'), outline=BLK)

def fore_rock(d):
    rnd = random.Random(4)
    pts = [(0, SH)]
    for x in range(0, SW + 1, 8):
        pts.append((x, 176 + rnd.randrange(-6, 6) + (6 if 60 < x < 100 else 0)))
    pts.append((SW, SH))
    d.polygon(pts, fill=hx('#4a4038'), outline=BLK)
    for _ in range(40):
        x, y = rnd.randrange(SW), rnd.randrange(182, 212)
        d.line([x, y, x + 4, y], fill=hx('#6a5a4e'))
    for x in (20, 70, 128):  # 물보라
        for i in range(6):
            d.point((x + rnd.randrange(-8, 8), 170 + rnd.randrange(0, 8)), fill=(255, 255, 255))

def fore_boat(d):
    d.rectangle([0, 182, SW, 212], fill=hx('#f0f0f4'), outline=BLK)
    d.rectangle([0, 198, SW, 212], fill=hx('#3060b0'), outline=BLK)
    d.rectangle([0, 178, SW, 179], fill=hx('#d0d0d8'))
    for x in range(4, SW, 18): d.rectangle([x, 178, x+1, 186], fill=hx('#c0c0c8'))
    d.rectangle([0, 186, SW, 188], fill=hx('#c89a5a'))

FORE = {'pier': fore_pier, 'rock': fore_rock, 'boat': fore_boat}
COATS = ['#e05040', '#3a9a6a', '#8a60d0', '#f0a030', '#3a70c0', '#d05090']

def fishing_screen(key, kind, title, chan, msg, wx, people=5, me=2, bite=1):
    im = T.portrait_bg(SCENES[key], top=40); cbs = []
    d = ImageDraw.Draw(im)
    FORE[kind](d)
    ys = {'pier': 162, 'rock': 160, 'boat': 166}
    step = 160 // people
    for i in range(people):
        x = 6 + i * step
        by = 128 + (i * 7) % 18
        back_fisher(im, x, ys[kind], COATS[i % 6], by, bite=(i == bite))
        if i == me:
            ImageDraw.Draw(im).polygon([(x+2, ys[kind]-5), (x+8, ys[kind]-5), (x+5, ys[kind]-2)], fill=hx('#ffd040'), outline=BLK)
    d = ImageDraw.Draw(im)
    box(d, 3, 3, 118, 18)
    box(d, 122, 3, SW-4, 18, fill=hx('#e8f6ff'))
    box(d, 3, 21, 70, 33)
    T.wx_icon(d, 6, 23, wx)
    box(d, 4, 218, SW-5, 248)
    box(d, 4, 254, 46, 280); box(d, 50, 254, SW-5, 280, fill=hx('#ffd040'))
    def cb(big):
        text(big, 7*K, 4*K, chan, 18, f=FB)
        text(big, (122 + SW - 4)/2*K, 4.5*K, '실제 조황', 16, center=True, f=FB)
        text(big, 16*K, 22.5*K, title, 16)
        text(big, 10*K, 221*K, msg[0], 22, f=FB)
        text(big, 10*K, 233*K, msg[1], 18, col=(90, 90, 110))
        text(big, 25*K, 259*K, '떡밥', 24, center=True)
        text(big, (50 + SW - 5)/2*K, 258*K, 'START', 34, center=True, f=FB)
    cbs.append(cb)
    return finish(im, cbs)

def scr_select():
    im = dim(T.portrait_bg(D.busan, top=40), .55); cbs = []
    d = ImageDraw.Draw(im)
    box(d, 6, 30, SW-7, 270)
    pts = [('minrak', '민락 방파제', '방파제', '#9a9aa8', '볼락 · 전갱이 · 학꽁치', '1채널 5/8 · 2채널 3/8', 12, '광안대교 · 불꽃 축제'),
           ('igidae', '이기대', '갯바위', '#6a5040', '감성돔 · 벵에돔 · 돌돔', '1채널 4/8', 7, '오륙도 · 줄 쓸림 주의'),
           ('gadeok', '가덕도 선상', '배낚시', '#3060b0', '참돔 · 광어 · 우럭 · 방어', '1채널 2/8', 4, '거가대교 · 출조비 20')]
    for i, (k, n, ty, tc, fish, ch, rep, sub) in enumerate(pts):
        y = 52 + i * 70
        box(d, 12, y, SW-13, y + 64, fill=hx('#fff6dc') if i == 0 else (248, 248, 240))
        th = SCENES[k]().resize((W, H), Image.NEAREST).crop((20, 8, 140, 68)).resize((40, 20), Image.NEAREST)
        im.paste(th, (17, y + 5)); d = ImageDraw.Draw(im)
        d.rectangle([16, y + 4, 57, y + 25], outline=BLK)
        d.rectangle([17, y + 28, 41, y + 36], fill=hx(tc), outline=BLK)
        cbs.append(lambda big, y=y, n=n, ty=ty, fish=fish, ch=ch, rep=rep, sub=sub: (
            text(big, 62*K, (y + 3)*K, n, 26, f=FB),
            text(big, 62*K, (y + 15)*K, sub, 16, col=(200, 70, 40)),
            text(big, 29*K, (y + 28.4)*K, ty, 16, center=True, col=(255, 255, 255), f=FB),
            text(big, 17*K, (y + 40)*K, fish, 18),
            text(big, 17*K, (y + 51)*K, ch, 16, col=(90, 90, 110)),
            text(big, 104*K, (y + 51)*K, f'실제 조황 {rep}건', 16, col=(40, 110, 170), f=FB)))
    cbs.insert(0, lambda big: text(big, 12*K, 34*K, '부산 · 포인트 고르기', 26, f=FB))
    cbs.append(lambda big: text(big, SW*K/2, 258*K, '사람 많은 포인트가 위로 와요', 16, center=True, col=(90, 90, 110)))
    return finish(im, cbs)

if __name__ == '__main__':
    items = [('① 포인트 고르기', '부산 채널 안 3곳', scr_select()),
             ('② 민락 방파제', '방파제형 · 광안대교 밤', fishing_screen('minrak', 'pier', '맑음 6℃', '부산 · 민락 방파제 1채널 5/8',
                                                                 ('바다곰님 찌에 입질!', '광안 불꽃 밤까지 2일'), 'moon')),
             ('③ 이기대', '갯바위형 · 오륙도 낮', fishing_screen('igidae', 'rock', '흐림 8℃', '부산 · 이기대 1채널 4/8',
                                                               ('파도가 바위를 때려요', '장력 80 넘으면 줄 쓸림 주의'), 'cloud', people=4, me=1, bite=3)),
             ('④ 가덕도 선상', '배낚시형 · 거가대교 오후', fishing_screen('gadeok', 'boat', '맑음 9℃', '부산 · 가덕도 선상 1채널 2/8',
                                                                   ('출조 남은 횟수 7번', '참돔 · 광어가 잘 나와요'), 'sun', people=3, me=0, bite=-1))]
    PW, PH, G, LAB = SW*K, SH*K, 24, 90
    sheet = Image.new('RGB', (len(items)*PW + (len(items)+1)*G, PH + LAB + 2*G), (30, 28, 40))
    sd = ImageDraw.Draw(sheet)
    for i, (t, s, img) in enumerate(items):
        x = G + i*(PW + G)
        sheet.paste(img, (x, G + LAB))
        sd.rectangle([x-3, G+LAB-3, x+PW+2, G+LAB+PH+2], outline=(240, 240, 248), width=3)
        sd.text((x, G), t, font=F(34, FB), fill=(255, 220, 120))
        sd.text((x, G + 46), s, font=F(24), fill=(230, 230, 240))
    sheet.save('/home/claude/landmarks/부산 포인트 3곳 시안.png')
    print('ok')
