/* ===== 첫 화면 새 구성 시안 (12/25) 0=지금 1=캐릭터 2=전국 지도 3=소식 ===== */
const HOM={v:0,fr:false,key:'',cv:null};
{const m=$('menu');const a=document.createElement('canvas');a.id='h2cv';a.hidden=true;m.appendChild(a);HOM.cv=a;
 for(const id of['h2','h2top']){const d=document.createElement('div');d.id=id;d.hidden=true;m.appendChild(d)}
 a.addEventListener('click',()=>{sfx.click&&sfx.click();openInv()})}
function homThumb(r){const L=LM_SRC[r];return L?`style="background-image:url(${L[1]})"`:''}
function homLast(){const p=POINT()||POINTS.find(x=>x.id===save.point);if(!p)return'';
 return `<button type="button" class="h2go" data-h2="last"><i class="th" ${homThumb(p.r)}></i><span><small>${save.homeSeen===0?'추천 낚시터':'마지막 낚시터'} · ${regionName(p.r)}</small><b>${esc(p.name)}</b></span><em>이어서 ▶</em></button>`}
function homWx(){try{const R=WX_REGIONS.find(r=>r.id===(save.wxSet||{}).region)||{};return `${wxIco(WX)} ${R.name?R.name+' ':''}${WX.name}${WX.temp!=null?' '+WX.temp+'°':''}`}catch(e){return''}}
function homEvt(){return EVENTS.find(evtOn)||EVENTS.find(evtSoon)}
function homSet(v){HOM.v=v;HOM.key='';const m=$('menu');m.classList.toggle('hv',v>0);for(let i=1;i<4;i++)m.classList.toggle('hv'+i,v===i);
 $('mPlay').textContent=v===2?'이어서 낚시하기 ▶':v===3?'낚시터 고르기 ▶':'게임하기 ▶';homPaint(true)}
function homPaint(force){const v=HOM.v,B=$('h2'),TP=$('h2top');B.hidden=!v;HOM.cv.hidden=v!==1;TP.hidden=v!==1&&v!==3;if(!v)return;
 const P=POINT()||{},E=homEvt(),Q=(save.quest&&save.quest.list)||[],dn=Q.filter(q=>q.have>=q.need).length;
 const key=[v,save.point,save.nick,HOM.fr,E&&E.id,dn,homWx(),innerWidth,innerHeight,LM.i].join('|');if(!force&&key===HOM.key)return;HOM.key=key;
 B.style.top='';
 const id=LM.order[LM.i];TP.innerHTML=`<span class="h2chip">${homWx()}</span><span class="h2chip">📍 ${LM_SRC[id][0].startsWith(regionName(id))?'':regionName(id)+' '}${LM_SRC[id][0]}</span>`;
 const sb=document.querySelector('#menu .s2sub').getBoundingClientRect(),mr=$('menu').getBoundingClientRect();TP.style.top=(sb.bottom-mr.top+10)+'px';
 if(v===1){B.innerHTML=homLast()}
 else if(v===2){const lg=document.querySelector('#menu .logo').getBoundingClientRect(),pb=$('mPlay').getBoundingClientRect(),top=lg.bottom-mr.top+4,av=pb.top-mr.top-top-6,w=Math.min(mr.width,av*360/516);
  B.style.top=top+'px';B.innerHTML=krmHtml(HOM.fr)+`<div class="h2seg" style="top:${Math.round(w*1.215)}px;left:calc(50% + ${Math.round(w*.16)}px);--sf:${Math.max(12,Math.min(16,w/360*15)).toFixed(1)}px"><button type="button" data-h2="sea" class="${HOM.fr?'':'on'}">바다 ${POINTS.filter(p=>!isFreshReg(p.r)).length}곳</button><button type="button" data-h2="fresh" class="${HOM.fr?'on':''}">민물 ${POINTS.filter(p=>isFreshReg(p.r)).length}곳</button></div>`;
  const M=B.querySelector('.krMap');M.style.width=w+'px';M.style.setProperty('--pf',Math.max(11,Math.min(17,w/360*14.5))+'px')}
 else{B.innerHTML=homLast()+(E?`<button type="button" class="h2c" data-h2="evt"><small>${E.ico} ${evtOn(E)?'진행 중 축제':'곧 열리는 축제'}</small><b>${E.name}</b><em>${evtOn(E)?`${evtLeft(E)}일 남음`:`${E.from[0]}월 ${E.from[1]}일 시작`}</em></button>`:'')
  +`<button type="button" class="h2c" data-h2="quest"><small>📜 오늘의 퀘스트</small><b>${dn} / ${Q.length||3} 완료</b><em>${dn<(Q.length||3)?esc(questText(Q.find(q=>q.have<q.need))):'보상을 확인하세요'}</em></button>`}}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#h2 [data-h2]');if(!b)return;const k=b.dataset.h2;sfx.click&&sfx.click();
 if(k==='last')homGo();else if(k==='sea'||k==='fresh'){HOM.fr=k==='fresh';homPaint(true)}else if(k==='evt')$('mNotice').click();else if(k==='quest')$('mQuest').click()});
function homGo(){const P=POINT();if(P)save.region=P.r;spotFromMenu=true;$('menu').hidden=true;$('spotScreen').hidden=true;setTimeout(fitTitle,0);spotDone()}
$('mPlay').addEventListener('click',e=>{if(HOM.v===2){e.stopImmediatePropagation();sfx.click&&sfx.click();homGo()}},true);
/* 지도 핀 → 그 지역 포인트 목록 */
document.addEventListener('click',e=>{const p=e.target.closest&&e.target.closest('#h2 .krPin');if(!p)return;e.stopImmediatePropagation();sfx.click&&sfx.click();save.region=p.dataset.region;KRM.next='reg';spotFromMenu=true;$('menu').hidden=true;openSpots()},true);
/* 캐릭터 그리기: 착용한 옷·모자·안경·펫 그대로 */
function homChar(t){const cv=HOM.cv,go=document.querySelector('#h2 .h2go'),mr=$('menu').getBoundingClientRect();if(!mr.width)return;
 const pb=(go&&go.offsetParent?go:$('mPlay')).getBoundingClientRect(),tp=$('h2top').getBoundingClientRect();
 const lm=mr.height*.565,bot=pb.top-mr.top-10,room=Math.min(bot-(tp.bottom-mr.top)-16,mr.width*.62);if(room<90){cv.style.display='none';return}cv.style.display='';
 const k=Math.max(2,Math.floor(room*3/62)/3),S=k,w=Math.ceil(mr.width/S),h=Math.ceil((bot-(tp.bottom-mr.top)-4)/S);
 if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}cv.style.height=h*S+'px';cv.style.width=w*S+'px';cv.style.top=(bot-h*S)+'px';
 const c=cv.getContext('2d');c.clearRect(0,0,w,h);c.imageSmoothingEnabled=false;
 const lk=LOOKS.some(l=>l.id===save.look)?save.look:'basic',im=angSpr(lk+'f'),W=30,H=36,feet=h-10,x0=Math.round(w*.36)-15,y0=feet-H+1+(Math.sin(t*2.2)>.6?-1:0);
 /* 방파제 */
 const pr=x0+W+9;px(c,0,feet,pr,3,'#d8d3c6');px(c,0,feet,pr,1,'#f0ebdf');px(c,0,feet+3,pr,h-feet-3,'#8f8a80');px(c,pr,feet,1,h-feet,'#1b1f2b');px(c,0,feet-1,pr+1,1,'#1b1f2b');for(let x=6;x<pr;x+=13)px(c,x,feet+4,1,h-feet,'#6f6a62');
 px(c,0,h-1,pr+1,1,'#1b1f2b');
 /* 아이스박스 */
 px(c,x0-13,feet-9,12,9,'#1b1f2b');px(c,x0-12,feet-8,10,2,'#fff');px(c,x0-12,feet-5,10,4,'#3a8fd0');
 const hx=x0+22,hy=y0+27,tx=Math.min(w-14,hx+24),ty=Math.max(3,hy-34),bx=Math.min(w-7,tx+7),by=feet+3+Math.round(Math.sin(t*1.6));
 c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=.6;c.beginPath();c.moveTo(tx,ty);c.quadraticCurveTo(bx+2,(ty+by)/2,bx,by);c.stroke();
 c.strokeStyle='#1b1f2b';c.lineWidth=2;c.beginPath();c.moveTo(hx-3,hy+4);c.quadraticCurveTo(hx+13,hy-22,tx,ty);c.stroke();c.strokeStyle='#e0a040';c.lineWidth=.9;c.stroke();
 for(let i=0;i<2;i++)px(c,bx-3-i*2,by+3+i*2,7+i*4,1,'rgba(255,255,255,.45)');px(c,bx-1,by-1,3,2,'#e23b2e');px(c,bx-1,by+1,3,1,'#fff');
 c.drawImage(im,x0,y0,W,H);for(const[a,b]of[[hx,hy],[x0+8,y0+26]]){px(c,a-1,b-1,4,4,'#2a1e24');px(c,a,b,2,2,'#ffd6b2')}
 try{if(petActive()){const pi=angSpr(petKey());c.drawImage(pi,x0+W-4,feet-12,14,12)}}catch(e){}}
{const o=drawMenu;let n=0;drawMenu=function(){const r=o.apply(this,arguments);try{if(HOM.v){if(!(n++%12))homPaint();if(HOM.v===1)homChar(performance.now()/1000)}}catch(e){if(!HOM.er){HOM.er=1;console.error('home',e)}}return r}}
addEventListener('resize',()=>setTimeout(()=>homPaint(true),60));
