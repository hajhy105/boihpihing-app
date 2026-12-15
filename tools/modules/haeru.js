/* ===================== 🔦 해루질 (12/14 미리보기) =====================
   물 빠진 갯벌·바위에서 손·뜰채·호미로 해산물 줍기. 간조 앞뒤로만, 밤엔 랜턴 불빛 안만 보임.
   물때: 달 나이로 계산한 추정값(실제 물때표와 다를 수 있음). 마을어장(어촌계)은 채취 금지. */
const HR_REG={
  incheon:{name:'인천 영흥도 갯벌',lag:5.0,ground:'mud',
    pool:['nakji','kkotge','ssok','gomdung','bajirak']},
  taean:{name:'태안 꽃지 갯벌',lag:3.9,ground:'mud',
    pool:['nakji','kkotge','ssok','gomdung','bajirak','sora']},
  mokpo:{name:'목포 압해도 갯벌',lag:1.6,ground:'mud',
    pool:['nakji','kkotge','gomdung','bajirak']},
  jeju:{name:'제주 조간대 바위',lag:0.4,ground:'rock',
    pool:['muneo','sora','boma','dolge','haesam']}};
const HR_SP={
  nakji:{n:'낙지',ico:'🐙',coin:60,act:'hold',tip:'구멍에 손을 넣고 꾹 눌러 끌어내요'},
  muneo:{n:'문어',ico:'🐙',coin:80,act:'hold',tip:'바위 틈의 문어를 꾹 눌러 떼어 내요'},
  kkotge:{n:'꽃게',ico:'🦀',coin:45,act:'chase',small:.35,lim:6.4,tip:'도망가기 전에 두 번 빨리 눌러요'},
  dolge:{n:'박하지(돌게)',ico:'🦀',coin:25,act:'chase',tip:'바위 밑으로 숨기 전에 두 번!'},
  ssok:{n:'쏙',ico:'🦐',coin:20,act:'pick'},
  gomdung:{n:'고둥',ico:'🐌',coin:8,act:'pick'},
  boma:{n:'보말',ico:'🐌',coin:10,act:'pick'},
  sora:{n:'소라',ico:'🐚',coin:18,act:'pick',small:.25,lim:7,tip:'7cm 안 되는 작은 소라는 놓아줘요'},
  haesam:{n:'해삼',ico:'🥒',coin:30,act:'pick',zone:1},
  bajirak:{n:'바지락',ico:'🦪',coin:6,act:'pick',zone:1}};
/* 달 나이 → 물때 (서해식 1~13물·조금·무시) */
const HR_SYN=29.530588853,HR_NM0=Date.UTC(2000,0,6,18,14);
function hrMoon(t){return(((t-HR_NM0)/864e5)%HR_SYN+HR_SYN)%HR_SYN}
function hrMul(t){const d=Math.floor(hrMoon(t))+1,n=((d+5)%15)+1;return{n,label:n===14?'조금':n===15?'무시':n+'물',sari:n>=6&&n<=9,amp:.55+.45*Math.cos(2*Math.PI*(n-7.5)/15)}}
/* 간조 시각(추정): 달이 남중하는 시각 + 지역 늦음 + 6.2시간 */
function hrLows(reg,t){const R=HR_REG[reg];if(!R)return[];const age=hrMoon(t);const k=new Date(t+9*36e5);k.setUTCHours(0,0,0,0);const day0=k.getTime()-9*36e5;
  const transit=day0+(12+age*24.84/HR_SYN*1)*36e5+age*0;const tr=day0+(12*36e5)+age*(24.84*36e5/HR_SYN)*1;
  const out=[];for(let i=-3;i<6;i++){out.push(tr+R.lag*36e5+6.21*36e5+i*12.42*36e5)}return out.sort((a,b)=>a-b)}
function hrNow(reg,t=Date.now()){const L=hrLows(reg,t);let best=L[0];for(const x of L)if(Math.abs(x-t)<Math.abs(best-t))best=x;
  const next=L.find(x=>x>t-2*36e5)||best;const dt=(t-best)/36e5;const M=hrMul(t);const q=Math.max(0,1-Math.abs(dt)/2.5)*M.amp;return{low:best,next,dt,q,M}}
const hrHM=t=>{const d=new Date(t+9*36e5);return String(d.getUTCHours()).padStart(2,'0')+':'+String(d.getUTCMinutes()).padStart(2,'0')};
if(!save.hr||typeof save.hr!=='object')save.hr={n:0,coins:0,dex:{},bad:0,rel:0};

/* ---------- 화면 ---------- */
let HR=null;
function hrOpen(reg,practice){const R=HR_REG[reg];if(!R)return;const T=hrNow(reg);
  if(!practice&&T.q<.12){hrGate(reg,T);return}
  const night=isNight(),lamp=!!(save.wear&&save.wear.on&&save.wear.on.lamp),vest=!!save.vestOn;
  const q=practice?.55:T.q;
  let el=$('hrScreen');if(!el){el=document.createElement('div');el.id='hrScreen';document.body.appendChild(el)}
  el.innerHTML=`<canvas id="hrCv"></canvas>
   <div class="hrHud"><div class="hrTop"><b>🔦 ${R.name}</b><small>${T.M.label}${T.M.sari?' · 사리':''} · 간조 ${hrHM(T.low)}${practice?' · 연습':''}</small></div>
   <div class="hrTide"><i id="hrTideIn"></i><span id="hrTideTx">물 들어오기까지</span></div>
   <div class="hrBag" id="hrBag">🧺 0</div><button type="button" id="hrOut">나가기</button></div>
   <div class="hrMsg" id="hrMsg"></div><div class="hrHold" id="hrHold"><i></i></div>`;
  el.hidden=false;
  const cv=$('hrCv'),W=innerWidth,H=innerHeight,dpr=Math.min(2,devicePixelRatio||1);cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+'px';cv.style.height=H+'px';
  const dur=(55+45*q)*1000,nItem=Math.round((7+15*q)*(night?1.25:1));
  /* 마을어장 구역: 화면 한쪽 띠 */
  const zone={x:W*(Math.random()<.5?0:.62),y:H*.3,w:W*.38,h:H*.42};
  const items=[];const pool=R.pool;
  for(let i=0;i<nItem;i++){let id=pool[Math.floor(Math.random()*pool.length)];const S=HR_SP[id];
    let x,y,tries=0;do{x=24+Math.random()*(W-48);y=H*.24+Math.random()*(H*.68);tries++}while(tries<20&&((!S.zone)===(x>zone.x&&x<zone.x+zone.w&&y>zone.y&&y<zone.y+zone.h))&&tries<20);
    const inZone=x>zone.x&&x<zone.x+zone.w&&y>zone.y&&y<zone.y+zone.h;
    const small=S.small&&Math.random()<S.small;const sz=S.lim?(small?+(S.lim*(.65+Math.random()*.3)).toFixed(1):+(S.lim*(1.05+Math.random()*.6)).toFixed(1)):0;
    items.push({id,x,y,vx:0,vy:0,got:0,hide:0,inZone,small,sz,tap:0,ph:Math.random()*6})}
  const rocks=[];const nr=R.ground==='rock'?16:6;for(let i=0;i<nr;i++)rocks.push({x:Math.random()*W,y:H*.2+Math.random()*H*.78,r:(R.ground==='rock'?22:12)+Math.random()*26});
  const pud=[];for(let i=0;i<7;i++)pud.push({x:Math.random()*W,y:H*.25+Math.random()*H*.7,rx:30+Math.random()*60,ry:8+Math.random()*14});
  HR={reg,R,el,cv,W,H,dpr,t0:performance.now(),dur,items,rocks,pud,zone,night,lamp,vest,practice,light:{x:W/2,y:H*.62},bag:[],bad:0,rel:0,hold:null,over:0,raf:0,q};
  hrMsg(night?(lamp?'헤드랜턴 불빛이 닿는 곳만 보여요. 손가락으로 비춰 보세요':'밤이에요! 랜턴이 없어서 불빛이 좁아요 (복장 탭 → 랜턴)'):'낮 해루질: 물 빠진 갯벌을 잘 살펴보세요',2600);
  cv.addEventListener('pointerdown',hrDown);cv.addEventListener('pointermove',hrMove);addEventListener('pointerup',hrUp);
  $('hrOut').onclick=()=>hrEnd('out');
  try{SND.pause&&0}catch(e){}
  HR.raf=requestAnimationFrame(hrLoop)}
function hrGate(reg,T){const R=HR_REG[reg];let el=$('hrGate');if(!el){el=document.createElement('div');el.id='hrGate';document.body.appendChild(el)}
  el.innerHTML=`<div class="s2box"><button type="button" class="s2x" data-hrg="x">X</button><h3>🌊 지금은 물이 차 있어요</h3>
   <p>해루질은 물이 빠지는 <b>간조 앞뒤 2시간쯤</b>만 할 수 있어요.</p>
   <div class="mcRows"><div>오늘 물때<b>${T.M.label}${T.M.sari?' (사리)':''}</b></div><div>다음 간조<b>${hrHM(T.next)} 무렵</b></div><div>장소<b>${R.name}</b></div></div>
   <p class="hrSm">※ 달의 모양으로 계산한 추정 시각이라 실제 물때표와 다를 수 있어요. 실제로 갈 땐 꼭 국립해양조사원 물때표를 확인하세요.</p>
   <div class="rpBtns"><button type="button" data-hrg="p">연습해 보기 (보상 없음)</button><button type="button" class="gh" data-hrg="x">닫기</button></div></div>`;
  el.hidden=false;el.onclick=e=>{const b=e.target.closest('[data-hrg]');if(!b&&e.target!==el)return;el.hidden=true;if(b&&b.dataset.hrg==='p')hrOpen(reg,true)}}
function hrMsg(t,ms=1600){const m=$('hrMsg');if(!m)return;m.textContent=t;m.classList.add('on');clearTimeout(hrMsg.t);hrMsg.t=setTimeout(()=>m.classList.remove('on'),ms)}
function hrWaterY(){const k=Math.min(1,(performance.now()-HR.t0)/HR.dur);return HR.H*(.08+.9*Math.pow(k,1.6))}
function hrLR(){return (HR.night?(HR.lamp?86:54):9999)}
function hrPt(e){const r=HR.cv.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top}}
function hrHit(p){let best=null,bd=1e9;for(const it of HR.items){if(it.got||it.hide>performance.now())continue;const d=Math.hypot(it.x-p.x,it.y-p.y);if(d<34&&d<bd){bd=d;best=it}}return best}
function hrSeen(it){if(!HR.night)return true;return Math.hypot(it.x-HR.light.x,it.y-HR.light.y)<hrLR()+6}
function hrDown(e){if(!HR||HR.over)return;const p=hrPt(e);HR.light.x=p.x;HR.light.y=p.y-40;
  const it=hrHit(p);if(!it||!hrSeen(it)||it.y<hrWaterY())return;const S=HR_SP[it.id];
  if(it.inZone){HR.bad++;it.hide=performance.now()+4000;try{buzz(60)}catch(_){}hrMsg('🚫 마을어장(어촌계 관리 구역)이에요! 여기서 캐면 불법이에요',2400);return}
  if(S.act==='hold'){HR.hold={it,t:performance.now()};$('hrHold').style.left=(p.x-30)+'px';$('hrHold').style.top=(p.y-70)+'px';$('hrHold').classList.add('on');return}
  if(S.act==='chase'){const now=performance.now();if(now-it.tap<800){hrGet(it)}else{it.tap=now;const a=Math.random()*6.28;it.vx=Math.cos(a)*2.2;it.vy=Math.sin(a)*1.4;hrMsg('버둥버둥! 한 번 더!',700)}return}
  hrGet(it)}
function hrMove(e){if(!HR||HR.over)return;const p=hrPt(e);HR.light.x=p.x;HR.light.y=p.y-40;if(HR.hold&&Math.hypot(p.x-HR.hold.it.x,p.y-HR.hold.it.y)>60)hrHoldFail()}
function hrUp(){if(!HR||!HR.hold)return;const k=(performance.now()-HR.hold.t)/1000;if(k<1)hrHoldFail()}
function hrHoldFail(){if(!HR.hold)return;const it=HR.hold.it;HR.hold=null;$('hrHold').classList.remove('on');it.hide=performance.now()+5000;hrMsg(`${HR_SP[it.id].n}가 구멍 속으로 쏙 숨었어요…`,1300)}
function hrGet(it){const S=HR_SP[it.id];it.got=1;
  if(it.small){HR.rel++;hrMsg(`📏 ${S.n} ${it.sz}cm — ${S.lim}cm 안 되는 어린 개체라 놓아줬어요 🌱`,2200);try{sfx.click()}catch(_){}return}
  HR.bag.push(it);$('hrBag').textContent='🧺 '+HR.bag.length;try{sfx.perfect()}catch(_){}try{buzz(25)}catch(_){}
  hrMsg(`${S.ico} ${S.n}${it.sz?' '+it.sz+'cm':''} 잡았다!`,900)}
function hrLoop(){if(!HR)return;const c=HR.cv.getContext('2d'),{W,H,dpr}=HR,now=performance.now(),k=(now-HR.t0)/HR.dur;c.setTransform(dpr,0,0,dpr,0,0);
  /* 갯벌·바위 바닥 */
  const rock=HR.R.ground==='rock';const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,rock?'#4b4f52':'#6d5b45');g.addColorStop(1,rock?'#2f3234':'#4a3b2b');c.fillStyle=g;c.fillRect(0,0,W,H);
  c.globalAlpha=.18;c.strokeStyle=rock?'#777':'#8a7558';for(let y=H*.15;y<H;y+=14){c.beginPath();for(let x=0;x<=W;x+=20)c.lineTo(x,y+Math.sin(x*.05+y)*3);c.stroke()}c.globalAlpha=1;
  for(const p of HR.pud){c.fillStyle='rgba(120,160,190,.35)';c.beginPath();c.ellipse(p.x,p.y,p.rx,p.ry,0,0,7);c.fill()}
  for(const r of HR.rocks){c.fillStyle=rock?'#1e2022':'#5b5a55';c.beginPath();c.ellipse(r.x,r.y,r.r,r.r*.62,0,0,7);c.fill();c.fillStyle='rgba(255,255,255,.08)';c.beginPath();c.ellipse(r.x-r.r*.25,r.y-r.r*.2,r.r*.45,r.r*.2,0,0,7);c.fill()}
  /* 마을어장 띠 */
  const z=HR.zone;c.fillStyle='rgba(255,140,40,.08)';c.fillRect(z.x,z.y,z.w,z.h);c.setLineDash([6,6]);c.strokeStyle='#ff8a2a';c.lineWidth=2;c.strokeRect(z.x+2,z.y+2,z.w-4,z.h-4);c.setLineDash([]);
  for(let i=0;i<4;i++){const bx=z.x+6+i*(z.w-12)/3,by=z.y+2;c.fillStyle='#ff6a1a';c.beginPath();c.arc(bx,by,5,0,7);c.fill()}
  c.fillStyle='#ffb36b';c.font='bold 12px Jua,sans-serif';c.fillText('마을어장 · 채취 금지',z.x+8,z.y+20);
  /* 생물 */
  const wy=hrWaterY();
  for(const it of HR.items){if(it.got)continue;if(it.hide>now)continue;
    if(it.vx||it.vy){it.x+=it.vx;it.y+=it.vy;it.vx*=.97;it.vy*=.97;if(Math.abs(it.vx)<.05){it.vx=0;it.vy=0}it.x=Math.max(14,Math.min(W-14,it.x))}
    if(it.y<wy)continue;const S=HR_SP[it.id];
    if(S.act==='hold'){c.fillStyle='#1b1410';c.beginPath();c.ellipse(it.x,it.y+6,9,5,0,0,7);c.fill();const b=(now/300+it.ph)%3;c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.arc(it.x+4,it.y+2-b*3,2,0,7);c.fill()}
    c.font='26px sans-serif';c.textAlign='center';c.globalAlpha=HR.night?1:.78;c.fillText(S.ico,it.x,it.y+(S.act==='hold'?-2:9));c.globalAlpha=1}
  c.textAlign='left';
  /* 밀물 */
  const wg=c.createLinearGradient(0,0,0,wy+18);wg.addColorStop(0,'#1e5a7a');wg.addColorStop(1,'#2f7fa0');c.fillStyle=wg;c.fillRect(0,0,W,wy);
  c.fillStyle='rgba(255,255,255,.55)';for(let x=0;x<W;x+=6){const yy=wy+Math.sin(x*.06+now/260)*3;c.fillRect(x,yy-2,4,2)}
  /* 어둠 + 랜턴 */
  if(HR.night){c.save();c.fillStyle='rgba(4,8,18,.93)';c.fillRect(0,0,W,H);c.globalCompositeOperation='destination-out';const L=HR.light,R=hrLR();const rg=c.createRadialGradient(L.x,L.y,R*.2,L.x,L.y,R);rg.addColorStop(0,'rgba(0,0,0,1)');rg.addColorStop(.75,'rgba(0,0,0,.85)');rg.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=rg;c.beginPath();c.arc(L.x,L.y,R,0,7);c.fill();c.restore();
    c.fillStyle='rgba(255,236,170,.10)';c.beginPath();c.arc(HR.light.x,HR.light.y,hrLR()*.9,0,7);c.fill()}
  /* 꾹 누르기 */
  if(HR.hold){const p=Math.min(1,(now-HR.hold.t)/1000);$('hrHold').firstElementChild.style.width=(p*100)+'%';if(p>=1){const it=HR.hold.it;HR.hold=null;$('hrHold').classList.remove('on');hrGet(it)}}
  /* 시간 */
  const left=Math.max(0,1-k);$('hrTideIn').style.width=(left*100)+'%';const sec=Math.ceil(left*HR.dur/1000);
  $('hrTideTx').textContent=sec>15?`물 들어오기까지 ${sec}초`:`⚠️ 밀물! ${sec}초 안에 나가요`;HR.el.classList.toggle('warn',sec<=15);
  if(sec===15&&!HR.w15){HR.w15=1;hrMsg('⚠️ 물이 빠르게 들어와요! 지금 나가야 안전해요',2200);try{buzz([80,60,80])}catch(_){}}
  if(k>=1){hrEnd('late');return}
  HR.raf=requestAnimationFrame(hrLoop)}
function hrEnd(how){if(!HR||HR.over)return;HR.over=1;cancelAnimationFrame(HR.raf);removeEventListener('pointerup',hrUp);
  let bag=HR.bag.slice(),lost=0,note='';
  if(how==='late'){if(HR.vest){note='🦺 구명조끼 덕분에 밀물 속에서도 안전하게 빠져나왔어요'}else{lost=Math.floor(bag.length*.3);bag=bag.slice(0,bag.length-lost);note=`🌊 늦게 나오느라 허둥대다 ${lost}마리를 놓쳤어요. 해루질은 밀물 전에 나와야 해요!`}}
  else note=bag.length?'👍 물이 차기 전에 안전하게 나왔어요 (안전 귀가 +10%)':'다음 간조에 다시 와 봐요';
  const cnt={};for(const it of bag)cnt[it.id]=(cnt[it.id]||0)+1;
  let coin=0;for(const it of bag)coin+=HR_SP[it.id].coin;coin=Math.round(coin*CM*(how==='out'&&bag.length?1.1:1)*(HR.practice?0:1));
  if(!HR.practice){save.coins+=coin;save.hr.n++;save.hr.coins+=coin;save.hr.bad+=HR.bad;save.hr.rel+=HR.rel;for(const id in cnt)save.hr.dex[id]=(save.hr.dex[id]||0)+cnt[id];store();try{renderSide()}catch(e){}}
  const rows=Object.entries(cnt).map(([id,n])=>`<div>${HR_SP[id].ico} ${HR_SP[id].n}<b>${n}마리</b></div>`).join('')||'<div>빈 바구니<b>0</b></div>';
  HR.el.insertAdjacentHTML('beforeend',`<div class="hrRes"><div class="s2box"><h3>🧺 해루질 결과${HR.practice?' (연습)':''}</h3><div class="mcRows">${rows}</div>
    ${HR.rel?`<p class="hrSm">🌱 어린 개체 ${HR.rel}마리는 놓아줬어요</p>`:''}${HR.bad?`<p class="hrSm hrBad">🚫 마을어장에서 캐려다 ${HR.bad}번 멈췄어요. 실제로는 처벌받을 수 있어요</p>`:''}
    <p class="hrSm">${note}</p><p class="hrCoin">${HR.practice?'연습이라 코인은 없어요':`🪙 +${coin.toLocaleString('ko-KR')}코인`}</p>
    <div class="rpBtns"><button type="button" id="hrDone">확인</button></div></div></div>`);
  $('hrDone').onclick=()=>{HR.el.hidden=true;HR.el.innerHTML='';HR=null}}
{const ab=window.appBack;window.appBack=()=>{if(HR&&!HR.over){hrEnd('out');return true}if($('hrGate')&&!$('hrGate').hidden){$('hrGate').hidden=true;return true}return ab?ab():false}}
/* 포인트 고르기 화면에 해루질 칸 */
{const orl=renderSpotList;renderSpotList=function(){orl.apply(this,arguments);try{const reg=save.region,R=HR_REG[reg];const el=$('spotList');if(!R||!el)return;const T=hrNow(reg),ok=T.q>=.12;
  const card=document.createElement('div');card.className='hrCard';
  card.innerHTML=`<div class="hrCi">🔦</div><div class="hrCt"><b>해루질 · ${R.name}</b><small>${T.M.label}${T.M.sari?' (사리)':''} · ${ok?`지금 간조 무렵 (${hrHM(T.low)})`:`다음 간조 ${hrHM(T.next)} 무렵`}</small><small class="hrCn">물 빠진 ${R.ground==='rock'?'바위':'갯벌'}에서 ${R.pool.map(i=>HR_SP[i].n).slice(0,4).join('·')} 줍기</small></div><button type="button" class="rbtn${ok?' on':''}" data-hr="${reg}">${ok?'들어가기':'물때 보기'}</button>`;
  const head=el.querySelector('.ptHead');el.insertBefore(card,head||el.firstChild)}catch(e){}}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-hr]');if(!b)return;try{sfx.click()}catch(_){}$('spotScreen').hidden=true;hrOpen(b.dataset.hr,false)});
