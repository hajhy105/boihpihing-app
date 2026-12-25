/* ===== 첫 화면: 소식 홈 (12/25 사장님 선택) — 명소 그림 + 이어서 하기 + 축제 · 퀘스트 ===== */
const HOM={key:''};
{const m=$('menu');for(const id of['h2','h2top']){const d=document.createElement('div');d.id=id;m.appendChild(d)}m.classList.add('hv');$('mPlay').textContent='낚시터 고르기 ▶'}
function homThumb(r){const L=LM_SRC[r];return L?`style="background-image:url(${L[1]})"`:''}
function homLast(){const p=POINT()||POINTS.find(x=>x.id===save.point);if(!p)return'';
 return `<button type="button" class="h2go" data-h2="last"><i class="th" ${homThumb(p.r)}></i><span><small>${save.catches||save.pts?'마지막 낚시터':'추천 낚시터'} · ${regionName(p.r)}</small><b>${esc(p.name)}</b></span><em>${save.catches||save.pts?'이어서':'바로 가기'} ▶</em></button>`}
function homWx(){try{const R=WX_REGIONS.find(r=>r.id===(save.wxSet||{}).region)||{};return `${wxIco(WX)} ${R.name?R.name+' ':''}${WX.name}${WX.temp!=null?' '+WX.temp+'°':''}`}catch(e){return''}}
function homEvt(){const L=[...EVENTS.filter(evtOn),...EVENTS.filter(evtSoon)];return L.length?L[LM.i%L.length]:null}/* 축제가 여럿이면 명소 그림이 바뀔 때 번갈아 */
function homPaint(){const m=$('menu'),B=$('h2'),TP=$('h2top');if(!B||m.hidden)return;const E=homEvt(),Q=(save.quest&&save.quest.list)||[],n=Q.length||3,dn=Q.filter(q=>q.have>=q.need).length,get=Q.some(q=>q.have>=q.need&&!q.claimed),nx=Q.find(q=>q.have<q.need),id=LM.order[LM.i];
 const key=[save.point,save.pts,E&&E.id,E&&evtOn(E),E&&evtLeft(E),dn,get,homWx(),innerWidth,innerHeight,LM.i,document.fonts.status].join('|');if(key===HOM.key)return;HOM.key=key;
 TP.innerHTML=`<span class="h2chip">${homWx()}</span><span class="h2chip">📍 ${LM_SRC[id][0].startsWith(regionName(id))?'':regionName(id)+' '}${LM_SRC[id][0]}</span>`;
 TP.style.top=(document.querySelector('#menu .s2sub').getBoundingClientRect().bottom-m.getBoundingClientRect().top+10)+'px';
 B.innerHTML=homLast()+(E?`<button type="button" class="h2c" data-h2="evt"><small>${E.ico} ${evtOn(E)?'진행 중 축제':'곧 열리는 축제'}</small><b>${E.name}</b><em>${evtOn(E)?`${evtLeft(E)}일 남음`:`${E.from[0]}월 ${E.from[1]}일 시작`}</em></button>`:'')
  +`<button type="button" class="h2c${get?' claim':''}${E?'':' wide'}" data-h2="quest"><small>📜 오늘의 퀘스트</small><b>${dn} / ${n} 완료</b><em>${get?'보상을 받으세요!':nx?esc(questText(nx)):'오늘 퀘스트 끝!'}</em></button>`}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#h2 [data-h2]');if(!b)return;const k=b.dataset.h2;sfx.click&&sfx.click();
 if(k==='last')homGo();else if(k==='evt')$('mNotice').click();else $('mQuest').click()});
function homGo(){const P=POINT();if(P)save.region=P.r;spotFromMenu=true;$('menu').hidden=true;$('spotScreen').hidden=true;setTimeout(fitTitle,0);spotDone()}
{const o=drawMenu;let n=0;drawMenu=function(){const r=o.apply(this,arguments);try{if(!(n++%12))homPaint()}catch(e){if(!HOM.er){HOM.er=1;console.error('home',e)}}return r}}
