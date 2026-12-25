# 미리보기(아티팩트)용 파일 만들기: s2.html + 잠금 해제 블록 + 가상 낚시꾼(미리보기 전용)
# 앱(app/src/explore/assets/index.html)에는 s2.html만 복사한다. 이 파일의 결과물은 앱에 넣지 않는다.
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s = open('s2.html').read()
i = s.rfind("}\n</script>\n</body>")
p2 = open('boih_explore_preview_all.html').read()
u = p2.rfind("try{", 0, p2.find("RK.on=false")); u = p2.rfind("/*", 0, u)
k = "console.warn('unlock',e)}"; end = p2.find(k) + len(k)
demo = "window.__nickLocal=true;/* 미리보기: 닉네임 서버 확인 생략 */\n" + open('preview_demo_users.js').read() + "\n" + open('preview_demo_board.js').read() + "\n" + open('preview_demo_hot.js').read() + "\n" + open('preview_demo_ice.js').read()
_u = '\n'.join(l for l in p2[u:end].split('\n') if True)
if 'function evtPopTry' in _u:  # 옛 축제 안내 코드 중복 제거 (지도 위에 창이 뜨는 원인)
    _u = _u[_u.index('\n', _u.rindex("$('evtModal').addEventListener")) + 1:]
if 'const HOM=' not in s:  # 첫 화면 시안(확정 전에는 미리보기에만)
    s = s.replace('</style>\n</head>', open('home2.css').read() + '</style>\n</head>', 1); i = s.rfind("}\n</script>\n</body>")
    demo += "\n" + open('home2.js').read() + open('preview_demo_home.js').read()
open('preview_card.html', 'w').write(s[:i] + _u + "\n" + demo + "\n" + s[i:])
print('preview_card.html built')
