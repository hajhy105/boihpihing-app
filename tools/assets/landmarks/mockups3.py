import sys
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/landmarks')
import title_mockups as T
from title_mockups import SW, SH, K, BLK, hx, box, text, finish, FB, F
from mockups2 import fish_icon, dim, scr_board

BG = '#3a4a6a'

def header(d, cbs, title):
    box(d, 0, 0, SW-1, 22)
    cbs.append(lambda big: text(big, 8*K, 3*K, '‹  ' + title, 30, f=FB))

def chips(d, cbs, y, label, items, sel, x0=6, w=None):
    """한 줄 고르기: items 글자 길이에 맞춰 칩"""
    cbs.append(lambda big, y=y, label=label: text(big, x0*K, (y-11)*K, label, 20, col=(255, 255, 255), f=FB))
    x = x0
    for i, it in enumerate(items):
        ww = w or (len(it)*6 + 8)
        on = i in sel
        d.rectangle([x, y, x+ww, y+12], fill=hx('#ffd040') if on else (248, 248, 240), outline=BLK)
        cbs.append(lambda big, x=x, ww=ww, it=it, on=on: text(big, (x + ww/2)*K, (y+1)*K, it, 18, center=True, f=FB if on else T.FBo))
        x += ww + 3

# ===== F. 조황 올리기
def scr_report():
    im = Image.new('RGB', (SW, SH), hx(BG)); cbs = []
    d = ImageDraw.Draw(im)
    header(d, cbs, '조황 올리기')
    chips(d, cbs, 36, '지역 · 포인트', ['부산', '여수', '제주', '더보기'], {0})
    chips(d, cbs, 50, '', ['이기대', '다대포', '태종대', '직접 입력'], {0})
    chips(d, cbs, 76, '어종', ['감성돔', '벵에돔', '볼락', '+'], {0})
    # 마릿수·크기
    cbs.append(lambda big: text(big, 6*K, 91*K, '마릿수 · 최대 크기', 20, col=(255, 255, 255), f=FB))
    for i, (v, x) in enumerate([('- 3마리 +', 6), ('최대 38cm', 70)]):
        d.rectangle([x, 102, x+58, 114], fill=(248, 248, 240), outline=BLK)
        cbs.append(lambda big, v=v, x=x: text(big, (x+29)*K, 103*K, v, 18, center=True, f=FB))
    chips(d, cbs, 128, '미끼 · 채비', ['크릴', '갯지렁이', '구멍찌', '루어'], {0, 2})
    chips(d, cbs, 152, '시간 · 물때', ['새벽', '낮', '밤', '들물', '날물'], {0, 3})
    # 한 줄 메모
    cbs.append(lambda big: text(big, 6*K, 165*K, '한 줄 메모 (40자)', 20, col=(255, 255, 255), f=FB))
    box(d, 6, 176, SW-7, 192)
    cbs.append(lambda big: text(big, 10*K, 179*K, '동틀 무렵 30분 반짝 입질!', 18))
    cbs.append(lambda big: text(big, (SW-20)*K, 185*K, '13/40', 14, col=(120, 120, 136)))
    # 자동으로 붙는 것
    d.rectangle([6, 198, SW-7, 222], fill=hx('#2a3a58'), outline=hx('#8aa0c8'))
    cbs.append(lambda big: text(big, 10*K, 200*K, '자동으로 붙어요', 18, col=(180, 200, 240), f=FB))
    cbs.append(lambda big: text(big, 10*K, 210*K, '12/9 (화) · 부산 맑음 6℃ · 파고 0.5m', 18, col=(230, 236, 250)))
    # 미리보기
    box(d, 6, 228, SW-7, 252)
    d.rectangle([10, 232, 28, 240], fill=hx('#4ab0e0'), outline=BLK)
    cbs.append(lambda big: text(big, 19*K, 232.4*K, '조황', 16, center=True, col=(255, 255, 255), f=FB))
    cbs.append(lambda big: text(big, 31*K, 231.5*K, '[부산·이기대] 감성돔 3마리 · 38cm', 18, f=FB))
    cbs.append(lambda big: text(big, 10*K, 242*K, '새벽 들물 · 크릴 구멍찌 · 동틀 무렵 30분…', 16, col=(90, 90, 110)))
    box(d, 30, 260, 130, 280, fill=hx('#ffd040'))
    cbs.append(lambda big: text(big, 80*K, 262.5*K, '조황 올리기', 28, center=True, f=FB))
    cbs.insert(0, lambda big: None)
    return finish(im, cbs)

# ===== G. 비법 글쓰기
def scr_write():
    im = Image.new('RGB', (SW, SH), hx(BG)); cbs = []
    d = ImageDraw.Draw(im)
    header(d, cbs, '글쓰기')
    chips(d, cbs, 36, '분류', ['조황', '비법', '질문'], {1}, w=30)
    chips(d, cbs, 60, '관련 (선택)', ['감성돔', '부산', '구멍찌', '+'], {0, 2})
    cbs.append(lambda big: text(big, 6*K, 76*K, '제목', 20, col=(255, 255, 255), f=FB))
    box(d, 6, 87, SW-7, 101)
    cbs.append(lambda big: text(big, 10*K, 89.5*K, '감성돔 목줄은 길고 가늘게', 20, f=FB))
    cbs.append(lambda big: text(big, 6*K, 104*K, '내용 (500자)', 20, col=(255, 255, 255), f=FB))
    box(d, 6, 115, SW-7, 196)
    body = ['겨울 감성돔은 예민해서 목줄을', '1.5호로 내리고 3m 넘게 길게 써요.', '밑밥은 한 번에 많이 말고 조금씩', '자주 뿌려야 찌 주변에 오래 머물러요.', '', '입질이 약하면 찌를 한 단계 가볍게!']
    for i, l in enumerate(body):
        cbs.append(lambda big, i=i, l=l: text(big, 10*K, (118 + i*10)*K, l, 18))
    cbs.append(lambda big: text(big, (SW-26)*K, 188*K, '112/500', 14, col=(120, 120, 136)))
    # 안내
    d.rectangle([6, 202, SW-7, 244], fill=hx('#fff6dc'), outline=BLK)
    rules = ['• 전화번호 · 링크 · 욕설은 자동으로 막혀요', '• 낚시 금지 · 출입 통제 구역은 올리지 마세요', '• 하루 5개까지 쓸 수 있어요', '• 사진은 아직 못 올려요']
    for i, r in enumerate(rules):
        cbs.append(lambda big, i=i, r=r: text(big, 10*K, (204 + i*9.6)*K, r, 16, col=(80, 70, 60)))
    box(d, 6, 254, 76, 276); box(d, 82, 254, SW-7, 276, fill=hx('#ffd040'))
    cbs.append(lambda big: text(big, 41*K, 258*K, '취소', 26, center=True))
    cbs.append(lambda big: text(big, (82 + SW - 7)/2*K, 258*K, '올리기', 26, center=True, f=FB))
    return finish(im, cbs)

# ===== H. 글 보기 + 댓글
def scr_view():
    im = Image.new('RGB', (SW, SH), hx(BG)); cbs = []
    d = ImageDraw.Draw(im)
    header(d, cbs, '비법')
    box(d, 4, 26, SW-5, 140)
    d.rectangle([8, 30, 26, 38], fill=hx('#f0a030'), outline=BLK)
    cbs.append(lambda big: text(big, 17*K, 30.4*K, '비법', 16, center=True, col=(255, 255, 255), f=FB))
    for i, t in enumerate(['감성돔', '부산', '구멍찌']):
        x = 30 + i*30; d.rectangle([x, 30, x+27, 38], fill=hx('#e8e8f0'), outline=BLK)
        cbs.append(lambda big, x=x, t=t: text(big, (x+13.5)*K, 30.4*K, t, 15, center=True))
    cbs.append(lambda big: text(big, 148*K, 28*K, '⋯', 22, col=(110, 110, 126)))
    cbs.append(lambda big: text(big, 8*K, 42*K, '감성돔 목줄은 길고 가늘게', 24, f=FB))
    cbs.append(lambda big: text(big, 8*K, 54*K, '갯바위왕 · ★ 갯바위 장인 · 1시간 전', 16, col=(110, 110, 126)))
    d.line([8, 64, SW-9, 64], fill=hx('#c8c8d4'))
    body = ['겨울 감성돔은 예민해서 목줄을', '1.5호로 내리고 3m 넘게 길게 써요.', '밑밥은 한 번에 많이 말고 조금씩', '자주 뿌려야 찌 주변에 오래 머물러요.', '입질이 약하면 찌를 한 단계 가볍게!']
    for i, l in enumerate(body):
        cbs.append(lambda big, i=i, l=l: text(big, 8*K, (68 + i*10)*K, l, 18))
    d.rectangle([8, 122, 52, 135], fill=hx('#ffd040'), outline=BLK)
    d.rectangle([56, 122, 100, 135], fill=(248, 248, 240), outline=BLK)
    cbs.append(lambda big: text(big, 30*K, 123.5*K, '추천 41', 18, center=True, f=FB))
    cbs.append(lambda big: text(big, 78*K, 123.5*K, '저장', 18, center=True))
    # 댓글
    cbs.append(lambda big: text(big, 6*K, 145*K, '댓글 3', 22, col=(255, 255, 255), f=FB))
    cm = [('바다곰', '1.5호로 바꾸니까 진짜 입질 늘었어요!', '30분 전'), ('초보낚시', '밑밥은 몇 분 간격으로 뿌려요?', '20분 전'), ('갯바위왕', '2~3분마다 한 주먹씩이요 :)', '10분 전')]
    for i, (n, c, t) in enumerate(cm):
        y = 158 + i*30
        box(d, 4, y, SW-5, y+26)
        cbs.append(lambda big, y=y, n=n, t=t: text(big, 8*K, (y+2.5)*K, f'{n} · {t}', 16, col=(110, 110, 126), f=FB))
        cbs.append(lambda big, y=y, c=c: text(big, 8*K, (y+12.5)*K, c, 18))
        cbs.append(lambda big, y=y: text(big, 148*K, (y+1)*K, '⋯', 20, col=(110, 110, 126)))
    box(d, 4, SH-22, 120, SH-6); box(d, 124, SH-22, SW-5, SH-6, fill=hx('#ffd040'))
    cbs.append(lambda big: text(big, 9*K, (SH-19)*K, '댓글 쓰기 (100자)', 18, col=(140, 140, 156)))
    cbs.append(lambda big: text(big, (124 + SW - 5)/2*K, (SH-19)*K, '등록', 20, center=True, f=FB))
    return finish(im, cbs)

# ===== I. 신고 · 차단
def scr_report_abuse():
    base = scr_view().resize((SW, SH), Image.NEAREST)
    im = dim(base, .55); cbs = []
    d = ImageDraw.Draw(im)
    box(d, 10, 70, SW-11, 262)
    cbs.append(lambda big: text(big, 16*K, 74*K, '이 글 신고하기', 28, f=FB))
    opts = ['욕설 · 비방', '광고 · 연락처 · 링크', '위험 · 낚시 금지 구역', '거짓 조황', '그 밖의 이유']
    for i, o in enumerate(opts):
        y = 92 + i*18
        on = i == 2
        d.rectangle([16, y, SW-17, y+14], fill=hx('#ffd040') if on else (248, 248, 240), outline=BLK)
        d.ellipse([20, y+3, 28, y+11], fill=(255, 255, 255), outline=BLK)
        if on: d.ellipse([22, y+5, 26, y+9], fill=BLK)
        cbs.append(lambda big, y=y, o=o, on=on: text(big, 33*K, (y+2)*K, o, 20, f=FB if on else T.FBo))
    d.rectangle([16, 186, SW-17, 206], fill=hx('#fff6dc'), outline=BLK)
    cbs.append(lambda big: text(big, 20*K, 188*K, '신고가 3번 모이면 바로 숨겨지고', 16, col=(80, 70, 60)))
    cbs.append(lambda big: text(big, 20*K, 197*K, '운영자가 확인해요', 16, col=(80, 70, 60)))
    d.rectangle([16, 212, SW-17, 226], fill=(248, 248, 240), outline=BLK)
    d.rectangle([20, 215, 28, 223], fill=(255, 255, 255), outline=BLK); d.line([21, 219, 23, 222, 27, 216], fill=BLK)
    cbs.append(lambda big: text(big, 33*K, 214*K, '갯바위왕님 글 안 보기 (차단)', 18))
    box(d, 16, 234, 74, 254); box(d, 80, 234, SW-17, 254, fill=hx('#e05040'))
    cbs.append(lambda big: text(big, 45*K, 237*K, '취소', 24, center=True))
    cbs.append(lambda big: text(big, (80 + SW - 17)/2*K, 237*K, '신고', 24, center=True, col=(255, 255, 255), f=FB))
    return finish(im, cbs)

if __name__ == '__main__':
    items = [('F 조황 올리기', '항목을 골라서 + 한 줄 메모', scr_report()),
             ('G 비법 · 질문 글쓰기', '자유롭게 쓰기 (필터 있음)', scr_write()),
             ('H 글 보기 · 댓글', '추천 · 저장 · 댓글', scr_view()),
             ('I 신고 · 차단', '⋯ 를 누르면', scr_report_abuse())]
    PW, PH, G, LAB = SW*K, SH*K, 24, 90
    sheet = Image.new('RGB', (len(items)*PW + (len(items)+1)*G, PH + LAB + 2*G), (30, 28, 40))
    sd = ImageDraw.Draw(sheet)
    for i, (t, s, img) in enumerate(items):
        x = G + i*(PW + G)
        sheet.paste(img, (x, G + LAB))
        sd.rectangle([x-3, G+LAB-3, x+PW+2, G+LAB+PH+2], outline=(240, 240, 248), width=3)
        sd.text((x, G), t, font=F(34, FB), fill=(255, 220, 120))
        sd.text((x, G + 46), s, font=F(24), fill=(230, 230, 240))
    sheet.save('/home/claude/landmarks/조황·비법 게시판 시안.png')
    print('ok')
