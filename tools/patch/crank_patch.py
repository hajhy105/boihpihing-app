p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a));s=s.replace(a,b)
rep('    <button id="act" type="button">START</button>\n  </div>',
'''    <button id="act" type="button">START</button>
    <div id="crank" hidden aria-label="릴 손잡이 돌리기"><div class="ckRing"></div><div class="ckArm" id="ckArm"><i></i></div><div class="ckHub"></div><small id="ckTxt">빙글빙글!</small></div>
  </div>''')
css="""/* v11.6 릴 돌리기 */
#crank{position:relative;flex:none;width:132px;height:132px;margin-left:auto;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;cursor:grab}
#crank[hidden],#act[hidden]{display:none!important}
body.fs #crank{pointer-events:auto}
#crank .ckRing{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle,#2a3346 0 52%,#3c4a63 53% 100%);border:4px solid #1b1f2b;box-shadow:inset 0 0 0 5px #8fd3ff55}
#crank.good .ckRing{box-shadow:inset 0 0 0 6px #4fd08acc}
#crank.hot .ckRing{box-shadow:inset 0 0 0 6px #ff5a3ccc}
#crank .ckArm{position:absolute;left:50%;top:50%;width:0;height:0;transform:rotate(0deg)}
#crank .ckArm::before{content:'';position:absolute;left:-5px;top:-48px;width:10px;height:48px;background:#c9ced8;border:2px solid #1b1f2b;border-radius:4px}
#crank .ckArm i{position:absolute;left:-15px;top:-66px;width:30px;height:30px;border-radius:50%;background:#e8b030;border:3px solid #1b1f2b}
#crank .ckHub{position:absolute;left:50%;top:50%;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:#c9ced8;border:3px solid #1b1f2b}
#crank small{position:absolute;left:50%;bottom:-20px;transform:translateX(-50%);font:13px Jua,sans-serif;color:#fff;white-space:nowrap;text-shadow:0 1px 0 #000,0 0 3px #000}
.actrow.cranking .chumbtn{display:none!important}
"""
i=s.rindex('</style>');s=s[:i]+css+s[i:]
rep("if(save.ctrl!=='tap'&&save.ctrl!=='hold')save.ctrl='hold';\nconst TAPMODE=()=>save.ctrl==='tap',TAP_ADD=.2,TAP_MAX=.45;",
"""if(!save.ctrlV2){save.ctrl='crank';save.ctrlV2=1}
if(save.ctrl!=='tap'&&save.ctrl!=='hold'&&save.ctrl!=='crank')save.ctrl='crank';
const TAPMODE=()=>save.ctrl==='tap',TAP_ADD=.2,TAP_MAX=.45,CRANK=()=>save.ctrl==='crank';
/* 릴 돌리기: 손가락으로 원을 그리면 감겨요 (1.5바퀴/초 = 보통 속도) */
const CK={on:false,a:0,last:null,rot:0,v:0,acc:0,id:null,half:0};
function crankSp(){return Math.min(1.7,CK.v/1.5)}""")
rep("  if(TAPMODE()&&st==='fight'){tapT=Math.max(0,tapT-dt);holding=tapT>0}",
"  if(TAPMODE()&&st==='fight'){tapT=Math.max(0,tapT-dt);holding=tapT>0}\n  if(CRANK()&&st==='fight'){CK.v=CK.v*Math.exp(-dt*(CK.on?2.2:6))+CK.acc/Math.max(dt,1e-3)*(1-Math.exp(-dt*(CK.on?2.2:6)));CK.acc=0;holding=CK.v>.18}")
rep("if(st==='fight'){if(holding){reelAcc+=dt;","if(st==='fight'){if(holding){reelAcc+=dt*(CRANK()?Math.max(.4,crankSp()):1);")
rep("if(holding){gauge+=P.up*(run>0?.5:1)*dt*(save.ramenFx>0?1.15:1);if(heavy&&P.tr)tens+=(P.tr*(run>0?P.rm:1)-P.rel)*P.k*dt}else tens-=45*dt;",
"if(holding){const sp=CRANK()?crankSp():1;gauge+=P.up*(run>0?.5:1)*dt*(save.ramenFx>0?1.15:1)*sp;if(heavy&&P.tr)tens+=(P.tr*(run>0?P.rm:1)*Math.pow(sp,1.35)-P.rel)*P.k*dt;if(CRANK()&&sp<.5)tens-=30*(.5-sp)*dt}else tens-=45*dt;")
rep("const down=()=>{const was=st;press();if(st==='fight'){if(!TAPMODE())holding=true;else if(was==='bite')tapT=TAP_ADD}};",
"const down=()=>{const was=st;press();if(st==='fight'){if(CRANK()){holding=false;CK.v=0}else if(!TAPMODE())holding=true;else if(was==='bite')tapT=TAP_ADD}};")
rep("  else if(st==='fight'){if(TAPMODE())tapT=Math.min(TAP_MAX,tapT+TAP_ADD);else holding=true}\n}",
"  else if(st==='fight'){if(CRANK())return;if(TAPMODE())tapT=Math.min(TAP_MAX,tapT+TAP_ADD);else holding=true}\n}")
rep("const up=()=>{if(!TAPMODE())holding=false};","const up=()=>{if(!TAPMODE()&&!CRANK())holding=false};")
rep("act.addEventListener('contextmenu',e=>e.preventDefault());","""act.addEventListener('contextmenu',e=>e.preventDefault());
{const ck=$('crank'),ang=e=>{const r=ck.getBoundingClientRect();return Math.atan2(e.clientY-(r.top+r.height/2),e.clientX-(r.left+r.width/2))};
  ck.addEventListener('pointerdown',e=>{e.preventDefault();try{ck.setPointerCapture(e.pointerId)}catch(_){}CK.on=true;CK.id=e.pointerId;CK.last=ang(e)});
  ck.addEventListener('pointermove',e=>{if(!CK.on||e.pointerId!==CK.id||st!=='fight')return;const a=ang(e);let d=a-CK.last;if(d>Math.PI)d-=2*Math.PI;if(d<-Math.PI)d+=2*Math.PI;CK.last=a;
    const r=ck.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height/2);if(dx*dx+dy*dy<14*14)return;
    const t=Math.abs(d)/(2*Math.PI);CK.acc+=t;CK.rot+=d;CK.half+=t;$('ckArm').style.transform=`rotate(${CK.rot*180/Math.PI+90}deg)`;
    if(CK.half>=.5){CK.half=0;try{buzz&&buzz(8)}catch(_){}}});
  const off=e=>{if(e.pointerId===CK.id){CK.on=false;CK.id=null}};ck.addEventListener('pointerup',off);ck.addEventListener('pointercancel',off);ck.addEventListener('contextmenu',e=>e.preventDefault())}""")
rep("  if(act.textContent!==lab){act.textContent=lab;fitAct()}","""  if(act.textContent!==lab){act.textContent=lab;fitAct()}
  {const co=st==='fight'&&CRANK(),ck=$('crank');if(act.hidden!==co){act.hidden=co;ck.hidden=!co;act.parentElement.classList.toggle('cranking',co);if(co){CK.v=0;CK.acc=0}}
    if(co){const sp=crankSp(),hot=heavy&&(tens>70||(run>0&&sp>.9)),good=!hot&&sp>.5;ck.classList.toggle('hot',hot);ck.classList.toggle('good',good);
      const t=!holding?'빙글빙글 돌려요!':hot?'너무 빨라요! 천천히':run>0?'저항 중… 천천히':sp>1.2?'쭉쭉 감겨요!':'좋아요, 계속!';const el=$('ckTxt');if(el.textContent!==t)el.textContent=t}}""")
rep("  if(st==='fight')hint.textContent=(TAPMODE()?","  if(st==='fight')hint.textContent=CRANK()?((heavy?(run>0?'저항 중! 천천히 돌려 장력을 낮추세요':'힘이 빠졌을 때 빠르게 돌려요'):'릴 손잡이를 빙글빙글 돌려 감아요')+' · '+feel(fw)):(TAPMODE()?")
rep("b.textContent=TAPMODE()?'연타':'꾹 누르기';","b.textContent=CRANK()?'릴 돌리기':TAPMODE()?'연타':'꾹 누르기';")
rep("$('tgCtrl').addEventListener('click',()=>{save.ctrl=TAPMODE()?'hold':'tap';store();renderSet();sfx.click();toast(TAPMODE()?'🎮 연타 방식: 빠르게 여러 번 눌러 감아요':'🎮 꾹 누르기 방식: 누르고 있으면 감겨요',2200)});",
"$('tgCtrl').addEventListener('click',()=>{save.ctrl={crank:'hold',hold:'tap',tap:'crank'}[save.ctrl]||'crank';store();renderSet();sfx.click();toast(CRANK()?'🎮 릴 돌리기: 손잡이를 빙글빙글 돌려 감아요':TAPMODE()?'🎮 연타 방식: 빠르게 여러 번 눌러 감아요':'🎮 꾹 누르기 방식: 누르고 있으면 감겨요',2200)});")
rep('<li><b>감기</b><span><em>꾹 누르면</em> 감기고, 떼면 게이지가 줄어요. 설정에서 <em>연타</em> 방식으로 바꿀 수 있어요.</span></li>',
'<li><b>감기</b><span>오른쪽 아래 <em>릴 손잡이를 빙글빙글</em> 돌리면 감겨요. 빨리 돌릴수록 빨리 감기지만, 물고기가 저항할 땐 <em>천천히</em>! 설정에서 꾹 누르기·연타로 바꿀 수 있어요.</span></li>')
open(p,'w').write(s);print('ok')
