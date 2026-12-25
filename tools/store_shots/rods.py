from h import *
import base64,json
build('/home/claude/s2/s2.html',False,"window.__E=s=>eval(s);")
T=[('민장대','p_silst'),('원투대','b_dsurf'),('찌낚시대','galaxy'),('에깅대','e_yama'),('얼음대','f_ice3'),('선상대','t_nsfr'),('지깅대','sharkk'),('돌돔대','posei')]
G={'민장대':'전갱이 · 고등어 · 볼락','원투대':'우럭 · 도다리 · 광어','찌낚시대':'벵에돔 · 감성돔','에깅대':'갑오징어 · 무늬오징어','얼음대':'빙어 · 송어 · 산천어','선상대':'참돔 · 광어 · 쏨뱅이','지깅대':'방어 · 부시리 · 참다랑어','돌돔대':'돌돔 · 혹돔 · 다금바리'}
FC=open(F+'fonts.css').read().replace('url(','url(https://fonts.gstatic.com/x/')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':392,'height':640});route(pg);pg.goto('file:///tmp/st/pv.html');pg.wait_for_timeout(3000)
    R=pg.evaluate("""ids=>ids.map(id=>{const e=window.__E;window.__id=id;return e("(()=>{const R=RODS.find(r=>r.id===window.__id),c=document.createElement('canvas');c.width=150;c.height=40;const x=c.getContext('2d');drawRodPx(x,[8,33],[75,23],[145,9],{...R,lv:0},1.2,false,true);return [c.toDataURL(),R.type,R.fxd,R.price||R.need]})()")})""",[i for _,i in T])
    for r in R:print(r[1:])
    rows=''.join(f"<div class=c><b>{r[1]}</b><img src='{r[0]}'><small>{G[r[1]]}</small></div>" for r in R)
    q=b.new_page(viewport={'width':964,'height':1574});route(q)
    q.set_content(f"<style>{FC}*{{box-sizing:border-box}}body{{margin:0;width:964px;height:1574px;background:repeating-linear-gradient(#f5e6c8 0 56px,#ead3a6 56px 62px);font-family:Jua;color:#1b2230;overflow:hidden}}.aw{{height:70px;background:repeating-linear-gradient(90deg,#e8473a 0 80px,#fff6e6 80px 160px);border-bottom:8px solid #1b2230}}h2{{font:400 58px Jua;margin:26px 34px 20px;display:inline-block;background:#1b2230;color:#ffd23f;border-radius:30px;padding:10px 34px}}.g{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;padding:0 34px}}.c{{background:#fffaf0;border:7px solid #1b2230;border-top-width:7px;border-radius:30px;height:312px;padding:18px 18px;box-shadow:inset 0 14px 0 #24426b;text-align:center}}.c b{{display:block;font:400 44px Jua;margin-top:16px}}.c img{{width:390px;height:104px;image-rendering:pixelated;margin:14px 0 10px}}.c small{{display:block;font:400 31px/1.25 Jua;color:#6b5a3a;word-break:keep-all}}</style><div class=aw></div><h2>낚싯대</h2><div class=g>{rows}</div>")
    q.wait_for_timeout(700);q.screenshot(path='/tmp/st/raw/rods.png')
