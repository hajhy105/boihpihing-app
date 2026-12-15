/* 게임하기 → 포인트 고르기 위에 「지금 가장 붐비는 곳」 바다·민물 (12/15) */
const HOT={t:0,busy:false,v:null};
function hotOpenOk(p){try{const iceE=EVENTS.find(e=>e.id==='ice');if(p.ice&&!evtOn(iceE))return false;if(p.type==='ika'&&!isNight())return false}catch(e){}return true}
async function hotFetch(){const now=Date.now();if(HOT.busy||(HOT.v&&now-HOT.t<45e3))return HOT.v;HOT.busy=true;
  try{let cnt={};if(window.__hotDemo)cnt=window.__hotDemo();else{const L=POINTS.filter(hotOpenOk);let k=0;
      const work=async()=>{while(k<L.length){const p=L[k++];const v=await roomCount(p.id);if(v)cnt[p.id]=v.n}};
      await Promise.all(Array.from({length:8},work))}
    const best={sea:null,fresh:null};let any=false;
    for(const p of POINTS){const n=cnt[p.id]||0;if(n)any=true;if(!n||!hotOpenOk(p))continue;const w=isFreshReg(p.r)?'fresh':'sea';if(!best[w]||n>best[w].n)best[w]={p,n}}
    HOT.v={best,ok:any||Object.keys(cnt).length>0};HOT.t=Date.now();return HOT.v}
  catch(e){return HOT.v}finally{HOT.busy=false}}
function hotHtml(){const v=HOT.v;const card=(w,ico,lab)=>{const b=v&&v.best[w];
    if(!v)return `<div class="hotC ${w}"><small>${ico} ${lab}</small><b class="hotWait">찾는 중…</b></div>`;
    if(!b)return `<div class="hotC ${w} none"><small>${ico} ${lab}</small><b>지금은 조용해요</b><em>먼저 들어가서 자리 잡아 보세요</em></div>`;
    const here=save.point===b.p.id;
    return `<div class="hotC ${w}"><small>${ico} ${lab}</small><b>${esc(b.p.name)}</b><em>${regionName(b.p.r)} · 👥 ${b.n}명 낚시 중</em><button type="button" class="hotGo" data-gopoint="${b.p.id}">${here?'여기서 낚시하기':'바로 가기 ▶'}</button></div>`};
  return `<div class="hotHd">🔥 지금 가장 붐비는 곳</div><div class="hotRow">${card('sea','🌊','바다낚시')}${card('fresh','🏞️','민물낚시')}</div>`}
function hotPaint(){const el=$('hotBar');if(el)el.innerHTML=hotHtml()}
{const o=renderSpotList;renderSpotList=function(){const r=o.apply(this,arguments);try{const L=$('spotList');if(L&&!$('hotBar')){const d=document.createElement('div');d.id='hotBar';L.prepend(d)}hotPaint();hotFetch().then(()=>{if(!$('spotScreen').hidden)hotPaint()})}catch(e){}return r}}
