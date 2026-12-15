import json, sys
sys.path.insert(0, '/home/claude/s1render')
import new_looks as NL
SPR = NL.SPR
def shifted(rows, dx, dy):
    out = [['.'] * 30 for _ in range(36)]
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            X, Y = x + dx, y + dy
            if 0 <= X < 30 and 0 <= Y < 36 and ch != '.': out[Y][X] = ch
    return out
def build(lid, hat, rec, var):
    base = [list(r) for r in SPR['basic' + var].split('|')]
    front = var == 'f'
    dx, dy = {'n': (0, 0), 'f': (0, 0), 'l': (-1, 0), 's': (0, 2)}[var]
    if hat:
        h = hat(front) + [NL.FRONT_FRINGE[:] if front else NL.row('AFFFFFFFFFFFFFFFFFFAA', 5)]
        if front: h.append(NL.row('AFFEEEEEEEEEEEEEEFFA', 5))
        hs = shifted(h, dx, dy)
        top = len(h) + dy
        for y in range(top): base[y] = hs[y]
    # 몸 색 바꾸기: rec 함수는 n 기준 줄 번호를 쓰므로, s(아래로 2칸)는 위쪽 몸 줄만 2칸 내려서 적용
    rec(base, front)
    return '|'.join(''.join(r) for r in base)
out = {}
for lid, name, desc, hat, rec in NL.LOOKS:
    for v in 'nlsf': out[lid + v] = build(lid, hat, rec, v)
json.dump(out, open('new_spr.json', 'w'), ensure_ascii=False)
# 미리보기
from PIL import Image
sheet = Image.new('RGBA', (4 * 34 * 4, len(NL.LOOKS) * 40 * 4), (168, 216, 240, 255))
for i, (lid, *_ ) in enumerate(NL.LOOKS):
    for j, v in enumerate('nlsf'):
        g = [list(r) for r in out[lid + v].split('|')]
        im = NL.to_img(g).resize((120, 144), Image.NEAREST)
        sheet.paste(im, (j * 136 + 8, i * 160 + 8), im)
sheet.save('/tmp/variants.png'); print('ok', len(out))
