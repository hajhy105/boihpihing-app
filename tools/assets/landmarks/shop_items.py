import sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/landmarks')
import draw as D
import title_mockups as T
from title_mockups import SW, SH, K, BLK, hx, box, text, finish, FB, F
import busan_points as BP
from mockups2 import fish_icon

HATS = [('beanie', '털모자', '기본'), ('cap', '캡모자', '80'), ('bucket', '벙거지', '120'),
        ('straw', '밀짚모자', '150'), ('captain', '선장 모자', '300')]
GLASSES = [('none', '없음', ''), ('black', '검정 선글라스', '100'), ('mirror', '파란 미러', '180'), ('retro', '동그란 레트로', '220')]

def hat(d, kind, x, y, back=False):
    # x,y = 머리 왼쪽 위 (머리 폭 8)
    if kind == 'beanie':
        d.rectangle([x, y-3, x+7, y], fill=hx('#3060b0')); d.rectangle([x+3, y-5, x+4, y-4], fill=hx('#f0f0f0'))
        d.line([x, y, x+7, y], fill=hx('#5a8ae0'))
    elif kind == 'cap':
        d.rectangle([x, y-3, x+7, y], fill=hx('#d83a30'))
        if not back: d.rectangle([x+5, y-1, x+10, y], fill=hx('#a02a24'))
        else: d.rectangle([x+2, y-1, x+5, y], fill=hx('#a02a24'))
    elif kind == 'bucket':
        d.rectangle([x+1, y-3, x+6, y-1], fill=hx('#c8b08a')); d.rectangle([x-1, y-1, x+8, y], fill=hx('#b09870'))
    elif kind == 'straw':
        d.rectangle([x+1, y-3, x+6, y-1], fill=hx('#f0d060')); d.rectangle([x-3, y-1, x+10, y], fill=hx('#e0b840'))
        d.line([x+1, y-1, x+6, y-1], fill=hx('#d04030'))
    elif kind == 'captain':
        d.rectangle([x, y-4, x+7, y-1], fill=hx('#f4f4f4')); d.rectangle([x, y-1, x+7, y], fill=hx('#202840'))
        if not back: d.rectangle([x+5, y, x+9, y+1], fill=hx('#202840'))
        d.point((x+3, y-3), fill=hx('#f0c030')); d.point((x+4, y-3), fill=hx('#f0c030'))

def glasses(d, kind, x, y):
    if kind == 'none': return
    c = {'black': '#202020', 'mirror': '#3aa0f0', 'retro': '#f0c030'}[kind]
    if kind == 'retro':
        d.rectangle([x, y, x+2, y+2], outline=hx('#202020'), fill=hx(c)); d.rectangle([x+4, y, x+6, y+2], outline=hx('#202020'), fill=hx(c))
    else:
        d.rectangle([x, y, x+2, y+1], fill=hx(c)); d.rectangle([x+4, y, x+6, y+1], fill=hx(c)); d.point((x+3, y), fill=hx('#202020'))
        if kind == 'mirror': d.point((x, y), fill=hx('#c0f0ff')); d.point((x+4, y), fill=hx('#c0f0ff'))

def char_front(im, x, y, h='beanie', g='none', coat='#e05040'):
    d = ImageDraw.Draw(im)
    d.rectangle([x+2, y+4, x+9, y+10], fill=hx('#f8d0a8'))     # 얼굴
    d.rectangle([x+2, y+4, x+9, y+5], fill=hx('#4a3020'))       # 앞머리
    d.point((x+4, y+7), fill=BLK); d.point((x+7, y+7), fill=BLK)
    d.line([x+5, y+9, x+6, y+9], fill=hx('#c06050'))
    glasses(d, g, x+3, y+6)
    hat(d, h, x+2, y+4)
    d.rectangle([x+1, y+11, x+10, y+16], fill=hx(coat))
    d.rectangle([x+3, y+17, x+4, y+19], fill=hx('#303848')); d.rectangle([x+7, y+17, x+8, y+19], fill=hx('#303848'))

def ramen(d, x, y, steam=True):
    d.polygon([(x, y+2), (x+9, y+2), (x+8, y+8), (x+1, y+8)], fill=hx('#f4f0e8'), outline=BLK)
    d.rectangle([x+2, y+4, x+7, y+5], fill=hx('#d83a30'))
    d.rectangle([x+1, y+1, x+8, y+2], fill=hx('#f0c060'))
    d.line([x+5, y-3, x+9, y+1], fill=hx('#8a5a30'))  # 젓가락
    if steam:
        for i, (sx, sy) in enumerate([(x+2, y-2), (x+4, y-5), (x+3, y-8), (x+6, y-4)]):
            d.point((sx, sy), fill=(255, 255, 255))

def chair(d, x, y):
    d.rectangle([x, y, x+11, y+2], fill=hx('#3a8a5a'), outline=BLK)     # 앉는 천
    d.rectangle([x+8, y-7, x+11, y], fill=hx('#3a8a5a'), outline=BLK)  # 등받이
    d.line([x+1, y+3, x+9, y+9], fill=hx('#9098a8')); d.line([x+9, y+3, x+1, y+9], fill=hx('#9098a8'))

def zoomed(fn, w, h, s):
    sp = Image.new('RGBA', (w, h)); fn(sp)
    return sp.resize((w*s, h*s), Image.NEAREST)

def tabs(d, cbs, sel):
    names = ['낚시대', '미끼', '의상', '아이템']
    for i, n in enumerate(names):
        x = 4 + i*39
        d.rectangle([x, 26, x+36, 40], fill=hx('#ffd040') if i == sel else (248, 248, 240), outline=BLK)
        cbs.append(lambda big, x=x, n=n, on=(i == sel): text(big, (x+18)*K, 28*K, n, 20, center=True, f=FB if on else T.FBo))

def header(d, cbs, coins='1,240'):
    box(d, 0, 0, SW-1, 22)
    d.ellipse([112, 7, 119, 14], fill=hx('#ffd040'), outline=BLK)
    cbs.append(lambda big: text(big, 6*K, 3*K, '‹  상점', 30, f=FB))
    cbs.append(lambda big: text(big, 122*K, 4*K, coins, 22, f=FB))

def scr_outfit():
    im = Image.new('RGB', (SW, SH), hx('#3a4a6a')); cbs = []
    d = ImageDraw.Draw(im)
    header(d, cbs); tabs(d, cbs, 2)
    # 미리보기
    box(d, 4, 44, SW-5, 92, fill=hx('#a8d8f0'))
    d.rectangle([5, 82, SW-6, 90], fill=hx('#9a9aa8'))
    pv = zoomed(lambda sp: char_front(sp, 1, 4, 'straw', 'mirror', '#3a9a6a'), 14, 24, 2)
    im.paste(pv, (64, 42), pv)
    d = ImageDraw.Draw(im)
    cbs.append(lambda big: text(big, 8*K, 47*K, '입어 보기', 18, f=FB))
    cbs.append(lambda big: text(big, 100*K, 58*K, '밀짚모자', 18))
    cbs.append(lambda big: text(big, 100*K, 68*K, '+ 파란 미러', 18))
    # 모자
    cbs.append(lambda big: text(big, 6*K, 96*K, '모자', 22, col=(255, 255, 255), f=FB))
    for i, (k, n, p) in enumerate(HATS):
        x, y = 4 + i*31, 108
        on = k == 'straw'
        box(d, x, y, x+29, y+44, fill=hx('#fff6dc') if on else (248, 248, 240))
        sp = zoomed(lambda s, k=k: char_front(s, 1, 6, k, 'none'), 14, 26, 1)
        im.paste(sp, (x+8, y+3), sp); d = ImageDraw.Draw(im)
        cbs.append(lambda big, x=x, y=y, n=n, p=p: (text(big, (x+14.5)*K, (y+27)*K, n, 14, center=True, f=FB),
                                                 text(big, (x+14.5)*K, (y+35)*K, ('● ' + p) if p.isdigit() else p, 14, center=True, col=(180, 120, 20))))
    # 선글라스
    cbs.append(lambda big: text(big, 6*K, 156*K, '선글라스', 22, col=(255, 255, 255), f=FB))
    for i, (k, n, p) in enumerate(GLASSES):
        x, y = 4 + i*39, 168
        on = k == 'mirror'
        box(d, x, y, x+36, y+48, fill=hx('#fff6dc') if on else (248, 248, 240))
        sp = zoomed(lambda s, k=k: char_front(s, 1, 2, 'beanie', k), 14, 22, 2)
        crop = sp.crop((0, 0, 28, 30))
        im.paste(crop, (x+4, y+2), crop); d = ImageDraw.Draw(im)
        cbs.append(lambda big, x=x, y=y, n=n, p=p: (text(big, (x+18)*K, (y+32)*K, n, 13, center=True, f=FB),
                                                 text(big, (x+18)*K, (y+40)*K, ('● ' + p) if p else '', 14, center=True, col=(180, 120, 20))))
    d.rectangle([4, 222, SW-5, 236], fill=hx('#fff6dc'), outline=BLK)
    cbs.append(lambda big: text(big, 8*K, 224.5*K, '꾸미기 전용 · 옷 · 모자 · 선글라스 따로 입어요', 16, col=(80, 70, 60)))
    box(d, 4, 244, 78, 266); box(d, 82, 244, SW-5, 266, fill=hx('#ffd040'))
    cbs.append(lambda big: text(big, 41*K, 248*K, '벗기', 24, center=True))
    cbs.append(lambda big: text(big, (82 + SW - 5)/2*K, 248*K, '사기 ● 330', 24, center=True, f=FB))
    return finish(im, cbs)

def scr_items():
    im = Image.new('RGB', (SW, SH), hx('#3a4a6a')); cbs = []
    d = ImageDraw.Draw(im)
    header(d, cbs); tabs(d, cbs, 3)
    # 라면
    box(d, 4, 46, SW-5, 140, fill=hx('#fff6dc'))
    rp = zoomed(lambda s: ramen(ImageDraw.Draw(s), 2, 10), 14, 20, 3)
    im.paste(rp, (10, 52), rp); d = ImageDraw.Draw(im)
    d.rectangle([10, 118, 52, 132], fill=hx('#ffd040'), outline=BLK)
    cbs.append(lambda big: (text(big, 58*K, 50*K, '컵라면', 28, f=FB),
                            text(big, 58*K, 63*K, '보유 2개 · 3개 ● 30', 16, col=(180, 120, 20), f=FB),
                            text(big, 58*K, 74*K, '먹으면 든든해져요!', 18),
                            text(big, 58*K, 84*K, '다음 10번 챔질 게이지 +15%', 16, col=(90, 90, 110)),
                            text(big, 58*K, 94*K, '실제 기온 5℃ 이하면', 16, col=(40, 110, 170), f=FB),
                            text(big, 58*K, 103*K, '효과 20번 (2배)', 16, col=(40, 110, 170), f=FB),
                            text(big, 31*K, 120*K, '사기', 22, center=True, f=FB),
                            text(big, 58*K, 120*K, '채널 사람들에게 김이 보여요', 15, col=(90, 90, 110))))
    # 낚시 의자
    box(d, 4, 146, SW-5, 236, fill=(248, 248, 240))
    cp = zoomed(lambda s: chair(ImageDraw.Draw(s), 1, 9), 14, 20, 3)
    im.paste(cp, (10, 150), cp); d = ImageDraw.Draw(im)
    d.rectangle([10, 214, 52, 228], fill=hx('#ffd040'), outline=BLK)
    cbs.append(lambda big: (text(big, 58*K, 150*K, '낚시 의자', 28, f=FB),
                            text(big, 58*K, 163*K, '한 번 사면 계속 ● 250', 16, col=(180, 120, 20), f=FB),
                            text(big, 58*K, 174*K, '앉아서 느긋하게 기다려요', 18),
                            text(big, 58*K, 184*K, '입질 기다리는 시간 -10%', 16, col=(90, 90, 110)),
                            text(big, 58*K, 194*K, '갯바위 · 배에서도 앉아요', 16, col=(90, 90, 110)),
                            text(big, 31*K, 216*K, '사기', 22, center=True, f=FB),
                            text(big, 58*K, 216*K, '켜기 / 끄기는 장비에서', 15, col=(90, 90, 110))))
    d.rectangle([4, 244, SW-5, 266], fill=hx('#2a3a58'), outline=hx('#8aa0c8'))
    cbs.append(lambda big: (text(big, 8*K, 246*K, '라면은 낚시 화면 왼쪽 아래 버튼으로 먹어요', 15, col=(230, 236, 250)),
                            text(big, 8*K, 255*K, '(기다리는 중에만 · 효과 중엔 날씨 칩 옆에 남은 횟수)', 14, col=(180, 200, 240))))
    return finish(im, cbs)

def scr_channel():
    im = T.portrait_bg(D.busan, top=40); cbs = []
    d = ImageDraw.Draw(im)
    BP.fore_pier(d)
    # 1: 밀짚모자, 2: 의자+라면(나), 3: 선장모자, 4: 캡
    specs = [(10, 'straw', '#3a9a6a', False, False), (42, 'beanie', '#e05040', True, True),
             (78, 'captain', '#3a70c0', False, False), (112, 'cap', '#f0a030', True, False)]
    for i, (x, h, coat, sit, eat) in enumerate(specs):
        y = 166 if sit else 162
        by = 130 + (i*9) % 16
        if sit: chair(d, x-1, 174)
        BP.back_fisher(im, x, y, coat, by, bite=(i == 2))
        d = ImageDraw.Draw(im)
        d.rectangle([x+1, y-4, x+8, y+2], fill=(0, 0, 0, 0)) if False else None
        hat(d, h, x+1, y+2, back=True)
        if eat: ramen(d, x+11, y+5)
        if sit: d.rectangle([x+2, y+13, x+7, y+15], fill=hx(coat))  # 앉은 다리 가림
    d.polygon([(45, 154), (51, 154), (48, 157)], fill=hx('#ffd040'), outline=BLK)
    box(d, 3, 3, 118, 18)
    box(d, 3, 21, 82, 33); T.wx_icon(d, 6, 23, 'moon')
    box(d, 4, 218, SW-5, 248)
    box(d, 4, 254, 46, 280); box(d, 50, 254, SW-5, 280, fill=hx('#ffd040'))
    rp = zoomed(lambda s: ramen(ImageDraw.Draw(s), 2, 9, steam=False), 14, 20, 1)
    im.paste(rp, (8, 257), rp)
    cbs.append(lambda big: (text(big, 7*K, 4*K, '부산 · 민락 방파제 1채널 4/8', 18, f=FB),
                            text(big, 16*K, 22.5*K, '맑음 2℃ · 라면 효과 18', 16),
                            text(big, 10*K, 221*K, '라면 먹는 중… 든든해요!', 22, f=FB),
                            text(big, 10*K, 233*K, '추운 날이라 효과 2배 (18번 남음)', 18, col=(90, 90, 110)),
                            text(big, 30*K, 260*K, '라면', 20, center=True),
                            text(big, 30*K, 270*K, '×1', 14, center=True, col=(90, 90, 110)),
                            text(big, (50 + SW - 5)/2*K, 258*K, 'START', 34, center=True, f=FB)))
    return finish(im, cbs)

if __name__ == '__main__':
    items = [('상점 · 의상', '모자 5종 · 선글라스 3종', scr_outfit()),
             ('상점 · 아이템', '컵라면 · 낚시 의자', scr_items()),
             ('채널에서 보이는 모습', '의자에 앉아 라면 먹는 나(▼)', scr_channel())]
    PW, PH, G, LAB = SW*K, SH*K, 24, 90
    sheet = Image.new('RGB', (len(items)*PW + (len(items)+1)*G, PH + LAB + 2*G), (30, 28, 40))
    sd = ImageDraw.Draw(sheet)
    for i, (t, s, img) in enumerate(items):
        x = G + i*(PW + G)
        sheet.paste(img, (x, G + LAB))
        sd.rectangle([x-3, G+LAB-3, x+PW+2, G+LAB+PH+2], outline=(240, 240, 248), width=3)
        sd.text((x, G), t, font=F(34, FB), fill=(255, 220, 120))
        sd.text((x, G + 46), s, font=F(24), fill=(230, 230, 240))
    sheet.save('/home/claude/landmarks/상점 의상·아이템 시안.png')
    print('ok')
