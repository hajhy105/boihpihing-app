p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a));s=s.replace(a,b)
rep('    <button id="act" type="button">START</button>\n  </div>',
'    <button id="pullL" class="pullbtn" type="button" hidden aria-label="왼쪽으로 당기기"><b>◀</b><small>왼쪽 당기기</small></button>\n    <button id="act" type="button">START</button>\n    <button id="pullR" class="pullbtn" type="button" hidden aria-label="오른쪽으로 당기기"><b>▶</b><small>오른쪽 당기기</small></button>\n  </div>')
rep('  <div class="stage" id="stage">','  <div class="stage" id="stage"><div id="fishDir" hidden></div>')
css="""/* v11.6 좌우 당기기 */
.pullbtn{flex:1;min-width:0;height:70px;border:3px solid #1b1f2b;border-radius:18px;background:#4a6a8a;color:#fff;font:22px/1 Jua,sans-serif;cursor:pointer;touch-action:none;user-select:none;-webkit-user-select:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;-webkit-touch-callout:none}
.pullbtn b{font-size:26px;font-weight:400}.pullbtn small{font-size:13px;opacity:.9}
.pullbtn.go{background:#2fae74;animation:pullGo .5s ease-in-out infinite alternate}
.pullbtn.on{filter:brightness(.88);transform:translateY(2px)}
.pullbtn.bad{background:#d8573f}
@keyframes pullGo{from{transform:scale(1)}to{transform:scale(1.04)}}
.actrow.fighting .chumbtn{display:none!important}
body.fs .pullbtn{pointer-events:auto;flex:none;width:92px;height:92px;border-radius:50%;background:rgba(40,70,110,.85);border:4px solid #1b1f2b}
body.fs .pullbtn.go{background:rgba(47,174,116,.92)}body.fs .pullbtn.bad{background:rgba(216,87,63,.92)}
body.fs #pullR{margin-left:auto}
#fishDir{position:absolute;left:50%;top:30%;transform:translateX(-50%);z-index:6;pointer-events:none;font:22px Jua,sans-serif;color:#fff;background:rgba(10,20,40,.55);border:3px solid #1b1f2b;padding:4px 12px;white-space:nowrap;text-shadow:0 2px 0 #0006}
#fishDir.r{color:#ffe27a}#fishDir.l{color:#ffe27a}
"""
i=s.rindex('</style>');s=s[:i]+css+s[i:]
# fish movement: more readable direction changes
rep("FM.t-=dt;if(FM.t<=0){const side=FM.tx>0?-1:1;FM.tx=side*rnd(.45,1)*amp;FM.tz=R?rnd(.1,.45)*(.6+big):rnd(-.15,.2);FM.t=R?rnd(.35,.7):rnd(.6,1.3)*(1.2-big*.4);",
    "FM.t-=dt;if(FM.t<=0){const cur=FM.tx>0?1:-1,side=Math.random()<.72?-cur:cur;FM.tx=side*rnd(.45,1)*amp;FM.tz=R?rnd(.1,.45)*(.6+big):rnd(-.15,.2);FM.t=R?rnd(.7,1.2):rnd(1.0,1.9)*(1.2-big*.3);")
# effect
rep("if(holding){gauge+=P.up*(run>0?.5:1)*dt*(save.ramenFx>0?1.15:1);if(heavy&&P.tr)tens+=(P.tr*(run>0?P.rm:1)-P.rel)*P.k*dt}else tens-=45*dt;",
    "if(holding){const pf=pullFx();gauge+=P.up*(run>0?.5:1)*dt*(save.ramenFx>0?1.15:1)*pf[0];if(heavy&&P.tr)tens+=(P.tr*(run>0?P.rm:1)*pf[1]-P.rel)*P.k*dt}else tens-=45*dt;")
rep("let holding=false,tapT=0;","""let holding=false,tapT=0,pullSide=0;
/* v11.6 좌우 당기기: 물고기가 가는 쪽의 반대 버튼으로 당겨요 */
function fishDirNow(){if(st!=='fight'||SPOT().lake)return 0;return FM.tx>.12?1:FM.tx<-.12?-1:0}
function pullFx(){const fd=fishDirNow();if(!fd||!pullSide)return[1,1];return pullSide===-fd?[1.25,.8]:[.45,1.5]}""")
rep("const up=()=>{if(!TAPMODE())holding=false};","const up=()=>{if(!TAPMODE()){holding=false;pullSide=0}};")
rep("act.addEventListener('contextmenu',e=>e.preventDefault());","""act.addEventListener('contextmenu',e=>e.preventDefault());
function pullDown(side){if(st!=='fight')return;pullSide=side;if(TAPMODE())tapT=Math.min(TAP_MAX,tapT+TAP_ADD);else holding=true;
  const fd=fishDirNow();if(fd&&side===fd){try{buzz&&buzz(40)}catch(e){}}}
for(const[id,side]of[['pullL',-1],['pullR',1]]){const b=$(id);
  b.addEventListener('pointerdown',e=>{e.preventDefault();try{b.setPointerCapture(e.pointerId)}catch(_){}pullDown(side)});
  b.addEventListener('pointerup',up);b.addEventListener('pointercancel',up);b.addEventListener('contextmenu',e=>e.preventDefault())}
document.addEventListener('keydown',e=>{if(st!=='fight')return;const sd={ArrowLeft:-1,ArrowRight:1}[e.key];if(sd&&!e.repeat){e.preventDefault();pullDown(sd)}});
document.addEventListener('keyup',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight')up()});""")
# HUD
rep("  if(act.textContent!==lab){act.textContent=lab;fitAct()}","""  if(act.textContent!==lab){act.textContent=lab;fitAct()}
  {const fo=st==='fight',pl=$('pullL'),pr=$('pullR'),fdEl=$('fishDir');if(act.hidden!==fo){act.hidden=fo;pl.hidden=!fo;pr.hidden=!fo;act.parentElement.classList.toggle('fighting',fo)}
    if(fo){const fd=fishDirNow();pl.classList.toggle('go',fd===1);pr.classList.toggle('go',fd===-1);pl.classList.toggle('on',holding&&pullSide===-1);pr.classList.toggle('on',holding&&pullSide===1);
      pl.classList.toggle('bad',holding&&pullSide===-1&&fd===-1);pr.classList.toggle('bad',holding&&pullSide===1&&fd===1);
      const t=SPOT().lake?'⬆ 끌어올려요':fd===1?'🐟 ➡ 오른쪽으로 도망!':fd===-1?'⬅ 🐟 왼쪽으로 도망!':'🐟 버티는 중';if(fdEl.textContent!==t)fdEl.textContent=t;fdEl.className=fd===1?'r':fd===-1?'l':'';fdEl.hidden=false}
    else if(!fdEl.hidden)fdEl.hidden=true}""")
rep("  if(st==='fight')hint.textContent=(TAPMODE()?","  if(st==='fight')hint.textContent='물고기 반대쪽 버튼으로 당겨요 · '+(TAPMODE()?")
# notice
rep("{id:106,date:'2026-12-11'","{id:107,date:'2026-12-11',tag:'새 기능',title:'◀ ▶ 좌우로 당기기',body:'챔질 후 파이팅이 바뀌었어요!\\n• 물고기가 오른쪽으로 도망가면 ◀ 왼쪽 당기기, 왼쪽으로 도망가면 ▶ 오른쪽 당기기를 누르세요.\\n• 맞는 쪽으로 당기면 더 빨리 감기고 장력도 덜 올라요. 반대로 당기면 잘 안 감기고 줄이 빨리 팽팽해져요.\\n• 화면의 🐟 화살표와 초록색으로 깜빡이는 버튼을 보세요. 키보드는 ← → 키로도 돼요.'},\n{id:106,date:'2026-12-11'")
open(p,'w').write(s);print('ok')
