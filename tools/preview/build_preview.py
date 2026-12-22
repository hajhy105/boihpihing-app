# 미리보기(아티팩트)용 파일 만들기: 게임 코드 + 잠금 해제 블록 + 미리보기 전용 예시 데이터(가짜 낚시꾼·게시글·붐비는 곳 숫자)
# 결과물 preview_card.html 은 미리보기 전용이다. 앱(app/src/explore/assets/index.html)에는 절대 넣지 않는다.
# 사용: python3 tools/preview/build_preview.py  [게임파일 경로]  → tools/preview/preview_card.html
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
game = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '..', '..', 'app', 'src', 'explore', 'assets', 'index.html')
s = open(game, encoding='utf-8').read()
i = s.rfind("}\n</script>\n</body>")
rd = lambda n: open(os.path.join(here, n), encoding='utf-8').read()
demo = "window.__nickLocal=true;/* 미리보기: 닉네임 서버 확인 생략 */\n" + rd('preview_demo_users.js') + "\n" + rd('preview_demo_board.js') + "\n" + rd('preview_demo_hot.js') + "\n" + rd('preview_demo_ice.js') + "\n" + rd('preview_demo_boat.js')
out = os.path.join(here, 'preview_card.html')
open(out, 'w', encoding='utf-8').write(s[:i] + rd('preview_unlock.js') + "\n" + demo + "\n" + s[i:])
print(out, 'built')
