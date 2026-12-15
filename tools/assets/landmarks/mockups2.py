import sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/landmarks')
import draw as D
import title_mockups as T
from title_mockups import SW, SH, K, BLK, hx, box, text, logo, finish, FB

def dim(im, a=0.45):
    ov = Image.new('RGB', im.size, (16, 14, 30))
    out = Image.blend(im, ov, a)
    return out

def chip_profile(im, cbs, nick='바다곰', lv=12):
    d = ImageDraw.Draw(im)
    box(d, 3, 3, 70, 19)
    d.rectangle([6, 6, 15, 16], fill=hx('#a8d8f0'), outline=BLK)
    d.rectangle([8, 7, 13, 9], fill=hx('#3060b0')); d.rectangle([8, 10, 13, 14], fill=hx('#f8d0a8'))
    d.point((9, 12), fill=BLK); d.point((12, 12), fill=BLK)
    box(d, 104, 3, SW-4, 19)
    d.ellipse([108, 7, 115, 14], fill=hx('#ffd040'), outline=BLK); d.point((111, 10), fill=hx('#c89020'))
    def cb(big):
        text(big, 18*K, 3.6*K, nick, 22, f=FB)
        text(big, 50*K, 5.4*K, f'Lv.{lv}', 16, col=(90, 90, 110))
        text(big, 118*K, 4.2*K, '1,240', 22)
    cbs.append(cb)

def icon(d, kind, x, y):
    if kind == 'shop':
        d.rectangle([x+2, y+5, x+13, y+14], fill=hx('#f0a040'), outline=BLK)
        d.arc([x+4, y, x+11, y+9], 180, 360, fill=BLK)
        d.ellipse([x+6, y+8, x+9, y+11], fill=hx('#ffd040'), outline=BLK)
    elif kind == 'dex':
        d.rectangle([x+1, y+1, x+14, y+14], fill=hx('#3a78c0'), outline=BLK)
        d.line([x+7, y+1, x+7, y+14], fill=BLK)
        d.ellipse([x+3, y+6, x+12, y+10], fill=hx('#ffd040'), outline=BLK)
    elif kind == 'friend':
        for ox, c in ((0, '#e05040'), (6, '#3a9a6a')):
            d.ellipse([x+1+ox, y+1, x+7+ox, y+7], fill=hx('#f8d0a8'), outline=BLK)
            d.rectangle([x+ox, y+8, x+8+ox, y+14], fill=hx(c), outline=BLK)
    elif kind == 'quest':
        d.rectangle([x+2, y+1, x+13, y+14], fill=hx('#f4e8c8'), outline=BLK)
        for yy in (4, 7, 10): d.line([x+4, y+yy, x+11, y+yy], fill=hx('#a08868'))
        d.rectangle([x+11, y-1, x+15, y+5], fill=hx('#e03030'), outline=BLK)
    elif kind == 'board':
        d.rectangle([x+1, y+2, x+14, y+13], fill=hx('#c89a5a'), outline=BLK)
        d.rectangle([x+3, y+4, x+8, y+8], fill=hx('#fff8a0'), outline=BLK)
        d.rectangle([x+7, y+7, x+12, y+11], fill=hx('#a0e0ff'), outline=BLK)

def fish_icon(d, x, y, c='#a0a8b8'):
    d.ellipse([x, y, x+10, y+5], fill=hx(c), outline=BLK)
    d.polygon([(x+10, y+2), (x+14, y-1), (x+14, y+6)], fill=hx(c), outline=BLK)
    d.point((x+2, y+2), fill=BLK)

def big_sprite(coat='#e05040', s=3):
    sp = Image.new('RGBA', (26, 22))
    T.fisher(sp, 0, 5, coat=coat)
    return sp.resize((26*s, 22*s), Image.NEAREST)

# ===== A. 첫 화면 (2안) + 내 정보 칩 + 메뉴 버튼
def scr_title():
    im = T.portrait_bg(D.yeosu, top=96); cbs = []
    d = ImageDraw.Draw(im)
    for i in range(9):
        x = SW//2 - 36 + i*9
        d.rectangle([x, 186, x+4, 190], fill=hx('#ffd040') if i == 7 else hx('#f0f0f4'), outline=BLK)
    box(d, 24, 200, 136, 226, fill=hx('#ffd040'))
    box(d, 24, 234, 136, 254)
    for i in range(3): d.rectangle([34, 240 + i*4, 44, 241 + i*4], fill=BLK)
    chip_profile(im, cbs)
    def cb(big):
        logo(big, SW*K/2, 66)
        text(big, SW*K/2, 166*K, '여수 · 오동도', 26, col=(255, 255, 255), center=True, stroke=3)
        text(big, SW*K/2, 203*K, '게임하기 ▶', 36, center=True, f=FB)
        text(big, 88*K, 237*K, '메뉴', 28, center=True, f=FB)
    cbs.insert(0, cb)
    return finish(im, cbs)

# ===== B. 메뉴 열림
def scr_menu():
    im = dim(T.portrait_bg(D.yeosu, top=96)); cbs = []
    d = ImageDraw.Draw(im)
    box(d, 12, 48, SW-13, 252)
    d.rectangle([SW-28, 52, SW-17, 62], fill=hx('#e05040'), outline=BLK)
    tiles = [('shop', '상점', 20, 70), ('dex', '도감', 82, 70), ('friend', '친구', 20, 128), ('quest', '퀘스트', 82, 128)]
    for k, _, x, y in tiles:
        box(d, x, y, x+57, y+52, fill=hx('#fff6dc'))
        ic = Image.new('RGBA', (18, 18)); icon(ImageDraw.Draw(ic), k, 1, 1)
        im.paste(ic.resize((36, 36), Image.NEAREST), (x+11, y+5), ic.resize((36, 36), Image.NEAREST))
    d = ImageDraw.Draw(im)
    d.ellipse([132, 126, 140, 134], fill=hx('#ff3030'), outline=BLK)
    d.ellipse([132, 68, 140, 76], fill=hx('#ff3030'), outline=BLK)
    box(d, 20, 188, SW-21, 236, fill=hx('#e8f6ff'))
    ic = Image.new('RGBA', (18, 18)); icon(ImageDraw.Draw(ic), 'board', 1, 1)
    im.paste(ic.resize((36, 36), Image.NEAREST), (26, 194), ic.resize((36, 36), Image.NEAREST))
    chip_profile(im, cbs)
    def cb(big):
        text(big, 20*K, 51*K, '메뉴', 30, f=FB)
        text(big, (SW-22.5)*K, 51.5*K, 'X', 22, col=(255, 255, 255), center=True, f=FB)
        for _, t, x, y in tiles:
            text(big, (x+28.5)*K, (y+39)*K, t, 26, center=True, f=FB)
        text(big, 66*K, 197*K, '자유게시판', 26, f=FB)
        text(big, 66*K, 208*K, '조황 · 비법 · 질문', 18, col=(90, 90, 110))
        text(big, 66*K, 217*K, 'NEW', 18, col=(220, 60, 40), f=FB)
        text(big, SW*K/2, 241*K, '빨간 점 = 받을 보상 · 새 소식', 18, col=(90, 90, 110), center=True)
    cbs.insert(0, cb)
    return finish(im, cbs)

# ===== C. 내 정보
REGD = [('인천', 6, 14), ('태안', 3, 12), ('목포', 9, 15), ('강릉', 2, 13), ('포항', 5, 12),
        ('부산', 12, 18), ('통영', 4, 13), ('여수', 7, 14), ('제주', 11, 17)]
def scr_profile():
    im = dim(T.portrait_bg(D.busan, top=96), .6); cbs = []
    d = ImageDraw.Draw(im)
    box(d, 6, 6, SW-7, SH-7)
    d.rectangle([SW-22, 10, SW-11, 20], fill=hx('#e05040'), outline=BLK)
    d.rectangle([12, 26, 58, 74], fill=hx('#a8d8f0'), outline=BLK)
    d.rectangle([13, 62, 57, 73], fill=hx('#9a9aa8'))
    sp = big_sprite()
    c = sp.crop((0, 0, 45, 47)); im.paste(c, (13, 27), c)
    d = ImageDraw.Draw(im)
    d.rectangle([64, 46, 120, 56], fill=hx('#ffd040'), outline=BLK)
    d.rectangle([124, 46, SW-13, 56], fill=hx('#e8e8f0'), outline=BLK)
    # 기록 줄
    for i in range(4):
        y = 78 + i*11
        d.line([12, y+11, SW-13, y+11], fill=hx('#c8c8d4'))
    fish_icon(d, 128, 112, '#e86a60')
    # 지역 도감 막대
    for i, (n, a, b) in enumerate(REGD):
        y = 136 + i*10
        d.rectangle([40, y+2, 120, y+7], fill=hx('#e0e0e8'), outline=BLK)
        d.rectangle([41, y+3, 41 + int(78*a/b), y+6], fill=hx('#ffb030' if a == b else '#4ab0e0'))
    # 한정 아이템
    d.rectangle([12, 234, SW-13, 258], fill=hx('#fff6dc'), outline=BLK)
    d.line([24, 240, 24, 252], fill=hx('#e8e8f0')); d.ellipse([20, 244, 28, 252], fill=hx('#ff60a0'), outline=BLK)
    for j in range(6):
        import math
        a = j * math.pi / 3; d.point((int(24 + math.cos(a)*6), int(240 + math.sin(a)*5)), fill=hx('#ffd040'))
    d.rectangle([40, 238, 52, 250], fill=hx('#ffd040'), outline=BLK); d.point((46, 244), fill=BLK)
    box(d, 12, 264, 82, 278, fill=hx('#ffd040')); box(d, 88, 264, SW-13, 278)
    def cb(big):
        text(big, 12*K, 9*K, '내 정보', 30, f=FB)
        text(big, (SW-16.5)*K, 9.5*K, 'X', 22, col=(255, 255, 255), center=True, f=FB)
        text(big, 64*K, 25*K, '바다곰', 34, f=FB)
        text(big, 64*K, 37*K, 'Lv.12 · 내 지역 부산', 20, col=(90, 90, 110))
        text(big, 66*K, 46.6*K, '★ 광안 불꽃 단골', 18, f=FB)
        text(big, 126*K, 46.8*K, 'AB12CD', 17)
        text(big, 64*K, 59*K, '친구 코드 ↑ 누르면 복사', 16, col=(120, 120, 136))
        rows = [('점수', '48,320점'), ('코인', '1,240'), ('낚시대', '일반 낚시대 +3'), ('최대어', '참돔 3.2kg')]
        for i, (k, v) in enumerate(rows):
            text(big, 12*K, (78.5 + i*11)*K, k, 20, col=(90, 90, 110)); text(big, 50*K, (78.5 + i*11)*K, v, 20, f=FB)
        text(big, 12*K, 124*K, '지역 도감  59 / 128', 22, f=FB)
        for i, (n, a, b) in enumerate(REGD):
            y = 136 + i*10
            text(big, 12*K, (y-0.5)*K, n, 18)
            text(big, 124*K, (y-0.5)*K, f'{a}/{b}', 18, col=(90, 90, 110))
        text(big, 58*K, 235*K, '한정 아이템', 20, f=FB)
        text(big, 58*K, 245*K, '불꽃 찌 · 금빛 깃발', 18, col=(90, 90, 110))
        text(big, 47*K, 266*K, '옷 바꾸기', 22, center=True, f=FB)
        text(big, (88 + SW - 13)/2*K, 266*K, '기록 자세히', 22, center=True)
    cbs.insert(0, cb)
    return finish(im, cbs)

# ===== D. 채널에서 다른 사람 누르기
def scr_other():
    im = T.portrait_bg(D.busan, top=60); cbs = []
    d = ImageDraw.Draw(im)
    d.rectangle([0, 160, SW, 172], fill=hx('#9a9aa8'), outline=BLK)
    for x in range(0, SW, 8): d.line([x, 161, x, 171], fill=hx('#7a7a88'))
    coats = ['#e05040', '#3a9a6a', '#8a60d0', '#f0a030', '#3a70c0', '#d05090']
    for i, c in enumerate(coats):
        T.fisher(im, 2 + i*25, 144, coat=c)
    d = ImageDraw.Draw(im)
    # 내 캐릭터 표시
    d.polygon([(103, 138), (109, 138), (106, 141)], fill=hx('#ffd040'), outline=BLK)
    # 누른 사람(2번째) 위 표시 + 카드
    d.rectangle([26, 141, 37, 160], outline=hx('#ffd040'))
    box(d, 8, 178, SW-9, 262)
    d.polygon([(30, 178), (36, 172), (42, 178)], fill=(248, 248, 240), outline=BLK)
    d.rectangle([14, 184, 42, 212], fill=hx('#a8d8f0'), outline=BLK)
    sp = big_sprite('#3a9a6a', 2).crop((0, 0, 30, 44))
    im.paste(sp.resize((27, 40), Image.NEAREST).crop((0, 0, 27, 27)), (15, 185), sp.resize((27, 40), Image.NEAREST).crop((0, 0, 27, 27)))
    d = ImageDraw.Draw(im)
    fish_icon(d, 50, 220, '#6a8ab8')
    box(d, 14, 238, 82, 256, fill=hx('#ffd040'))
    for i in range(4):
        bx = 88 + i*16; box(d, bx, 238, bx+14, 256)
        d.ellipse([bx+3, 242, bx+11, 251], fill=hx('#ffd040'), outline=BLK)
        d.point((bx+5, 245), fill=BLK); d.point((bx+9, 245), fill=BLK)
        if i == 0: d.line([bx+5, 248, bx+9, 248], fill=BLK); d.point((bx+4, 247), fill=BLK); d.point((bx+10, 247), fill=BLK)
        if i == 1: d.rectangle([bx+5, 247, bx+9, 249], fill=hx('#c03030'))
        if i == 2: d.ellipse([bx+6, 247, bx+8, 250], fill=BLK)
        if i == 3:
            d.line([bx+5, 248, bx+9, 248], fill=BLK)
            for (px, py, c) in ((bx+2, 240, '#ff60a0'), (bx+12, 241, '#40c0ff'), (bx+1, 253, '#60e080'), (bx+12, 252, '#ff9030')):
                d.point((px, py), fill=hx(c))
    box(d, 3, 3, 118, 19)
    def cb(big):
        text(big, 7*K, 4.4*K, '부산 · 방파제 1채널  6/8', 20, f=FB)
        text(big, 48*K, 183*K, '갯바위왕', 30, f=FB)
        text(big, 48*K, 194*K, '★ 갯바위 장인 · Lv.27', 18, col=(200, 70, 40))
        text(big, 48*K, 203*K, '내 지역 제주 · 도감 87', 18, col=(90, 90, 110))
        text(big, 66*K, 217*K, '최대어 방어 6.1kg', 20, f=FB)
        text(big, 48*K, 241*K, '친구 추가', 24, center=True, f=FB)
        text(big, SW*K/2, 141*K, '', 1)
    cbs.insert(0, cb)
    # 위쪽 조과 알림
    d.rectangle([20, 24, SW-21, 36], fill=hx('#fff6a0'), outline=BLK)
    cbs.append(lambda big: text(big, SW*K/2, 25.5*K, '갯바위왕님이 감성돔 1.8kg!', 20, center=True, f=FB))
    return finish(im, cbs)

# ===== E. 자유게시판
POSTS = [('조황', '부산·방파제', '비 그친 뒤 방파제 끝 감성돔', '갯바위왕', 24, 6, '1시간 전', ('감성돔 1.8kg', '#a0a8b8')),
         ('비법', '여수·집어등 배', '밤 9시 넘으면 주황 에기가 최고', '오징어부자', 41, 12, '어제', None),
         ('조황', '제주·먼바다', '파도 높음 + 메탈지그 = 방어 대박', '바다곰', 18, 3, '어제', ('방어 4.3kg', '#6a8ab8')),
         ('질문', '목포·갯바위', '갯지렁이 vs 크릴 뭐가 나아요?', '초보낚시', 3, 9, '2일 전', None)]
TAGC = {'조황': '#4ab0e0', '비법': '#f0a030', '질문': '#8a60d0'}
def scr_board():
    im = Image.new('RGB', (SW, SH), hx('#3a4a6a')); cbs = []
    d = ImageDraw.Draw(im)
    box(d, 0, 0, SW-1, 22)
    for i, t in enumerate(['전체', '조황', '비법', '질문']):
        c = hx('#ffd040') if i == 0 else (248, 248, 240)
        d.rectangle([4 + i*30, 26, 31 + i*30, 38], fill=c, outline=BLK)
    d.rectangle([126, 26, SW-5, 38], fill=(248, 248, 240), outline=BLK)
    y = 44
    ys = []
    for p in POSTS:
        h = 50 if p[7] else 40
        box(d, 4, y, SW-5, y+h)
        d.rectangle([8, y+4, 26, y+12], fill=hx(TAGC[p[0]]), outline=BLK)
        d.rectangle([29, y+4, 29 + len(p[1])*5 + 6, y+12], fill=hx('#e8e8f0'), outline=BLK)
        if p[7]:
            d.rectangle([8, y+26, 80, y+37], fill=hx('#eef8ff'), outline=BLK)
            fish_icon(d, 11, y+29, p[7][1])
        ys.append((y, h)); y += h + 4
    box(d, 96, SH-30, SW-6, SH-8, fill=hx('#ffd040'))
    def cb(big):
        text(big, 8*K, 3*K, '‹  자유게시판', 30, f=FB)
        for i, t in enumerate(['전체', '조황', '비법', '질문']):
            text(big, (17.5 + i*30)*K, 27*K, t, 20, center=True, f=FB)
        text(big, 143*K, 27*K, '부산 ▼', 18, center=True)
        for p, (y, h) in zip(POSTS, ys):
            text(big, 17*K, (y+3.6)*K, p[0], 17, center=True, col=(255, 255, 255), f=FB)
            text(big, 32*K, (y+3.6)*K, p[1], 16)
            text(big, 8*K, (y+14)*K, p[2], 21, f=FB)
            if p[7]: text(big, 28*K, (y+27)*K, p[7][0], 18, f=FB)
            yy = y + h - 11
            text(big, 8*K, yy*K, f'{p[3]} · {p[6]}', 16, col=(110, 110, 126))
            text(big, 104*K, yy*K, f'추천 {p[4]}  댓글 {p[5]}', 16, col=(110, 110, 126))
            text(big, 148*K, (y+3)*K, '⋯', 20, col=(110, 110, 126))
        text(big, (96 + SW - 6)/2*K, (SH-27)*K, '글쓰기 +', 28, center=True, f=FB)
        text(big, 6*K, (SH-29)*K, '⋯ = 신고 · 차단', 18, col=(230, 230, 240))
        text(big, 6*K, (SH-20)*K, '조과 카드는 자동 첨부', 18, col=(230, 230, 240))
    cbs.insert(0, cb)
    return finish(im, cbs)

if __name__ == '__main__':
    from title_mockups import F
    items = [('A 첫 화면 (2안)', '왼쪽 위 내 정보 · 메뉴 버튼', scr_title()),
             ('B 메뉴', '상점 · 도감 · 친구 · 퀘스트', scr_menu()),
             ('C 내 정보', '왼쪽 위 칩을 누르면', scr_profile()),
             ('D 다른 사람 카드', '채널에서 캐릭터를 누르면', scr_other()),
             ('E 자유게시판 (제안)', '조황 · 비법 · 질문', scr_board())]
    PW, PH, G, LAB = SW*K, SH*K, 24, 90
    sheet = Image.new('RGB', (len(items)*PW + (len(items)+1)*G, PH + LAB + 2*G), (30, 28, 40))
    sd = ImageDraw.Draw(sheet)
    for i, (t, s, img) in enumerate(items):
        x = G + i*(PW + G)
        sheet.paste(img, (x, G + LAB))
        sd.rectangle([x-3, G+LAB-3, x+PW+2, G+LAB+PH+2], outline=(240, 240, 248), width=3)
        sd.text((x, G), t, font=F(34, FB), fill=(255, 220, 120))
        sd.text((x, G + 46), s, font=F(24), fill=(230, 230, 240))
    sheet.save('/home/claude/landmarks/메뉴·내정보·게시판 시안.png')
    print('ok')
