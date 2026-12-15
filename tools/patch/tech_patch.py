import re
p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# 1) remove old modal html, replace with page
i=s.index('<div id="skillModal" class="modal" hidden>');j=s.index('<div id="evtModal" class="modal" hidden>')
s=s[:i]+'''<div id="techPage" hidden>
  <div class="tpHead"><button type="button" id="tpBack" class="tpBack" aria-label="닫기">‹</button><h2>🎓 낚시 기술</h2></div>
  <div class="tpBody">
    <div class="tpMe"><div class="tpLv"><small>낚시꾼</small><b id="tpLv">Lv.1</b></div><div class="tpXp"><div class="tpBar"><i id="tpBarIn"></i></div><small id="tpXpTxt"></small></div></div>
    <p class="tpIntro">실제 낚시꾼들이 몸으로 익히는 기술이에요. <b>경험치</b>가 쌓여 낚시꾼 레벨이 오르면 기술이 <b>열리고</b>, 그 기술을 <b>연습</b>할수록 <b>강화</b>할 수 있어요.</p>
    <div class="tpCats" id="tpCats"></div>
    <div id="tpList"></div>
  </div>
</div>

'''+s[j:]
# 2) replace data block
i=s.index("/* ---------- v11.6 낚시 기술(스킬)");j=s.index("function skFishMul(f){");j=s.index("\n",j)+1
TECH=r"""/* ---------- v11.6 낚시 기술: 경험치(낚시꾼 레벨)로 열고, 연습으로 강화 ---------- */
const TECH_CAT=[['cast','🎯','던지기'],['read','👀','입질 읽기'],['fight','💪','고기와 싸우기'],['lure','🪝','루어 다루기'],['env','🌊','환경 읽기'],['finish','🧺','마무리']];
const TECH=[
 {id:'over',cat:'cast',ico:'🏹',name:'오버헤드 캐스팅',open:1,k:1,unit:'캐스팅',v:[.03,.06,.09,.12,.15],fx:v=>`비거리 +${Math.round(v*100)}%`,
  real:'낚싯대를 머리 뒤로 넘겼다가 앞으로 크게 휘둘러, 대의 탄력으로 채비를 멀리 보내는 가장 기본 캐스팅이에요. 손목이 아니라 대 끝의 반동을 쓰는 게 요령이에요.'},
 {id:'thumb',cat:'cast',ico:'👍',name:'서밍',open:3,k:.6,unit:'PERFECT 캐스팅',v:[.12,.24,.36,.48,.6],fx:v=>`PERFECT 구간 +${Math.round(v*100)}%`,
  real:'채비가 떨어지기 직전 손가락(스피닝릴은 검지)으로 풀려 나가는 줄을 살짝 눌러 속도를 죽여요. 줄 엉킴 없이 원하는 자리에 조용히 떨어뜨리는 기술이에요.'},
 {id:'bite',cat:'read',ico:'⏳',name:'예신·본신 읽기',open:2,k:1,unit:'챔질 성공',v:[.06,.12,.18,.24,.3],fx:v=>`챔질 가능 시간 +${Math.round(v*100)}%`,
  real:'고기가 미끼를 톡톡 건드리는 예신 때는 참고, 미끼를 물고 쭉 가져가는 본신에 챔질해요. 성급하게 채면 헛챔질, 늦으면 바늘을 뱉어요.'},
 {id:'depth',cat:'read',ico:'🎈',name:'찌 맞춤·수심 조절',open:5,k:.8,unit:'찌낚시로 낚기',v:[.03,.06,.09,.12,.15],fx:v=>`찌낚시 입질 대기 −${Math.round(v*100)}%`,
  real:'찌 매듭을 옮겨 미끼가 고기가 노는 수심에 머물게 맞춰요. 바닥을 살짝 끌게 할지, 중층에 띄울지가 그날 조과를 가릅니다.'},
 {id:'pump',cat:'fight',ico:'💪',name:'펌핑',open:1,k:1,unit:'고기 낚기',v:[.04,.08,.12,.16,.2],fx:v=>`감기 속도 +${Math.round(v*100)}%`,
  real:'대를 천천히 세워 고기를 끌어올린 뒤, 대를 숙이면서 생긴 여유줄을 재빨리 감아요. 릴만 감는 것보다 훨씬 적은 힘으로 큰 고기를 끌어내요.'},
 {id:'drag',cat:'fight',ico:'🎚️',name:'드랙 조절',open:4,k:.7,unit:'장력 높은 싸움 이기기',v:[.04,.08,.12,.16,.2],fx:v=>`장력 오름 −${Math.round(v*100)}%`,
  real:'릴 앞쪽 드랙을 조여 고기가 세게 차고 나갈 때만 줄이 풀리게 맞춰요. 너무 조이면 줄이 터지고, 너무 풀면 고기가 장애물로 파고들어요.'},
 {id:'turn',cat:'fight',ico:'🔄',name:'방향 틀기',open:3,k:.6,unit:'좌우 밀기 성공',v:[6,12,20,28,35],fx:v=>`밀기 성공 시 장력 −${v} 더 · 반응 시간 +${(v/50).toFixed(1)}초`,
  real:'고기가 옆으로 달리면 대를 반대쪽으로 눕혀 고기 머리를 돌려요. 테트라포드나 여 쪽으로 파고들지 못하게 막는 갯바위 꾼들의 기본기예요.'},
 {id:'jerk',cat:'lure',ico:'⚡',name:'저킹·리트리브',open:6,k:.7,unit:'루어로 낚기',v:[.05,.1,.15,.2,.25],fx:v=>`루어 입질 대기 −${Math.round(v*100)}%`,
  real:'대 끝을 툭툭 쳐서(저킹) 루어가 다친 작은 물고기처럼 비틀거리게 하고, 감는 속도를 바꾸거나 멈췄다 감아(스톱 앤 고) 입질을 끌어내요.'},
 {id:'tide',cat:'env',ico:'🌊',name:'물때 읽기',open:7,k:1.2,unit:'고기 낚기',v:[.03,.06,.09,.12,.15],fx:v=>`입질 대기 −${Math.round(v*100)}%`,
  real:'물이 들고(들물) 나는(날물) 시간을 물때표로 확인해, 조류가 움직이기 시작할 때 집중해서 던져요. 물이 멈춘 정조 때는 입질이 뚝 끊기기 쉬워요.'},
 {id:'spot',cat:'env',ico:'🧭',name:'포인트 읽기',open:8,k:.3,unit:'새 포인트에서 첫 고기',v:[.05,.1,.15,.2,.25],fx:v=>`귀한 어종 이상 +${Math.round(v*100)}%`,
  real:'조류가 부딪혀 소용돌이가 생기는 곳, 물색이 바뀌는 경계, 테트라포드 틈처럼 고기가 먹이를 기다리는 자리를 찾아 던져요.'},
 {id:'clean',cat:'finish',ico:'🔪',name:'손질 솜씨',open:2,k:1,unit:'고기 낚기',v:[.03,.06,.09,.12,.15],fx:v=>`판매 코인 +${Math.round(v*100)}%`,
  real:'낚자마자 피를 빼고(피뽑기) 얼음에 재워 신선도를 지켜요. 같은 고기도 손질에 따라 맛과 값이 확 달라져요.'},
 {id:'release',cat:'finish',ico:'🫧',name:'방생 매너',open:4,k:.3,unit:'방생하기',v:[1,2,3,4,5],fx:v=>`방생 보상 +${v}코인 · 경험치 +${v*2}`,
  real:'금지체장보다 작거나 금어기인 고기는 젖은 손으로 빨리 바늘을 빼서 물에 돌려보내요. 다음에 더 크게 만나기 위한 낚시꾼의 약속이에요.'}];
const TECH_NEED=[6,14,28,48];
if(typeof save.xp!=='number')save.xp=Math.round((save.pts||0)*.5);
if(!save.tech||typeof save.tech!=='object')save.tech={};
function xpNeed(L){return 40+L*35}
function pLv(x){x=x==null?save.xp:x;let L=1,acc=0;while(L<99&&x>=acc+xpNeed(L)){acc+=xpNeed(L);L++}return{L,cur:x-acc,need:xpNeed(L)}}
function tSt(id){let t=save.tech[id];if(!t||typeof t!=='object')t=save.tech[id]={lv:0,p:0};return t}
function techSync(silent){const L=pLv().L,got=[];for(const T of TECH){const t=tSt(T.id);if(!t.lv&&L>=T.open){t.lv=1;t.p=0;got.push(T)}}if(got.length&&!silent)setTimeout(()=>{try{toast(`🔓 새 기술: ${got.map(T=>T.ico+' '+T.name).join(', ')}! 🎓 낚시 기술에서 확인해요`,3000)}catch(e){}},1200);return got}
techSync(true);
function tNeed(T,lv){return lv>=5?Infinity:Math.max(2,Math.round(TECH_NEED[lv-1]*T.k))}
function tReady(T){const t=tSt(T.id);return t.lv>0&&t.lv<5&&t.p>=tNeed(T,t.lv)}
function TP(id,n){const T=TECH.find(x=>x.id===id),t=tSt(id);if(!T||!t.lv||t.lv>=5)return;const was=tReady(T);t.p=Math.min(tNeed(T,t.lv),t.p+(n||1));if(!was&&tReady(T))setTimeout(()=>{try{toast(`${T.ico} ${T.name} 강화할 수 있어요! 🎓 낚시 기술`,2400)}catch(e){}},1500)}
function XP(n){if(!n)return;const L0=pLv().L;save.xp+=Math.round(n);const L1=pLv().L;if(L1>L0){setTimeout(()=>{try{toast(`🎉 낚시꾼 Lv.${L1}!`,2200);sfx.perfect&&sfx.perfect()}catch(e){}},900);techSync()}}
function skV(id){const T=TECH.find(x=>x.id===id),t=tSt(id);return T&&t.lv?T.v[t.lv-1]:0}
const skUp=()=>1+skV('pump'),skTens=()=>1-skV('drag'),skBite=()=>1+skV('bite'),skCast=()=>1+skV('thumb'),skCoin=()=>1+skV('clean'),skReach=()=>1+skV('over');
function skWait(){let m=1-skV('tide');try{m*=bait().lure?1-skV('jerk'):1-skV('depth')}catch(e){}return m}
function skFishMul(f){const v=skV('spot');return v&&!f.kind&&tierIx(f)>=2?1+v:1}
"""
s=s[:i]+TECH+s[j:]
# 3) reach hook
rep("let m=1;try{m=tkReach()}catch(e){}return Math.round(reachOf(R.id,rodLv(R.id))*m)};","let m=1;try{m=tkReach()*skReach()}catch(e){}return Math.round(reachOf(R.id,rodLv(R.id))*m)};")
# 4) practice/XP hooks
rep("if(castM>(save.castBest||0)){save.castBest=castM}","if(castM>(save.castBest||0)){save.castBest=castM}if(!xray){TP('over',1);if(grade==='perfect'){TP('thumb',1);XP(1)}}")
rep("function startFight(){fmReset();tapT=0;","function startFight(){fmReset();tapT=0;fMaxT=0;try{TP('bite',1)}catch(e){}")
rep("if(CK.push===-CK.runDir){run=Math.min(run,.12);tens=Math.max(0,tens-28-skV('turn'));","if(CK.push===-CK.runDir){TP('turn',1);XP(2);run=Math.min(run,.12);tens=Math.max(0,tens-28-skV('turn'));")
rep("    if(REELW()&&heavy&&run>0&&CK.push&&!CK.pushed){","    if(tens>fMaxT)fMaxT=tens;\n    if(REELW()&&heavy&&run>0&&CK.push&&!CK.pushed){")
rep("let holding=false,tapT=0;","let holding=false,tapT=0,fMaxT=0;")
# landing hooks: after dex update line
rep("d.n++;if(rec)d.best=fw;if(!LAWX&&(d.bg==null||GR>d.bg))d.bg=GR;save.dex[f.id]=d;",
"""d.n++;if(rec)d.best=fw;if(!LAWX&&(d.bg==null||GR>d.bg))d.bg=GR;save.dex[f.id]=d;
    try{if(!f.kind||f.kind==='squid'){TP('pump',1);TP('clean',1);TP('tide',.5);if(fMaxT>70)TP('drag',1);let lu=false;try{lu=!!bait().lure}catch(e){}if(lu)TP('jerk',1);else if(!SPOT().lake)TP('depth',1);
      if(!save.ptSeen)save.ptSeen={};if(!save.ptSeen[save.point]){save.ptSeen[save.point]=1;TP('spot',1)}if(LAWX){TP('release',1);coin+=skV('release');save.coins+=skV('release')}
      XP(5+tierIx(f)*4+GR*2+Math.min(20,Math.round(fw*2))+(LAWX?skV('release')*2:0))}else XP(2)}catch(e){}""")
# 5) remove SP toast
s=re.sub(r"\{const g=spTotal\(save\.pts\)-spTotal\(prev\);if\(g>0\)setTimeout\(\(\)=>\{try\{toast\(`✨ 기술 포인트[^`]*`,2600\);sfx\.perfect&&sfx\.perfect\(\)\}catch\(e\)\{\}\},1600\)\}","",s)
# 6) UI replace
i=s.index("/* 낚시 기술 화면 */");j=s.index("$('gpSk').addEventListener('click',");j=s.index("\n",j)+1
UI=r"""/* 낚시 기술 페이지 */
let tpCat='all';
function techReadyAny(){return TECH.some(tReady)}
function renderTech(){const P=pLv();$('tpLv').textContent='Lv.'+P.L;$('tpBarIn').style.width=Math.min(100,P.cur/P.need*100)+'%';$('tpXpTxt').textContent=`경험치 ${P.cur.toLocaleString('ko-KR')} / ${P.need.toLocaleString('ko-KR')} · 다음 레벨까지 ${(P.need-P.cur).toLocaleString('ko-KR')}`;
  $('tpCats').innerHTML=[['all','📚','전체'],...TECH_CAT].map(c=>`<button type="button" data-tc="${c[0]}" class="${tpCat===c[0]?'on':''}">${c[1]} ${c[2]}</button>`).join('');
  const cats=TECH_CAT.filter(c=>tpCat==='all'||tpCat===c[0]);
  $('tpList').innerHTML=cats.map(c=>`<h3 class="tpCatH">${c[1]} ${c[2]}</h3>`+TECH.filter(T=>T.cat===c[0]).map(T=>{const t=tSt(T.id),lv=t.lv,lock=!lv,need=tNeed(T,lv||1),rd=tReady(T),mx=lv>=5;
    return `<div class="tpCard${lock?' lock':''}${rd?' ready':''}"><div class="tpTop"><span class="tpIco">${T.ico}</span><div class="tpName"><b>${T.name}</b><span class="tpPip">${[1,2,3,4,5].map(i=>`<i class="${i<=lv?'on':''}"></i>`).join('')}</span></div>${lock?`<span class="tpLock">🔒 Lv.${T.open}</span>`:`<span class="tpLvB">Lv.${lv}${mx?' MAX':''}</span>`}</div>
      <p class="tpReal"><b>실제로는</b> ${T.real}</p>
      <p class="tpFx"><b>게임에서</b> ${lock?`Lv.1: ${T.fx(T.v[0])}`:mx?T.fx(T.v[4])+' (최고)':`${T.fx(T.v[lv-1])} → 다음 ${T.fx(T.v[lv])}`}</p>
      ${lock?`<p class="tpPr">낚시꾼 <b>Lv.${T.open}</b>이 되면 열려요 (지금 Lv.${P.L})</p>`:mx?`<p class="tpPr">✨ 완전히 익혔어요!</p>`:`<div class="tpPr"><span>연습: ${T.unit} <b>${Math.floor(t.p)}/${need}</b></span><div class="tpBar sm"><i style="width:${Math.min(100,t.p/need*100)}%"></i></div></div><button type="button" class="tpUp" data-tu="${T.id}" ${rd?'':'disabled'}>${rd?'⬆ 강화하기':'연습이 더 필요해요'}</button>`}
    </div>`}).join('')).join('')}
function openTech(){techSync(true);renderTech();$('techPage').hidden=false;$('techPage').querySelector('.tpBody').scrollTop=0}
$('tpCats').addEventListener('click',e=>{const b=e.target.closest('[data-tc]');if(!b)return;tpCat=b.dataset.tc;try{sfx.click()}catch(_){}renderTech()});
$('tpList').addEventListener('click',e=>{const b=e.target.closest('[data-tu]');if(!b||b.disabled)return;const T=TECH.find(x=>x.id===b.dataset.tu);if(!T||!tReady(T))return;const t=tSt(T.id);t.lv++;t.p=0;store();
  try{sfx.perfect()}catch(_){}try{buzz([30,40,60],200)}catch(_){}toast(`${T.ico} ${T.name} Lv.${t.lv}! ${T.fx(T.v[t.lv-1])}`,2400);renderTech();renderSide()});
$('tpBack').addEventListener('click',()=>{try{sfx.click()}catch(_){}$('techPage').hidden=true});
$('mSkill').addEventListener('click',()=>{try{sfx.click()}catch(_){}openTech()});
{const rs=renderSide;renderSide=function(){rs.apply(this,arguments);try{$('mSkill').classList.toggle('claim',techReadyAny());s2Dots();const P=pLv();const hl=$('hudLv');if(hl)hl.textContent='Lv.'+P.L}catch(e){}}}
$('gpSk').addEventListener('click',()=>{$('gearPop').hidden=true;try{sfx.click()}catch(_){}openTech()});
"""
s=s[:i]+UI+s[j:]
rep("try{const f=spFree();$('gpSkNow').textContent=f?` 배울 수 있는 포인트 ${f}개!`:` 배운 기술 ${skUsed()}단계`}catch(er){}",
    "try{const P=pLv(),r=TECH.filter(tReady).length;$('gpSkNow').textContent=` 낚시꾼 Lv.${P.L}${r?` · 강화 가능 ${r}개!`:''}`}catch(er){}")
# HUD lv badge
rep('<span class="pt"><b id="hudName">유저</b>','<span class="pt"><b id="hudName">유저</b><em id="hudLv" class="hudlv">Lv.1</em>')
# notice 108 text
m=re.search(r"\{id:108,date:'2026-12-12',tag:'새 기능',title:'✨ 낚시 기술 오픈!',body:'[^']*'\}",s);assert m
s=s.replace(m.group(0),"{id:108,date:'2026-12-12',tag:'새 기능',title:'🎓 낚시 기술 오픈!',body:'실제 낚시꾼의 기술 12가지를 익힐 수 있어요!\\n• 고기를 낚을수록 경험치가 쌓여 낚시꾼 레벨이 올라요. 레벨이 오르면 새 기술이 열려요.\\n• 기술은 연습할수록 강해져요. 예: PERFECT 캐스팅을 할수록 서밍, 좌우 밀기에 성공할수록 방향 틀기가 늘어요. 연습이 차면 「강화하기」를 눌러 다음 단계로!\\n• 던지기 · 입질 읽기 · 고기와 싸우기 · 루어 다루기 · 환경 읽기 · 마무리, 6가지 분야예요.\\n• ☰ 메뉴 › 🎓 기술, 또는 낚시 중 🎒 › 낚시 기술에서 볼 수 있어요.'}")
s=s.replace('data-go="mSkill">✨<small>기술</small>','data-go="mSkill">🎓<small>기술</small>')
s=s.replace('<button type="button" id="gpSk">✨ 낚시 기술','<button type="button" id="gpSk">🎓 낚시 기술')
css="""/* v11.6 낚시 기술 페이지 */
#techPage{position:fixed;inset:0;z-index:55;background:#eaf5fb;display:flex;flex-direction:column}
#techPage[hidden]{display:none!important}
.tpHead{display:flex;align-items:center;gap:8px;padding:calc(10px + env(safe-area-inset-top)) 12px 10px;background:#1b3a5c;color:#fff;border-bottom:3px solid #0b1a2c}
.tpHead h2{margin:0;font:20px Jua,sans-serif;font-weight:400}
.tpBack{width:40px;height:40px;font:24px Jua,sans-serif;background:#2c5784;color:#fff;border:2px solid #0b1a2c;cursor:pointer}
.tpBody{flex:1;overflow-y:auto;padding:12px 12px 40px;-webkit-overflow-scrolling:touch}
.tpMe{display:flex;align-items:center;gap:12px;background:#fff;border:3px solid #1b2230;padding:10px 12px}
.tpLv{display:flex;flex-direction:column;align-items:center;min-width:64px}.tpLv small{font:12px 'Gowun Dodum',sans-serif;color:#5a6478}.tpLv b{font:24px Jua,sans-serif;font-weight:400;color:#c98a00}
.tpXp{flex:1;min-width:0}.tpXp small{display:block;margin-top:4px;font:12px 'Gowun Dodum',sans-serif;color:#5a6478}
.tpBar{height:12px;background:#dfe5ec;border:2px solid #1b2230;overflow:hidden}.tpBar i{display:block;height:100%;background:linear-gradient(90deg,#ffb400,#ffd86b)}
.tpBar.sm{height:8px;border-width:1.5px;margin-top:3px}.tpBar.sm i{background:#3ab07a}
.tpIntro{font:13px/1.55 'Gowun Dodum',sans-serif;color:#33404f;margin:10px 2px}
.tpCats{display:flex;gap:6px;overflow-x:auto;padding:2px 0 8px;scrollbar-width:none}.tpCats::-webkit-scrollbar{display:none}
.tpCats button{flex:none;font:13px Jua,sans-serif;padding:6px 10px;background:#fff;border:2px solid #1b2230;cursor:pointer;white-space:nowrap}.tpCats button.on{background:#ffd36b}
.tpCatH{font:17px Jua,sans-serif;font-weight:400;margin:14px 2px 6px;color:#1b2230}
.tpCard{background:#fff;border:3px solid #1b2230;padding:10px 12px;margin-bottom:8px}
.tpCard.lock{background:#f1f3f6}.tpCard.lock .tpIco,.tpCard.lock .tpName{opacity:.55}
.tpCard.ready{border-color:#e8892b;box-shadow:inset 0 0 0 2px #ffcf80}
.tpTop{display:flex;align-items:center;gap:10px}
.tpIco{font-size:28px;width:36px;text-align:center;flex:none}
.tpName{flex:1;min-width:0}.tpName b{display:block;font:17px Jua,sans-serif;font-weight:400}
.tpPip{display:flex;gap:3px;margin-top:3px}.tpPip i{width:18px;height:6px;background:#dfe5ec;border:1px solid #1b2230}.tpPip i.on{background:#ffb400}
.tpLock,.tpLvB{flex:none;font:13px Jua,sans-serif;padding:3px 8px;border:2px solid #1b2230;background:#e4e7ec}.tpLvB{background:#fff3cf}
.tpReal,.tpFx{font:13px/1.55 'Gowun Dodum',sans-serif;margin:8px 0 0;color:#33404f}.tpReal b,.tpFx b{display:inline-block;font:12px Jua,sans-serif;font-weight:400;padding:1px 6px;margin-right:4px;background:#e6f0f8;border:1px solid #9fb6cc;color:#1b3a5c}
.tpFx{color:#1a6a8a}.tpFx b{background:#fff3cf;border-color:#e3c27a;color:#7a5a10}
.tpPr{font:12.5px 'Gowun Dodum',sans-serif;color:#5a6478;margin:8px 0 0}.tpPr b{color:#1b2230}
.tpUp{width:100%;margin-top:8px;font:15px Jua,sans-serif;padding:9px;border:2px solid #1b2230;background:#ffd36b;cursor:pointer}.tpUp:disabled{background:#eef0f3;color:#8a92a0;cursor:default}
.hudlv{font:10.5px Jua,sans-serif;font-style:normal;margin-left:4px;padding:0 4px;background:#ffb400;color:#1b2230;border-radius:3px}
"""
i=s.rindex('</style>');s=s[:i]+css+s[i:]
# remove old skill css block (harmless) - keep
open(p,'w').write(s);print('ok')
