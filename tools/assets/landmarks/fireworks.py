import math, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/landmarks')
import draw as D

W, H, HY, K = D.W, D.H, D.HY, D.K
base = D.busan().resize((W, H), Image.NEAREST).convert('RGB')
rnd = random.Random(3)
COLS = [(255,96,160), (96,200,255), (255,220,90), (140,255,170), (200,130,255), (255,140,70)]

# shells: (launch frame, x, burst y, color, kind)
shells = []
f = 0
for i in range(9):
    shells.append((f, rnd.randrange(20, 140), rnd.randrange(8, 26), COLS[i % len(COLS)], i % 3))
    f += rnd.choice([4, 5, 7])
RISE, LIFE, N = 7, 20, 80

frames = []
for fr in range(N):
    im = base.copy(); px = im.load(); dr = ImageDraw.Draw(im)
    glow = 0
    for (t0, x, by, c, kind) in shells:
        t = fr - t0
        if t < 0: continue
        if t < RISE:  # 올라가는 불씨
            y = HY - 2 - (HY - 2 - by) * t / RISE
            for k in range(3):
                yy = int(y) + k*2
                if 0 <= yy < HY: px[x, yy] = (255, 230, 170) if k == 0 else (200, 140, 90)
            continue
        u = t - RISE
        if u > LIFE: continue
        if u < 3: glow = max(glow, 3 - u)
        n = 24 if kind != 1 else 32
        r = 2 + 17 * (1 - math.exp(-u / 4))
        fade = max(0.0, 1 - (u / LIFE) ** 2)
        for j in range(n):
            a = 2 * math.pi * j / n
            xx = int(round(x + math.cos(a) * r))
            yy = int(round(by + math.sin(a) * r * .9 + u * u * .03))
            if 0 <= xx < W and 0 <= yy < HY - 1 and (u < LIFE - 4 or (j + fr) % 2):
                cc = c if kind != 2 or j % 2 else (255, 255, 255)
                for (ax, ay) in ((0,0),(1,0),(0,1),(1,1)):
                    if xx+ax < W and yy+ay < HY - 1:
                        bg = px[xx+ax, yy+ay]
                        px[xx+ax, yy+ay] = tuple(int(bg[q] + (cc[q] - bg[q]) * fade) for q in range(3))
                if kind == 1:  # 안쪽 고리
                    x3 = int(round(x + math.cos(a+.2) * r * .55)); y3 = int(round(by + math.sin(a+.2) * r * .5 + u*u*.03))
                    if 0 <= x3 < W and 0 <= y3 < HY - 1:
                        b3 = px[x3, y3]; px[x3, y3] = tuple(int(b3[q] + (255 - b3[q]) * fade) for q in range(3))
                if kind == 0 and u > 3:  # 꼬리
                    x2 = int(round(x + math.cos(a) * (r - 2))); y2 = int(round(by + math.sin(a) * (r - 2) * .9 + u*u*.03))
                    if 0 <= x2 < W and 0 <= y2 < HY - 1:
                        b2 = px[x2, y2]; px[x2, y2] = tuple(int(b2[q] + (cc[q] - b2[q]) * fade * .45) for q in range(3))
        if u < 2: px[x, by] = (255, 255, 255)
        # 바다 반사
        if u < LIFE - 3:
            for yy in range(HY + 2, H, 3):
                xx = x + rnd.randrange(-6, 7)
                if 0 <= xx < W:
                    bg = px[xx, yy]; px[xx, yy] = tuple(int(bg[q] + (c[q] - bg[q]) * fade * .8) for q in range(3))
    if glow:  # 하늘이 살짝 밝아짐
        for y in range(0, HY, 2):
            for x in range((y // 2) % 2, W, 2):
                p = px[x, y]; px[x, y] = tuple(min(255, v + 6 * glow) for v in p)
    # 아래 상황창
    dr.rectangle([4, 66, 155, 78], fill=(248, 248, 240), outline=(24, 20, 28))
    frames.append(im.resize((W * K, H * K), Image.NEAREST))

# 글자는 큰 그림에 얹음
from PIL import ImageFont
font = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 20, index=1)
for i, im in enumerate(frames):
    d = ImageDraw.Draw(im)
    msg = '🎆 부산 불꽃 축제! 판매 코인 ×1.5' if (i // 12) % 2 == 0 else '축제 한정 「불꽃 찌」 를 노려 보세요'
    d.text((24, 200), msg.replace('🎆 ', '★ '), font=font, fill=(40, 34, 50))
frames[0].save('/home/claude/landmarks/불꽃축제_부산_시안.gif', save_all=True, append_images=frames[1:], duration=90, loop=0, disposal=2)
strip = Image.new('RGB', (W*K*2, H*K*2))
for i, fi in enumerate([14, 22, 30, 40]):
    strip.paste(frames[fi], ((i%2)*W*K, (i//2)*H*K))
strip.save('/tmp/strip.png')
frames[22].save('/home/claude/landmarks/불꽃축제_부산_정지.png')
print('ok', len(frames))
