/* v11.1 게임을 켤 때 축제 안내 (하루 한 번, 다른 창이 다 닫힌 뒤) */
function evtPopHtml(){const fm=d=>`${d[0]}/${d[1]}`;return EVENTS.filter(e=>evtOn(e)||evtSoon(e)).map(e=>{const R=WX_REGIONS.find(r=>r.id===e.reg)||{},on=evtOn(e);
  return`<div class="evtPop${on?'':' soon'}"><b>${e.ico} ${e.name}</b> <small>${on?`진행 중 · D-${evtLeft(e)}`:`${fm(e.from)} 오픈`}</small><p>${R.fresh?'🏞️ 민물':'🌊 바다'} · ${R.full||R.name||e.reg} · ${fm(e.from)}~${fm(e.to)}</p><p>${e.desc}</p><button type="button" class="evtGo" data-evgo="${e.reg}">${on?'바로 가기':'미리 보기'} ▶</button></div>`}).join('')}
function evtPopTry(force){const html=evtPopHtml();if(!html)return;if(!force&&save.evtPopDay===kstDay())return;
  let n=0;const tick=()=>{const busy=[...document.querySelectorAll('.modal')].some(m=>!m.hidden&&m.id!=='evtModal')||($('menu')&&$('menu').hidden&&st!=='idle');
    if(busy){if(++n<40)setTimeout(tick,700);return}$('evtMList').innerHTML=html;$('evtModal').hidden=false;save.evtPopDay=kstDay();store()};setTimeout(tick,1600)}
$('evtMClose').addEventListener('click',()=>{$('evtModal').hidden=true});
$('evtModal').addEventListener('click',e=>{if(e.target.id==='evtModal'){$('evtModal').hidden=true;return}const g=e.target.closest('[data-evgo]');if(!g)return;$('evtModal').hidden=true;save.region=g.dataset.evgo;store();try{sfx.click()}catch(x){}try{openSpots()}catch(x){}});
evtPopTry();
try{RK.on=false;try{for(const g in TK)for(const it of TK[g])if(it.price)save.tk.own[it.id]=1;0}catch(e){}save.pts=Math.max(save.pts||0,999999);save.coins=Math.max(save.coins||0,999999);
for(const r of RODS)save.rodsOwn[r.id]=1;for(const l of LOOKS)save.lkBuy[l.id]=1;for(const p of PETS)save.petsOwn[p.id]=1;save.petOwn=true;
for(const g of GLASSES)save.glasses[g.id]=1;save.chair=true;save.ramen=Math.max(save.ramen||0,99);
for(const b of BAITS)if(b.price>0)save.baits[b.id]=99;if(save.items)save.items.chum=99;save.brdOk=save.brdOk||0;
try{store()}catch(e){}try{renderSide()}catch(e){}try{renderMenu()}catch(e){}
setTimeout(()=>{try{toast('🔓 미리보기 v11.1: 낚시대·옷·미끼가 모두 열려 있어요 · 「게임하기」에서 🏞️ 민물낚시를 골라 보세요',4200)}catch(e){}},1200)}catch(e){console.warn('unlock',e)}