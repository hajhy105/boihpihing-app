p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
# modal html
rep('<div id="evtModal" class="modal" hidden>','''<div id="skillModal" class="modal" hidden>
  <div class="modal-card skcard" role="dialog" aria-labelledby="skTitle">
    <h3 id="skTitle">✨ 낚시 기술</h3>
    <p class="sksp">기술 포인트 <b id="skSP">0</b> · <small id="skNext"></small></p>
    <div id="skList"></div>
    <div class="modal-btns"><button type="button" id="skReset" class="okbtn sub">초기화 (300코인)</button><button type="button" id="skClose" class="okbtn">닫기</button></div>
  </div>
</div>

<div id="evtModal" class="modal" hidden>''')
rep('<button type="button" id="gpTk">🧰 채비 바꾸기<small id="gpTkNow"></small></button></div>',
    '<button type="button" id="gpTk">🧰 채비 바꾸기<small id="gpTkNow"></small></button><button type="button" id="gpSk">✨ 낚시 기술<small id="gpSkNow"></small></button></div>')
# data + effects (after gearFishMul definition)
anchor="function tkNetDrop(){return false}"
SK=r"""
/* ---------- v11.6 낚시 기술(스킬): 실제 낚시꾼 기술을 기술 포인트로 배워요 ---------- */
const SKILLS=[
 {id:'cast',ico:'🎯',name:'서밍 캐스팅',desc:'착수 직전 줄을 살짝 잡아 정확히 떨어뜨려요',lv:[.2,.4,.6],fx:v=>`PERFECT 구간 +${Math.round(v*100)}%`},
 {id:'bite',ico:'👀',name:'예신 읽기',desc:'톡톡 건드리는 예신을 보고 본신을 기다려요',lv:[.1,.2,.3],fx:v=>`챔질 가능 시간 +${Math.round(v*100)}%`},
 {id:'pump',ico:'💪',name:'펌핑',desc:'대를 세워 끌고, 숙이며 감아요',lv:[.06,.12,.18],fx:v=>`감기 속도 +${Math.round(v*100)}%`},
 {id:'drag',ico:'🎚️',name:'드랙 조절',desc:'세게 차고 나갈 땐 줄을 내줘요',lv:[.06,.12,.18],fx:v=>`장력 오름 −${Math.round(v*100)}%`},
 {id:'turn',ico:'🔄',name:'방향 틀기',desc:'도망가는 반대쪽으로 대를 눕혀 머리를 돌려요',lv:[10,20,35],fx:v=>`밀기 성공 시 장력 −${v} 더 · 반응 시간 +${(v/50).toFixed(1)}초`},
 {id:'tide',ico:'🌊',name:'물때 읽기',desc:'물이 움직이는 시간에 맞춰 던져요',lv:[.06,.12,.18],fx:v=>`입질 대기 −${Math.round(v*100)}%`},
 {id:'spot',ico:'🧭',name:'포인트 읽기',desc:'조류가 부딪히는 곳, 물색 경계를 노려요',lv:[.08,.16,.25],fx:v=>`귀한 어종 이상 +${Math.round(v*100)}%`},
 {id:'clean',ico:'🔪',name:'손질 솜씨',desc:'깔끔하게 손질해서 제값을 받아요',lv:[.05,.1,.15],fx:v=>`판매 코인 +${Math.round(v*100)}%`}];
const SK_TH=[200,500,1000,2000,3500,5000];
function spTotal(p){p=p||0;let n=SK_TH.filter(t=>p>=t).length;if(p>5000)n+=Math.floor((p-5000)/2500);return Math.min(n,SKILLS.length*3)}
function spNext(p){p=p||0;const t=SK_TH.find(t=>p<t);return t!=null?t:5000+(Math.floor((p-5000)/2500)+1)*2500}
if(!save.sk||typeof save.sk!=='object')save.sk={};
function skLv(id){return Math.max(0,Math.min(3,save.sk[id]||0))}
function skUsed(){return SKILLS.reduce((a,k)=>a+skLv(k.id),0)}
function spFree(){return Math.max(0,spTotal(save.pts)-skUsed())}
function skV(id){const k=SKILLS.find(x=>x.id===id),l=skLv(id);return l?k.lv[l-1]:0}
const skUp=()=>1+skV('pump'),skTens=()=>1-skV('drag'),skBite=()=>1+skV('bite'),skWait=()=>1-skV('tide'),skCast=()=>1+skV('cast'),skCoin=()=>1+skV('clean');
function skFishMul(f){const v=skV('spot');return v&&!f.kind&&tierIx(f)>=2?1+v:1}
"""
rep(anchor,anchor+SK)
# hooks
rep("function gradeOf(d){return d<=GRADES.perfect.w?'perfect':","function gradeW(k){return GRADES[k].w*(k==='perfect'?skCast():1)}\nfunction gradeOf(d){return d<=gradeW('perfect')?'perfect':")
rep("const e=z.querySelector('.'+k),w=GRADES[k].w;","const e=z.querySelector('.'+k),w=gradeW(k);")
rep("const e=v.querySelector('.'+k),w=GRADES[k].w;","const e=v.querySelector('.'+k),w=gradeW(k);")
rep("*spotMul(f)*rodFishMul(f)*gearFishMul(f);","*spotMul(f)*rodFishMul(f)*gearFishMul(f)*skFishMul(f);")
rep("*tkWait();waitT0=waitT;","*tkWait()*skWait();waitT0=waitT;")
rep("*tkBite())*(xray?XRAY.bite:1);","*tkBite()*skBite())*(xray?XRAY.bite:1);")
rep("  P.up*=tkUp();if(heavy&&P.tr)P.tr*=tkTens();","  P.up*=tkUp()*skUp();if(heavy&&P.tr)P.tr*=tkTens()*skTens();")
rep("if(REELW()){run+=.5;CK.runDir=","if(REELW()){run+=.5+skV('turn')/50;CK.runDir=")
rep("if(CK.push===-CK.runDir){run=Math.min(run,.12);tens=Math.max(0,tens-28);","if(CK.push===-CK.runDir){run=Math.min(run,.12);tens=Math.max(0,tens-28-skV('turn'));")
rep("const GR=sizeGrade(f,fw);if(!LAWX)coin=Math.max(1,Math.round(coin*GRADE_COIN[GR]));","const GR=sizeGrade(f,fw);if(!LAWX)coin=Math.max(1,Math.round(coin*GRADE_COIN[GR]*skCoin()));")
# SP gained toast after catch
rep("const unl=[];","const unl=[];{const g=spTotal(save.pts)-spTotal(prev);if(g>0)setTimeout(()=>{try{toast(`✨ 기술 포인트 +${g}! 🎒 › 낚시 기술에서 배워요`,2600);sfx.perfect&&sfx.perfect()}catch(e){}},1600)}")
# UI
UI=r"""
/* 낚시 기술 화면 */
function renderSkills(){const sp=spFree();$('skSP').textContent=sp;const nx=spNext(save.pts);$('skNext').textContent=spTotal(save.pts)>=SKILLS.length*3?'모든 기술 포인트를 모았어요':`다음 포인트까지 ${(nx-save.pts).toLocaleString('ko-KR')}점`;
  $('skList').innerHTML=SKILLS.map(k=>{const l=skLv(k.id),mx=l>=3;return `<div class="skrow${l?' on':''}"><span class="skico">${k.ico}</span><div class="skt"><b>${k.name} <small>Lv.${l}/3</small></b><small>${k.desc}</small><em>${l?'지금: '+k.fx(k.lv[l-1]):'아직 안 배웠어요'}${mx?'':` → 다음: ${k.fx(k.lv[l])}`}</em><span class="skpip">${[0,1,2].map(i=>`<i class="${i<l?'on':''}"></i>`).join('')}</span></div><button type="button" data-sk="${k.id}" ${mx||sp<1?'disabled':''}>${mx?'완성':'배우기'}</button></div>`}).join('');
  $('skReset').disabled=!skUsed()}
function openSkills(){renderSkills();openModal('skillModal')}
$('skList').addEventListener('click',e=>{const b=e.target.closest('[data-sk]');if(!b||b.disabled)return;const k=SKILLS.find(x=>x.id===b.dataset.sk);if(!k||spFree()<1||skLv(k.id)>=3)return;save.sk[k.id]=skLv(k.id)+1;store();try{sfx.perfect()}catch(_){}try{buzz(25)}catch(_){}toast(`${k.ico} ${k.name} Lv.${save.sk[k.id]}! ${k.fx(k.lv[save.sk[k.id]-1])}`,2200);renderSkills()});
$('skReset').addEventListener('click',()=>{if(!skUsed())return;if(save.coins<300){toast('코인이 300개 필요해요');return}save.coins-=300;save.sk={};store();toast('✨ 기술을 초기화했어요. 포인트를 다시 나눠 보세요',2000);renderSkills();renderSide()});
$('skClose').addEventListener('click',()=>{$('skillModal').hidden=true});
$('gpSk').addEventListener('click',()=>{$('gearPop').hidden=true;try{sfx.click()}catch(_){}openSkills()});
"""
rep("$('spotChip').addEventListener('click',()=>{",UI+"$('spotChip').addEventListener('click',()=>{")
rep("try{$('gpTkNow').textContent=' 지금: '+tkLabel()}catch(er){}","try{$('gpTkNow').textContent=' 지금: '+tkLabel()}catch(er){}try{const f=spFree();$('gpSkNow').textContent=f?` 배울 수 있는 포인트 ${f}개!`:` 배운 기술 ${skUsed()}단계`}catch(er){}")
css="""/* v11.6 낚시 기술 */
.skcard{max-width:420px}
.sksp{margin:0 0 8px;font:14px 'Gowun Dodum',sans-serif}.sksp b{font:20px Jua,sans-serif;color:#c98a00}.sksp small{color:#6a7486}
#skList{display:flex;flex-direction:column;gap:6px;max-height:min(58vh,470px);overflow-y:auto}
.skrow{display:flex;align-items:center;gap:8px;border:2px solid #1b2230;background:#fff;padding:6px 8px}
.skrow.on{background:#fff8e2}
.skico{font-size:24px;flex:none;width:30px;text-align:center}
.skt{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}.skt b{font:15px Jua,sans-serif;font-weight:400}.skt b small{font:12px 'Gowun Dodum',sans-serif;color:#6a7486}
.skt>small{font:12px 'Gowun Dodum',sans-serif;color:#5a6478}.skt em{font:12px 'Gowun Dodum',sans-serif;font-style:normal;color:#1a6a8a}
.skpip{display:flex;gap:3px;margin-top:2px}.skpip i{width:16px;height:6px;background:#d8dde6;border:1px solid #1b2230}.skpip i.on{background:#ffb400}
.skrow button{flex:none;font:14px Jua,sans-serif;padding:7px 10px;border:2px solid #1b2230;background:#ffd36b;cursor:pointer}.skrow button:disabled{background:#e4e7ec;color:#8a92a0}
.okbtn.sub{background:#fff!important}
"""
i=s.rindex('</style>');s=s[:i]+css+s[i:]
# notice
rep("{id:107,date:'2026-12-11'","{id:108,date:'2026-12-12',tag:'새 기능',title:'✨ 낚시 기술 오픈!',body:'실제 낚시꾼의 기술을 배울 수 있어요!\\n• 점수가 쌓이면 기술 포인트를 받아요(200·500·1000·2000·3500·5000점, 그다음 2500점마다).\\n• 🎒 › ✨ 낚시 기술에서 8가지 기술을 3단계까지 배워요: 서밍 캐스팅, 예신 읽기, 펌핑, 드랙 조절, 방향 틀기, 물때 읽기, 포인트 읽기, 손질 솜씨.\\n• 300코인으로 언제든 초기화해서 다시 나눌 수 있어요.'},\n{id:107,date:'2026-12-11'",1) if "{id:107,date:'2026-12-11'" in s else rep("{id:106,date:'2026-12-11'","{id:108,date:'2026-12-12',tag:'새 기능',title:'✨ 낚시 기술 오픈!',body:'실제 낚시꾼의 기술을 배울 수 있어요!\\n• 점수가 쌓이면 기술 포인트를 받아요(200·500·1000·2000·3500·5000점, 그다음 2500점마다).\\n• 🎒 › ✨ 낚시 기술에서 8가지 기술을 3단계까지 배워요: 서밍 캐스팅, 예신 읽기, 펌핑, 드랙 조절, 방향 틀기, 물때 읽기, 포인트 읽기, 손질 솜씨.\\n• 300코인으로 언제든 초기화해서 다시 나눌 수 있어요.'},\n{id:106,date:'2026-12-11'")
open(p,'w').write(s);print('ok')
