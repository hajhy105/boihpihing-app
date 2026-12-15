p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:80],s.count(a))
    s=s.replace(a,b)

# 1) 데이터·효과 (민물 낚시대 뒤에 넣음)
anchor="const rodFx=k=>{const R=RODS.find(r=>r.id===save.rod);return !!(R&&R.fx===k)};"
TK=r"""
/* ---------- v11.5 채비 커스텀: 릴 · 봉돌 · 낚싯줄 · 뜰채 (사서 갖고, 갈아 끼우기) ---------- */
const TK={
 reel:[
  {id:'rl_2500',sh:'2500번',name:'기본 스피닝 2500번',ico:'🎛️',price:0,need:0,up:1,tr:1,desc:'처음 받는 무난한 스피닝 릴',fx:'기준 릴'},
  {id:'rl_2000',sh:'2000번',name:'라이트 스피닝 2000번',ico:'🎛️',price:120,need:0,up:1.15,tr:1.1,desc:'가볍고 빨리 감기는 작은 릴. 볼락·전갱이용',fx:'감기 +15% · 장력 +10%'},
  {id:'rl_4000',sh:'4000번',name:'중형 스피닝 4000번',ico:'🎛️',price:250,need:0,up:1.05,tr:.92,desc:'감기도 버티기도 무난한 만능 릴',fx:'감기 +5% · 장력 −8%'},
  {id:'rl_bait',sh:'베이트',name:'베이트릴',ico:'🎛️',price:450,need:3000,up:1.25,tr:.95,lure:true,fit:['runner','bass','boat','squid','jig'],desc:'루어를 정확하게 던지는 릴. 루어대 전용',fx:'루어 쓸 때 감기 +25% · 장력 −5%'},
  {id:'rl_8000',sh:'8000번',name:'대형 스피닝 8000번',ico:'🎛️',price:600,need:5000,up:.9,tr:.78,desc:'드랙이 센 큰 릴. 방어·부시리·잉어 대물용',fx:'감기 −10% · 장력 −22%'},
  {id:'rl_elec',sh:'전동릴',name:'전동릴',ico:'🔋',price:900,need:8000,up:1.35,tr:.9,boatOnly:true,fit:['boat','jig'],desc:'버튼으로 감는 선상용 릴. 선상대·지깅대 전용',fx:'배낚시·먼바다에서 감기 +35% · 장력 −10%'},
  {id:'rl_jang',sh:'장구통',name:'장구통릴',ico:'🥁',price:1200,need:12000,up:.95,tr:.68,fit:['king'],desc:'돌돔꾼들의 튼튼한 양축 릴. 돌돔대 전용',fx:'감기 −5% · 장력 −32%'}],
 sink:[
  {id:'sk_1',sh:'1호',name:'봉돌 1호',ico:'⚫',price:0,need:0,reach:1,bite:1,desc:'가장 흔히 쓰는 기본 봉돌',fx:'기준 봉돌'},
  {id:'sk_jo',sh:'좁쌀',name:'좁쌀봉돌',ico:'⚫',price:60,need:0,reach:.9,bite:1.25,light:true,desc:'아주 작은 봉돌. 미끼가 천천히 가라앉아 예민한 입질을 잡아요',fx:'챔질 시간 +25% · 비거리 −10% · 떠서 무는 고기 +15% · 물살 센 곳에선 입질 늦음'},
  {id:'sk_3',sh:'3호',name:'봉돌 3호',ico:'⚫',price:100,need:0,reach:1.08,bite:1,bot:1.12,desc:'조금 무거운 봉돌. 바닥을 더 잘 찍어요',fx:'비거리 +8% · 바닥 고기 +12%'},
  {id:'sk_10',sh:'10호',name:'봉돌 10호',ico:'⚫',price:250,need:0,reach:1.22,bite:.92,bot:1.25,heavy:true,fit:['bottom','carp','king'],desc:'원투용 무거운 봉돌. 원투대·대물 릴대·돌돔대 전용',fx:'비거리 +22% · 바닥 고기 +25% · 물살 센 곳 입질 빨라짐'},
  {id:'sk_30',sh:'30호',name:'봉돌 30호',ico:'⚫',price:500,need:6000,reach:1,bite:.95,bot:1.4,heavy:true,boatOnly:true,fit:['boat'],desc:'깊은 바다 선상용 큰 봉돌. 선상대 전용',fx:'배낚시·먼바다에서 바닥 고기 +40% · 입질 빨라짐'}],
 line:[
  {id:'ln_ny2',sh:'나일론2',name:'나일론 2호',ico:'🧵',price:0,need:0,tr:1,wait:1,reach:1,desc:'처음 감겨 있는 무난한 줄',fx:'기준 줄'},
  {id:'ln_cb15',sh:'카본1.5',name:'카본 1.5호',ico:'🧵',price:100,need:0,tr:1.12,wait:.9,reach:1,desc:'가늘어서 고기가 덜 경계해요. 대신 잘 끊어져요',fx:'입질 10% 빨라짐 · 장력 +12%'},
  {id:'ln_cb3',sh:'카본3',name:'카본 3호',ico:'🧵',price:200,need:0,tr:.9,wait:1.03,reach:1,desc:'굵고 질긴 줄',fx:'장력 −10% · 입질 3% 느림'},
  {id:'ln_pe15',sh:'PE1.5',name:'PE 1.5호 + 카본 목줄',ico:'🧵',price:400,need:2000,tr:.86,wait:.97,reach:1.1,desc:'가늘고 질긴 합사에 카본 목줄을 묶었어요',fx:'비거리 +10% · 장력 −14% · 입질 3% 빨라짐'},
  {id:'ln_pe4',sh:'PE4',name:'PE 4호 + 대물 목줄',ico:'🧵',price:900,need:8000,tr:.72,wait:1.15,reach:1.05,desc:'대물용 굵은 합사. 아주 질기지만 고기가 경계해요',fx:'장력 −28% · 비거리 +5% · 입질 15% 느림'}],
 net:[
  {id:'nt_none',sh:'뜰채 없음',name:'뜰채 없음',ico:'🚫',price:0,need:0,drop:.1,desc:'손으로 들어 올려요',fx:'3kg 넘는 고기는 10% 확률로 발 앞에서 털려요'},
  {id:'nt_s',sh:'뜰채4m',name:'소형 뜰채 4m',ico:'🥅',price:150,need:0,drop:.03,desc:'방파제에서 쓰기 좋은 가벼운 뜰채',fx:'3kg 넘는 고기 털림 3%'},
  {id:'nt_l',sh:'뜰채6m',name:'대형 뜰채 6m',ico:'🥅',price:500,need:4000,drop:0,desc:'높은 갯바위에서도 닿는 긴 대형 뜰채',fx:'발 앞 털림 없음'}]};
const TK_SLOT={reel:['🎛️','릴'],sink:['⚫','봉돌'],line:['🧵','낚싯줄'],net:['🥅','뜰채']};
const TK_BOT=new Set(['nr','ur','gw','cd','dd','sb','sd','bj','mn','dg','ns','hd','dgb','ddm','cgj','brm','agu','mun','dl','ndb','bbr','dwb','dja','mgi','bje','img','hye']);
const TK_FLOAT=new Set(['bl','gs','bd','hk','jg','jc','yg','bng','ddb']);
if(!save.tk||typeof save.tk!=='object')save.tk={};if(!save.tk.own)save.tk.own={};if(!save.tk.eq)save.tk.eq={};
for(const g in TK){if(!TK[g].some(x=>x.id===save.tk.eq[g]))save.tk.eq[g]=TK[g][0].id}
const tkItem=(g,id)=>TK[g].find(x=>x.id===id)||TK[g][0];
function tkOwn(g,it){return !it.price||!!save.tk.own[it.id]}
function tkNoReel(R){R=R||curRod();return R.fx==='pole'||R.fx==='fpole'}
function tkFits(g,it,R){R=R||curRod();if(g==='reel'&&tkNoReel(R))return false;return !it.fit||it.fit.includes(R.fx)}
function tkBoatSpot(){const S=SPOT();return ['boat','sea','ika'].includes(S.id)}
function tkFlowSpot(){const S=SPOT();return !!S.flow||tkBoatSpot()}
function tkLureNow(){try{return !!bait().lure}catch(e){return false}}
/* 지금 실제로 쓰이는 채비 (안 맞는 건 기본으로) */
function tkEq(g){const R=curRod();if(g==='reel'&&tkNoReel(R))return null;const it=tkItem(g,save.tk.eq[g]);return tkFits(g,it,R)?it:TK[g][0]}
function tkSink(){return tkLureNow()?null:tkEq('sink')}
function tkUp(){const r=tkEq('reel');if(!r)return 1;if(r.lure&&!tkLureNow())return 1;if(r.boatOnly&&!tkBoatSpot())return 1;return r.up}
function tkTens(){const r=tkEq('reel'),l=tkEq('line');let k=(r?(r.boatOnly&&!tkBoatSpot()?1:r.tr):1)*(l?l.tr:1);return Math.max(.62,Math.min(1.25,k))}
function tkWait(){const l=tkEq('line'),k=tkSink();let m=l?l.wait:1;if(k&&tkFlowSpot()){if(k.light)m*=1.3;else if(k.heavy&&(!k.boatOnly||tkBoatSpot()))m*=.9}return Math.max(.75,Math.min(1.4,m))}
function tkBite(){const k=tkSink();return k?k.bite:1}
function tkReach(){const k=tkSink(),l=tkEq('line');return (k?k.reach:1)*(l?l.reach:1)}
function gearFishMul(f){const k=tkSink();if(!k)return 1;if(k.light)return TK_FLOAT.has(f.id)?1.15:TK_BOT.has(f.id)?.95:1;if(k.bot&&TK_BOT.has(f.id))return k.boatOnly&&!tkBoatSpot()?1:k.bot;return 1}
function tkNetDrop(){if(!heavy||!fish||fish.kind||fw<3||SPOT().lake)return false;const n=tkEq('net');return Math.random()<(n?n.drop:0)}
function tkLabel(){const r=tkEq('reel'),k=tkSink(),l=tkEq('line'),n=tkEq('net');return [r?r.sh:'릴 없음',k?k.sh:'루어',l.sh,n.id==='nt_none'?'':n.sh].filter(Boolean).join(' · ')}
"""
rep(anchor,anchor+TK)

# 2) 효과 연결
rep("const castMax=()=>{const R=RODS.find(r=>r.id===save.rod)||RODS[0];return reachOf(R.id,rodLv(R.id))};",
    "const castMax=()=>{const R=RODS.find(r=>r.id===save.rod)||RODS[0];let m=1;try{m=tkReach()}catch(e){}return Math.round(reachOf(R.id,rodLv(R.id))*m)};")
rep("*spotMul(f)*rodFishMul(f);\n  const tot","*spotMul(f)*rodFishMul(f)*gearFishMul(f);\n  const tot")
rep("waitT=rnd(2.2,6.5)*(WX.wait||1)*(save.chair&&save.chairOn?.9:1);","waitT=rnd(2.2,6.5)*(WX.wait||1)*(save.chair&&save.chairOn?.9:1)*tkWait();")
rep("biteT=Math.max(2,biteWindow(fw)*(fish.hard?.9:1))*(xray?XRAY.bite:1);","biteT=Math.max(2,biteWindow(fw)*(fish.hard?.9:1)*tkBite())*(xray?XRAY.bite:1);")
a="*(fwE>R.max?1.2:1)*(WX.tr||1)*(SPOT().tr||1)}"
rep(a,a+"\n  P.up*=tkUp();if(heavy&&P.tr)P.tr*=tkTens();")
rep("    if(gauge>=100)finish(true);\n","    if(gauge>=100){if(tkNetDrop())finish(false,'drop');else finish(true)}\n")
rep("tired:['시간 초과','고기를 끌어내지 못했어요.']}[kind];","tired:['시간 초과','고기를 끌어내지 못했어요.'],drop:['발 앞에서 털렸어요!','다 끌어올린 큰 고기가 마지막에 바늘이 빠졌어요. 🎒 내 장비 › 채비에서 뜰채를 갖추면 놓치지 않아요.']}[kind];")
rep("['escape','break','snag','tired'].includes(kind)","['escape','break','snag','tired','drop'].includes(kind)")

# 3) 내 장비 칸 · 화면
rep("""      <button type="button" data-it="skin"><canvas width="108" height="44"></canvas><i>스킨</i><b></b></button>
    </div>""","""      <button type="button" data-it="skin"><canvas width="108" height="44"></canvas><i>스킨</i><b></b></button>
      <button type="button" data-it="tackle"><span class="tkSl">🧰</span><i>채비</i><b></b></button>
    </div>""")
rep("""    <section class="invSec" data-is="skin" hidden>""","""    <section class="invSec" data-is="tackle" hidden><h2>🧰 채비 <small class="dexcount" id="tkN"></small></h2><p class="tip" style="margin-top:0">릴 · 봉돌 · 낚싯줄 · 뜰채를 한 번 사면 계속 내 것이에요. 포인트와 낚싯대에 맞게 갈아 끼우세요.</p><p class="tkNow" id="tkNow"></p>
      <h3 class="tkH">🎛️ 릴 <small id="tkReelNote"></small></h3><div class="shop" id="tkReel"></div>
      <h3 class="tkH">⚫ 봉돌 <small id="tkSinkNote"></small></h3><div class="shop" id="tkSink"></div>
      <h3 class="tkH">🧵 낚싯줄</h3><div class="shop" id="tkLine"></div>
      <h3 class="tkH">🥅 뜰채</h3><div class="shop" id="tkNet"></div></section>
    <section class="invSec" data-is="skin" hidden>""")
rep(".invSlots{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-bottom:8px}",".invSlots{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin-bottom:8px}")
rep("""      <button type="button" class="chip chipbtn" id="baitChip">🦐 크릴</button>""","""      <button type="button" class="chip chipbtn" id="baitChip">🦐 크릴</button>
      <button type="button" class="chip chipbtn" id="tkChip">🧰 채비</button>""")
rep("const GRIDS=['shop','skins','looks','pets','baitShop','s2Items','dex'];","const GRIDS=['shop','skins','looks','pets','baitShop','s2Items','dex','tkReel','tkSink','tkLine','tkNet'];")

css=""".invSlots .tkSl{font-size:28px;line-height:44px;height:44px}
.invSlots button b{font-size:11px;word-break:keep-all}
.tkH{font:16px Jua,sans-serif;font-weight:400;margin:14px 0 6px;color:#1b2230}.tkH small{font:12px 'Gowun Dodum',sans-serif;color:#7a5a20;margin-left:4px}
.tkNow{background:#fff5d6;border:2px solid #1b2230;padding:6px 10px;font:13px 'Gowun Dodum',sans-serif;margin:6px 0 2px}
.rod .tkfx{color:#1a6a8a;font-size:12px}
.rod.nofit{opacity:.55}
"""
i=s.rindex('</style>');s=s[:i]+css+s[i:]

# 4) 그리기 · 사기 · 끼우기
UI=r"""
/* ---------- v11.5 채비 화면 ---------- */
const TK_EL={reel:'tkReel',sink:'tkSink',line:'tkLine',net:'tkNet'};
function renderTackle(){const R=curRod(),fmt=n=>n.toLocaleString('ko-KR');if(!$('tkReel'))return;
  for(const g in TK){const el=$(TK_EL[g]);
    el.innerHTML=TK[g].map(it=>{const own=tkOwn(g,it),on=save.tk.eq[g]===it.id,lock=save.pts<it.need,fit=tkFits(g,it,R);
      const btn=own?`<button type="button" data-tk="eq:${g}:${it.id}" ${on?'disabled':''}>${on?'끼우는 중':'끼우기'}</button>`
        :lock?`<button type="button" disabled>🔒 ${fmt(it.need)}점에 열려요</button>`
        :`<button type="button" class="buy" data-tk="buy:${g}:${it.id}" ${save.coins>=it.price?'':'disabled'}>🪙 ${fmt(it.price)} 코인에 구매</button>`;
      const tag=on?(fit?'끼우는 중':'끼움 · 안 맞는 대'):own?'보유':lock?`🔒 ${fmt(it.need)}점`:`🪙${fmt(it.price)}`;
      return `<div class="rod${on?' on':''}${lock&&!own?' lock':''}${own&&!fit?' nofit':''}" data-tag="${tag}"><span class="bbig">${it.ico}</span><b>${it.name}</b><small>${it.desc}</small><p class="tip tkfx">✨ ${it.fx}</p>${!fit?`<p class="tip">⚠ 지금 낚싯대(${R.type})에는 안 맞아요${g==='reel'&&tkNoReel(R)?' — 릴 없이 쓰는 대예요':''}</p>`:''}${btn}</div>`}).join('')}
  const n=Object.keys(TK).reduce((a,g)=>a+TK[g].filter(it=>tkOwn(g,it)).length,0),tot=Object.keys(TK).reduce((a,g)=>a+TK[g].length,0);
  $('tkN').textContent=`${n} / ${tot} 보유`;
  $('tkNow').innerHTML=`지금 채비: <b>${R.name}</b> · ${tkLabel()}`;
  $('tkReelNote').textContent=tkNoReel(R)?'(지금 낚싯대는 릴 없이 써요)':'';
  $('tkSinkNote').textContent=tkLureNow()?'(루어를 쓰는 중이라 봉돌은 안 써요)':''}
function tkChipPaint(){const c=$('tkChip');if(c)c.textContent='🧰 '+tkLabel()}
function tkClick(e){const b=e.target.closest('button[data-tk]');if(!b||b.disabled)return;const[a,g,id]=b.dataset.tk.split(':'),it=TK[g]&&TK[g].find(x=>x.id===id);if(!it)return;
  if(a==='buy'){if(tkOwn(g,it))return;if(save.pts<it.need){toast(`🔒 ${it.need.toLocaleString('ko-KR')}점이 되면 살 수 있어요`);return}if(save.coins<it.price){toast('코인이 부족해요');return}
    save.coins-=it.price;save.tk.own[it.id]=1;save.tk.eq[g]=it.id;store();sfx.coin&&sfx.coin();
    toast(`${it.ico} ${eulN(it.name)} 샀어요! 바로 끼웠어요${tkFits(g,it)?'':' (지금 낚싯대엔 안 맞아요)'}`,2400)}
  else if(a==='eq'){if(!tkOwn(g,it))return;save.tk.eq[g]=it.id;store();sfx.click&&sfx.click();toast(`${it.ico} ${eulN(it.name)} 끼웠어요${tkFits(g,it)?'':' — 지금 낚싯대엔 안 맞아서 기본 채비로 낚아요'}`,2200)}
  renderSide()}
for(const g in TK_EL){const el=$(TK_EL[g]);if(el)el.addEventListener('click',tkClick)}
$('tkChip').addEventListener('click',()=>{sfx.click&&sfx.click();openInv('tackle')});
{const rs=renderSide;renderSide=function(){rs.apply(this,arguments);try{renderTackle()}catch(e){}try{tkChipPaint()}catch(e){}}}
"""
anchor2="$('invSlots').addEventListener('click',e=>{"
rep(anchor2,UI+anchor2)
# 슬롯 이름
rep("""if(t==='skin'){const x=cv.getContext('2d');""","""if(t==='tackle'){const r0=tkEq('reel'),k0=tkEq('sink');nm.textContent=(r0?r0.sh:'릴 없음')+' · '+k0.sh;b.dataset.n=Object.keys(TK).reduce((a,g)=>a+TK[g].filter(it=>tkOwn(g,it)).length,0)+'/'+Object.keys(TK).reduce((a,g)=>a+TK[g].length,0)}
    if(t==='skin'){const x=cv.getContext('2d');""")

# 5) 공지
rep("{id:105,date:'2026-12-11'","{id:106,date:'2026-12-11',tag:'새 기능',title:'🧰 채비 커스텀 오픈!',body:'🎒 내 장비 › 🧰 채비에서 릴 · 봉돌 · 낚싯줄 · 뜰채를 사서 갈아 끼울 수 있어요. 한 번 사면 계속 내 것이에요.\\n• 릴: 감기 속도와 버티는 힘(장력)이 달라져요. 민장대·붕어대는 릴 없이 써요.\\n• 봉돌: 가벼우면 챔질 시간이 길고, 무거우면 멀리 가서 바닥 고기가 잘 물어요. 물살 센 곳에선 가벼운 봉돌이 흘러요.\\n• 낚싯줄: 가늘면 입질이 빠르지만 잘 끊어지고, 굵으면 질기지만 고기가 경계해요.\\n• 뜰채: 3kg 넘는 고기는 뜰채가 없으면 발 앞에서 털릴 수 있어요!\\n낚시 화면 위 🧰 칩을 누르면 바로 채비를 바꿀 수 있어요.'},\n{id:105,date:'2026-12-11'")
open(p,'w').write(s)
print('ok')
