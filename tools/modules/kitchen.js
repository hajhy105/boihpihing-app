/* 12/17 🍳 주방: 아이스박스(낚은 생선) → 생선구이·생선튀김·회뜨기 타이밍 게임 → 가방(먹거리)에 보관, 먹으면 효과 */
const KIT_MAX=20;
const KIT_REC=[
 {id:'k_grill',g:'grill',name:'생선구이',fx:'입질이 빨리 와요',how:'노릇해질 때 뒤집기 · 앞뒤 2번',desc:'숯불에 소금 살짝, 노릇하게 구운 생선'},
 {id:'k_fry',g:'fry',name:'생선튀김',fx:'판매 코인 +20%',how:'기름 온도 170~180℃에 넣기 · 3번',desc:'바삭한 튀김옷을 입혀 튀긴 생선'},
 {id:'k_sashimi',g:'sash',name:'모둠회',fx:'귀한 고기가 더 잘 물어요',how:'칼이 점선에 올 때 썰기 · 4번',desc:'갓 잡은 생선을 얇게 뜬 회 한 접시'}];
if(typeof save.ice!=='object'||!Array.isArray(save.ice)){save.ice=[];const g=FISH.find(f=>f.name==='고등어')||FISH[0],j=FISH.find(f=>f.name==='전갱이')||FISH[0];save.ice.push({id:g.id,w:.6},{id:g.id,w:.5},{id:j.id,w:.3});save.iceGift=1;try{store()}catch(e){}}
KIT_REC.forEach(r=>{if(!FOODS.some(f=>f.id===r.id))FOODS.push({id:r.id,kit:1,reg:'',name:r.name,price:0,fx:r.fx,desc:r.desc,spr:__KSPR__[r.id]})});
/* 효과: 기존 먹거리 함수에 덧붙이기 */
{const w0=foodWait;foodWait=function(){return foodIs('k_grill')?.8:w0.apply(this,arguments)}}
{const c0=foodCoin;foodCoin=function(){return foodIs('k_fry')?1.2:c0.apply(this,arguments)}}
{const m0=foodFishMul;foodFishMul=function(f){if(foodIs('k_sashimi')){if(!f||f.boss||f.kind==='junk'||f.kind==='treasure'||f.kind==='earth')return 1;return tierIx(f)>=2?1.35:1}return m0.apply(this,arguments)}}
/* 낚으면 아이스박스로 (코인은 그대로) */
{const q0=questEvent;questEvent=function(kind,f,w){try{if(kind==='catch'&&f&&!f.boss&&!f.kind&&FISH.some(x=>x.id===f.id)){if(save.ice.length<KIT_MAX){save.ice.push({id:f.id,w:+(+w||f.min||.3).toFixed(2)});store()}else if(!kitFullWarned){kitFullWarned=1;setTimeout(()=>{try{toast('🧊 아이스박스가 가득 찼어요 · 주방에서 요리해 보세요',2200)}catch(_){}},1600)}}}catch(e){}return q0.apply(this,arguments)}}
let kitFullWarned=0,KIT_SEL=-1;
const kitFish=o=>FISH.find(f=>f.id===o.id)||FISH[0];
function kitFishCv(cv,o,w,h){try{fishCanvas(cv,kitFish(o),false,w,h)}catch(e){}}
function kitFoodCv(cv,id){const x=cv.getContext('2d');x.imageSmoothingEnabled=false;x.clearRect(0,0,16,16);x.drawImage(foodImg(id),0,0)}
function kitDraw(){const sc=$('kitScreen');if(!sc||sc.hidden)return;
  if(KIT_SEL>=save.ice.length)KIT_SEL=-1;if(KIT_SEL<0&&save.ice.length)KIT_SEL=0;
  $('kitIceN').textContent=`${save.ice.length} / ${KIT_MAX}`;
  const ice=$('kitIce');ice.innerHTML=save.ice.length?save.ice.map((o,i)=>`<button type="button" class="kf${i===KIT_SEL?' on':''}" data-kf="${i}"><canvas></canvas>${kitFish(o).name}<small>${o.w}kg</small></button>`).join(''):`<p class="kitEmpty">아이스박스가 비었어요. 낚시해서 생선을 잡아 오세요! 🎣</p>`;
  ice.querySelectorAll('[data-kf]').forEach(b=>kitFishCv(b.querySelector('canvas'),save.ice[+b.dataset.kf],62,30));
  const has=KIT_SEL>=0,nm=has?kitFish(save.ice[KIT_SEL]).name:'';
  $('kitRec').innerHTML=KIT_REC.map(r=>`<div class="kr"><canvas data-kc="${r.id}" width="16" height="16"></canvas><div class="kt"><b>${r.name}</b><small>🎮 ${r.how}</small><small>✨ 먹으면: ${r.fx}</small></div><button type="button" data-kcook="${r.g}" ${has?'':'disabled'}>${has?nm.length>4?'요리하기':nm+'로':'생선 없음'}</button></div>`).join('');
  $('kitRec').querySelectorAll('[data-kc]').forEach(cv=>kitFoodCv(cv,cv.dataset.kc));
  const own=KIT_REC.filter(r=>(save.foods[r.id]||0)>0);
  $('kitBag').innerHTML=own.length?own.map(r=>`<div class="kb"><canvas data-kc="${r.id}" width="16" height="16"></canvas>${r.name} ×${save.foods[r.id]}<button type="button" data-fdeat="${r.id}">먹기</button></div>`).join(''):`<p class="kitEmpty">아직 만든 요리가 없어요.</p>`;
  $('kitBag').querySelectorAll('[data-kc]').forEach(cv=>kitFoodCv(cv,cv.dataset.kc))}
function openKitchen(){KIT_SEL=-1;$('kitScreen').hidden=false;$('kitScreen').scrollTop=0;kitDraw();
  if(save.iceGift===1){save.iceGift=2;store();setTimeout(()=>{try{toast('🎁 주방 첫 방문 선물! 아이스박스에 생선 3마리를 넣어 뒀어요',2600)}catch(_){}},400)}}
$('kitClose').addEventListener('click',()=>{$('kitScreen').hidden=true;try{renderMenu()}catch(e){}});
$('kitScreen').addEventListener('click',e=>{const f=e.target.closest('[data-kf]');if(f){KIT_SEL=+f.dataset.kf;try{sfx.click()}catch(_){}kitDraw();return}
  const c=e.target.closest('[data-kcook]');if(c&&!c.disabled){kgStart(c.dataset.kcook)}});
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#kitScreen [data-fdeat]'))setTimeout(()=>{try{kitDraw()}catch(_){}},60)});

/* ---------- 타이밍 게임 (12/17 고퀄: 집게·젓가락·칼 모션) ---------- */
let KG=null;
const KG_DEF={
 grill:{title:'생선구이',rounds:2,rn:['아랫면 굽기','반대쪽 굽기'],L:'날것',R:'탐'},
 fry:{title:'생선튀김',rounds:3,rn:['첫 조각','둘째 조각','셋째 조각'],L:'140℃',R:'200℃'},
 sash:{title:'회뜨기',rounds:4,rn:['첫 점','둘째 점','셋째 점','넷째 점'],L:'',R:''}};
const KW=240,KH=160,KACT=1.25;
const kE=(a,b,k)=>a+(b-a)*k,kC=k=>k<0?0:k>1?1:k,kEase=k=>{k=kC(k);return k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2};
const kSfx=n=>{try{sfx[n]&&sfx[n]()}catch(_){}};
function kgStart(g){if(KIT_SEL<0||!save.ice[KIT_SEL])return;const o=save.ice[KIT_SEL];
  KG={g,D:KG_DEF[g],o,f:kitFish(o),r:0,sc:[],p:0,dir:1,t:0,state:'play',wait:0,last:performance.now(),
    fx:[],pop:null,shake:0,act:null,
    done:[0,0],up:1,           /* 구이: 면별 익음, 위로 보이는 면 */
    pieces:[],                 /* 튀김: 기름 위 조각 */
    FL:.1,slices:[],cutsX:[]};  /* 회: 남은 살 왼쪽 끝, 접시에 놓인 회 */
  const cv=$('kgCv');cv.width=KW;cv.height=KH;
  $('kgTitle').textContent=`${KG.D.title} · ${KG.f.name}`;$('kgRes').hidden=true;$('kitGame').hidden=false;
  $('kgTrack').style.background=g==='grill'?'':g==='fry'?'linear-gradient(90deg,#7fb3d5,#f6dfa8 50%,#e8873a 75%,#c9402e)':'linear-gradient(90deg,#c9a46a,#e6c995)';
  $('kgL').textContent=KG.D.L;$('kgR').textContent=KG.D.R;kgRound();kSfx('click');
  if(!KG.raf)kgLoop()}
function kgRound(){const g=KG.g,r=KG.r;$('kgRound').textContent=`${KG.D.rn[r]} (${r+1}/${KG.D.rounds})`;$('kgJudge').textContent='';
  if(g==='grill'){const side=r===0?0:1;KG.side=side;KG.p=KG.done[side];KG.spd=.26+r*.05+Math.random()*.05;KG.zone=[.62,.80];KG.core=[.68,.74];$('kgMsg').textContent='생선 색을 잘 보다가 황금빛이 되면 집게로 뒤집어요!';$('kgTap').textContent='🥢 뒤집기!'}
  if(g==='fry'){KG.p=0;KG.spd=.24+r*.05+Math.random()*.04;KG.zone=[.62,.80];KG.core=[.68,.74];KG.cur={born:KG.t,s:-1};$('kgMsg').textContent='튀김 색이 황금빛이 되면 젓가락으로 건져요!';$('kgTap').textContent='🥢 건지기!';KG.state='drop';KG.dropT=0}
  if(g==='sash'){KG.p=0;KG.dir=1;KG.spd=.5+r*.17;const c=Math.min(.88,KG.FL+.15+(Math.random()-.5)*.04);KG.cut=c;KG.zone=[c-.05,c+.05];KG.core=[c-.02,c+.02];$('kgMsg').textContent='칼이 점선에 올 때 당겨 썰어요!';$('kgTap').textContent='🔪 썰기!'}
  const Z=$('kgZone'),C=$('kgCore');Z.style.left=KG.zone[0]*100+'%';Z.style.width=(KG.zone[1]-KG.zone[0])*100+'%';C.style.left=KG.core[0]*100+'%';C.style.width=(KG.core[1]-KG.core[0])*100+'%';
  if(g!=='fry')KG.state='play';
  $('kgTrack').style.display=g==='sash'?'':'none'}
function kgTap(){if(!KG||KG.state!=='play')return;const p=KG.p,[a,b]=KG.zone,[c,d]=KG.core;let s,t;
  if(p>=c&&p<=d){s=100;t='✨ 완벽!'}else if(p>=a&&p<=b){s=70;t='👍 좋아요'}else{const dz=p<a?a-p:p-b;if(dz<(b-a)*.6){s=35;t=KG.g==='grill'?(p<a?'😅 덜 익었어요':'😅 조금 탔어요'):KG.g==='fry'?(p<a?'😅 덜 튀겨졌어요':'😅 조금 탔어요'):'😅 두께가 안 맞아요'}else{s=0;t=KG.g==='grill'?(p<a?'❌ 날것이에요':'❌ 새까맣게 탔어요'):KG.g==='fry'?(p<a?'❌ 하얗고 눅눅해요':'❌ 새까맣게 탔어요'):'❌ 엉망으로 썰렸어요'}}
  kgScore(s,t)}
function kgScore(s,t){KG.sc.push(s);KG.state='wait';KG.wait=KACT;KG.act={t:0,s,p:KG.p};
  const J=$('kgJudge');J.textContent=t;J.style.color=s>=100?'#ffe14a':s>=70?'#7af08a':s>=35?'#ffb36b':'#ff7a6b';
  KG.pop={txt:s>=100?'완벽!':s>=70?'좋아요':s>=35?'아쉬워요':'실패…',col:s>=100?'#ffe14a':s>=70?'#7af08a':s>=35?'#ffb36b':'#ff7a6b',t:0,delay:KG.g==='grill'?.75:KG.g==='fry'?.35:.4};
  try{buzz(s>=100?[20,30,40]:s>=70?25:[60])}catch(_){}
  if(KG.g==='grill'){KG.done[KG.side]=KG.p;kSfx('cast')}
  if(KG.g==='fry'){KG.cur.s=s;KG.cur.d=KG.p;kSfx('cast')}
  if(KG.g==='sash'){const cx=Math.max(KG.FL+.04,Math.min(.92,KG.p));KG.act.cx=cx;KG.act.fl=KG.FL;kSfx('cast')}}
function kgEnd(){const avg=KG.sc.reduce((a,b)=>a+b,0)/KG.sc.length,R=KIT_REC.find(r=>r.g===KG.g),big=KG.o.w>=2?1:0;
  let n,tt;if(avg>=85){n=2+big;tt=`🏅 일품 ${R.name}!`}else if(avg>=50){n=1+big;tt=`😋 맛있는 ${R.name}`}else{n=0;tt=`😢 ${eulN(R.name)} 망쳤어요`}
  save.ice.splice(KIT_SEL,1);KIT_SEL=-1;if(n)save.foods[R.id]=(save.foods[R.id]||0)+n;store();
  KG.state='done';$('kgResT').textContent=tt;
  $('kgResP').innerHTML=n?`점수 <b>${Math.round(avg)}</b>점 · ${R.name} <b>${n}개</b>를 🎒 가방에 넣었어요${big?' (큰 생선이라 +1개)':''}.<br>먹으면 입질 ${FOOD_N}번 동안 <b>${R.fx}</b>`:`점수 <b>${Math.round(avg)}</b>점 · 생선이 아깝지만 다음엔 잘할 수 있어요!`;
  kitFoodCv($('kgResCv'),R.id);$('kgResCv').style.opacity=n?1:.3;$('kgAgain').disabled=!save.ice.length;$('kgRes').hidden=false;kSfx(n?(avg>=85?'perfect':'coin'):'fail');try{renderSide()}catch(_){}}
function kgLoop(){KG.raf=requestAnimationFrame(kgLoop);if($('kitGame').hidden){cancelAnimationFrame(KG.raf);KG.raf=0;return}
  const now=performance.now(),dt=Math.min(.05,(now-KG.last)/1000);KG.last=now;KG.t+=dt;
  if(KG.state==='play'){
    if(KG.g==='grill'){KG.p+=dt*KG.spd*(1+KG.p*.6);KG.done[KG.side]=KG.p;if(KG.p>=1){KG.p=1;kgScore(0,'❌ 새까맣게 탔어요')}}
    else if(KG.g==='fry'){KG.p+=dt*KG.spd*(1+KG.p*.6);if(KG.p>=1){KG.p=1;kgScore(0,'❌ 새까맣게 탔어요')}}
    else{KG.p+=dt*KG.spd*KG.dir;if(KG.p>1){KG.p=1;KG.dir=-1}if(KG.p<0){KG.p=0;KG.dir=1}}}
  else if(KG.state==='drop'){KG.dropT+=dt;if(KG.dropT>=.7)KG.state='play'}
  else if(KG.state==='wait'){KG.wait-=dt;KG.act.t+=dt;
    if(KG.g==='sash'&&KG.act.t>=.45&&!KG.act.cutDone){KG.act.cutDone=1;KG.slices.push({w:KG.act.cx-KG.act.fl,s:KG.act.s,i:KG.slices.length,born:KG.t});KG.FL=KG.act.cx}
    if(KG.wait<=0){if(KG.g==='fry'&&KG.cur&&KG.cur.s>=0)KG.pieces.push({s:KG.cur.s,d:KG.cur.d});KG.r++;if(KG.r>=KG.D.rounds)kgEnd();else kgRound()}}
  if(KG.pop)KG.pop.t+=dt;if(KG.shake>0)KG.shake-=dt;
  KG.fx=KG.fx.filter(q=>(q.life-=dt)>0);for(const q of KG.fx){q.x+=q.vx*dt;q.y+=q.vy*dt;q.vy+=(q.g||0)*dt}
  $('kgMark').style.left=KG.p*100+'%';kgPaint()}
function kFx(n,o){for(let i=0;i<n;i++)KG.fx.push(Object.assign({x:0,y:0,vx:0,vy:0,life:.6,max:.6,col:'#fff',s:2,g:0},typeof o==='function'?o(i):o))}

/* --- 그림 도구 --- */
let kTintCv=null;
const K_STOPS=[[0,240,225,205,0],[.35,236,214,178,.55],[.55,216,166,96,.72],[.71,198,128,38,.84],[.85,110,58,18,.92],[1,24,14,8,.96]];
function kCookCol(d){d=Math.max(0,Math.min(1,d));let i=0;while(i<K_STOPS.length-2&&d>K_STOPS[i+1][0])i++;const A=K_STOPS[i],B=K_STOPS[i+1],k=(d-A[0])/(B[0]-A[0]);return[1,2,3,4].map(j=>A[j]+(B[j]-A[j])*k)}
function kBatter(d){const q=kCookCol(d);return`rgb(${kE(243,q[0],q[3])|0},${kE(226,q[1],q[3])|0},${kE(176,q[2],q[3])|0})`}
function kSwatch(c,R,x,y,lbl,col){R('#0b1a2c',x,y,84,22);R('#fff8e6',x+1,y+1,82,20);const g=kCookCol(.71);c.fillStyle=col||`rgb(${g[0]|0},${g[1]|0},${g[2]|0})`;c.fillRect(x+3,y+3,16,16);R('#0b1a2c',x+3,y+3,16,1);c.font='9px Jua, sans-serif';c.fillStyle='#1b1f2b';c.textAlign='left';c.textBaseline='middle';c.fillText(lbl,x+22,y+12)}
function kFishTint(sp,d,marks){if(!kTintCv)kTintCv=document.createElement('canvas');const o=kTintCv;o.width=sp.width;o.height=sp.height;const x=o.getContext('2d');x.imageSmoothingEnabled=false;x.clearRect(0,0,o.width,o.height);x.drawImage(sp,0,0);x.globalCompositeOperation='source-atop';
  const q=kCookCol(d),col=`rgba(${q[0]|0},${q[1]|0},${q[2]|0},${q[3]})`;
  x.fillStyle=col;x.fillRect(0,0,o.width,o.height);
  if(marks&&d>.35){x.fillStyle=`rgba(50,24,8,${Math.min(.85,(d-.35)*1.6)})`;for(let i=0;i<6;i++){const bx=Math.round(o.width*.14+i*o.width*.13);for(let yy=0;yy<o.height;yy++)x.fillRect(bx+Math.round(yy*.35),yy,2,1)}}
  if(d>.6&&d<.9){x.fillStyle='rgba(255,230,150,.35)';x.fillRect(Math.round(o.width*.3),1,Math.round(o.width*.4),1)}
  x.globalCompositeOperation='source-over';return o}
function kTongs(c,x,y,ang,open){c.save();c.translate(x,y);c.rotate(ang);c.lineCap='round';
  const sp=open?.22:.05;for(const sg of[-1,1]){c.save();c.rotate(sg*sp);c.strokeStyle='#5d6670';c.lineWidth=4;c.beginPath();c.moveTo(0,0);c.lineTo(-62,0);c.stroke();c.strokeStyle='#c9d1d8';c.lineWidth=2;c.beginPath();c.moveTo(-2,-1);c.lineTo(-60,-1);c.stroke();
    c.strokeStyle='#b8322a';c.lineWidth=5;c.beginPath();c.moveTo(-6,0);c.lineTo(-24,0);c.stroke();
    c.fillStyle='#7d878e';c.fillRect(-2,-3,5,6);c.fillRect(-1,sg*2-2,4,3);c.restore()}
  c.fillStyle='#3d444b';c.beginPath();c.arc(-62,0,4,0,7);c.fill();c.restore()}
function kChop(c,x,y,ang){c.save();c.translate(x,y);c.rotate(ang);c.lineCap='round';for(const o of[-2,2]){c.strokeStyle='#8a5a2e';c.lineWidth=3;c.beginPath();c.moveTo(0,o);c.lineTo(70,o*2.4);c.stroke();c.strokeStyle='#c8955a';c.lineWidth=1;c.beginPath();c.moveTo(2,o-1);c.lineTo(70,o*2.4-1);c.stroke()}c.restore()}
function kKnife(c,x,y,ang){c.save();c.translate(x,y);c.rotate(ang);
  c.fillStyle='#2b2016';c.fillRect(-46,-4,30,8);c.fillStyle='#4a3826';c.fillRect(-46,-4,30,2);c.fillStyle='#c9a46a';c.fillRect(-18,-5,4,10);
  c.fillStyle='#b9c4cc';c.beginPath();c.moveTo(-14,-5);c.lineTo(74,-3);c.lineTo(84,3);c.lineTo(-14,5);c.closePath();c.fill();
  c.fillStyle='#eef4f8';c.fillRect(-12,2,90,2);c.fillStyle='#8c98a1';c.fillRect(-12,-5,84,1);c.restore()}
function kPop(c){const P=KG.pop;if(!P)return;const t=P.t-P.delay;if(t<0||t>1.1)return;const k=Math.min(1,t/.18),sc=t<.18?.4+k*.8:1.2-Math.min(.2,(t-.18)*.6);
  c.save();c.globalAlpha=t>.8?Math.max(0,1-(t-.8)/.3):1;c.translate(KW/2,30-t*8);c.scale(sc,sc);c.font='bold 20px Jua, sans-serif';c.textAlign='center';c.textBaseline='middle';c.lineWidth=5;c.strokeStyle='#0b1a2c';c.strokeText(P.txt,0,0);c.fillStyle=P.col;c.fillText(P.txt,0,0);c.restore();
  if(!P.burst&&t>=0){P.burst=1;if(KG.act&&KG.act.s>=100){KG.shake=.2;kFx(14,i=>({x:KW/2,y:30,vx:Math.cos(i/14*6.28)*70,vy:Math.sin(i/14*6.28)*70,life:.5,max:.5,col:i%2?'#ffe14a':'#fff',s:2}));kSfx('perfect')}else if(KG.act&&KG.act.s>=70)kSfx('coin');else kSfx('fail')}}
function kParts(c){for(const q of KG.fx){c.globalAlpha=Math.max(0,Math.min(1,q.life/q.max));c.fillStyle=q.col;c.fillRect(Math.round(q.x),Math.round(q.y),q.s,q.s)}c.globalAlpha=1}

function kgPaint(){const cv=$('kgCv'),c=cv.getContext('2d'),t=KG.t;c.imageSmoothingEnabled=false;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.clearRect(0,0,KW,KH);c.fillStyle='#1d2a36';c.fillRect(0,0,KW,KH);c.save();
  if(KG.shake>0)c.translate(Math.round((Math.random()-.5)*4),Math.round((Math.random()-.5)*4));
  const R=(col,x,y,w,h)=>{c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))};
  if(KG.g==='grill')kPaintGrill(c,R,t);if(KG.g==='fry')kPaintFry(c,R,t);if(KG.g==='sash')kPaintSash(c,R,t);
  kParts(c);kPop(c);c.restore()}

/* 생선구이: 숯불 + 석쇠 + 집게로 뒤집기 */
function kPaintGrill(c,R,t){
  for(let y=0;y<70;y+=10)for(let x=0;x<KW;x+=16)R(((x/16+y/10)%2)?'#cfd6d6':'#c3cbcb',x+(y/10%2)*8-8,y,15,9);R('#9aa4a4',0,68,KW,3);
  R('#5a2e1e',14,84,212,76);for(let y=86;y<160;y+=8)for(let x=14+(y/8%2)*10;x<226;x+=20)R('#6e3a26',x,y,18,6);
  R('#1c1410',26,96,188,26);
  for(let i=0;i<24;i++){const fl=(Math.sin(t*(5+i%5)+i*1.9)+1)/2,hx=30+i*7.6;R(fl>.65?'#ffd25a':fl>.3?'#f2783a':'#a8321e',hx,106+((i*7)%9),6,5);if(fl>.8)R('#fff2b0',hx+2,107+((i*7)%9),2,2)}
  if(Math.random()<.35)kFx(1,{x:40+Math.random()*160,y:104,vx:(Math.random()-.5)*10,vy:-30-Math.random()*30,life:.9,max:.9,col:Math.random()<.5?'#ffb347':'#ffe08a',s:1});
  R('#3d444b',20,86,200,3);for(let i=0;i<13;i++)R('#7d878e',24+i*15.5,82,3,14);R('#a7b0b8',20,84,200,2);
  const A=KG.act&&KG.state==='wait'?KG.act.t/KACT:-1;
  const cx=120,cy=74;let fy=cy,sy=1,face=KG.up===1?(KG.side===0?1:0):0,txo=200,tyo=36,tang=-.35,open=true;
  /* 위로 보이는 면: 아랫면(side)이 익는 동안 위는 반대쪽 면 */
  let topSide=KG.side;
  if(A>=0){const k=A;
    if(k<.2){const e=kEase(k/.2);txo=kE(200,cx+38,e);tyo=kE(36,cy-2,e);tang=kE(-.35,-.05,e)}
    else if(k<.3){txo=cx+38;tyo=cy-2;tang=-.05;open=false}
    else if(k<.75){const e=kEase((k-.3)/.45);fy=cy-Math.sin(e*Math.PI)*34;sy=Math.cos(e*Math.PI);txo=cx+38;tyo=fy-2;tang=-.05-Math.sin(e*Math.PI)*.25;open=false;if(e>.5)topSide=1-KG.side}
    else if(k<.85){topSide=1-KG.side;txo=cx+38;tyo=cy-2;open=true;if(!KG.act.landed){KG.act.landed=1;kFx(16,i=>({x:cx-40+Math.random()*80,y:cy+4,vx:(Math.random()-.5)*40,vy:-20-Math.random()*40,life:.7,max:.7,col:'#e8eef0',s:2,g:-10}));kSfx('plop')}}
    else{topSide=1-KG.side;const e=kEase((k-.85)/.15);txo=kE(cx+38,200,e);tyo=kE(cy-2,36,e);tang=kE(-.05,-.35,e)}}
  else if(KG.state==='done'||(KG.state==='play'&&KG.r>0)){}
  /* 연기 */
  const dn=KG.done[KG.side];if(dn>.45&&Math.random()<(dn-.4)*1.4)kFx(1,{x:cx-30+Math.random()*60,y:cy-6,vx:(Math.random()-.5)*6,vy:-14-Math.random()*10,life:1.4,max:1.4,col:dn>.86?'#4a4a4a':'#dfe4e6',s:3});
  if(dn>.3&&Math.random()<.25)kFx(1,{x:cx-34+Math.random()*68,y:cy+6,vx:0,vy:40,life:.25,max:.25,col:'#f2d36a',s:1});
  const sp=fishSprite(KG.f,112),im=kFishTint(sp,KG.done[topSide],KG.done[topSide]>.35&&(topSide===0?KG.r>0||KG.state!=='play':true)&&KG.done[topSide]>0);
  R('rgba(0,0,0,.25)',cx-sp.width/2+6,cy+6,sp.width-12,4);
  c.save();c.translate(cx,fy);c.scale(1,sy===0?.02:sy);c.drawImage(im,-Math.round(sp.width/2),-Math.round(sp.height/2));c.restore();
  if(KG.state==='play'&&Math.sin(t*30)>0&&dn>.2){R('#fff6',cx-40+Math.random()*80,cy+sp.height/2-2,1,1)}
  kTongs(c,txo,tyo,tang,open);
  kSwatch(c,R,6,6,'이 색이 되면!');
}
/* 생선튀김: 젓가락으로 넣고, 황금빛이 되면 건지기 */
function kPaintFry(c,R,t){const P=KG.p;
  R('#2c3640',0,0,KW,KH);for(let x=0;x<KW;x+=20)R('#33404b',x,0,1,90);R('#4a3626',0,120,KW,40);R('#5b4330',0,120,KW,3);
  /* 건져 둔 튀김 망 */
  R('#7d878e',150,40,84,3);for(let i=0;i<8;i++)R('#9aa4ab',152+i*10,34,1,9);R('#c3cbd1',150,34,84,1);
  KG.pieces.forEach((p,i)=>{const q=kCookCol(p.d),cc=`rgb(${kE(243,q[0],q[3])|0},${kE(226,q[1],q[3])|0},${kE(176,q[2],q[3])|0})`;R(cc,154+i*26,30,22,9);R('#fff3',156+i*26,31,8,2);for(let j=0;j<5;j++)R('rgba(60,30,10,.3)',156+i*26+j*4,34+(j%2),2,1)});
  /* 솥 */
  R('#1e2226',30,76,180,70);R('#3a4148',26,72,188,8);R('#6a737b',26,72,188,2);R('#2a2f34',30,140,180,6);
  const oy=84;R('#8f6418',34,oy,172,50);R('#b8862a',34,oy,172,3);
  for(let i=0;i<8;i++)R('rgba(255,230,140,.25)',40+((i*31+t*20)%160),oy+3+(i*7)%40,10,1);
  const inOil=KG.state==='play'||(KG.state==='wait'&&KG.act&&KG.act.t<.3);
  const rate=inOil?.9:.25;if(Math.random()<rate)kFx(1,{x:inOil?(Math.random()<.5?84+Math.random()*14:142+Math.random()*14):40+Math.random()*160,y:oy+40,vx:(Math.random()-.5)*6,vy:-40-Math.random()*20,life:.8,max:.8,col:'#ffe48a',s:inOil?3:2});
  KG.fx.forEach(q=>{if(q.col==='#ffe48a'&&q.y<oy+2){q.life=0;if(Math.random()<.35)kFx(2,{x:q.x,y:oy,vx:(Math.random()-.5)*30,vy:-30,life:.25,max:.25,col:'#fff0b8',s:1,g:120})}});
  /* 온도계(장식, 175℃ 근처에서 살짝 흔들림) */
  const tp=.58+Math.sin(t*1.3)*.03;R('#e9ecef',214,40,10,96);const th=88*tp;R('#c9402e',217,132-th,4,th);R('#c9402e',215,130,8,8);
  /* 지금 튀기는 조각 */
  const A=KG.act&&KG.state==='wait'?KG.act.t/KACT:-1,cur=KG.cur;let px=120,py=oy+5,hx=120,hy=oy-6,showChop=true,pieceD=KG.p;
  if(KG.state==='drop'){const e=kEase(Math.min(1,KG.dropT/.5));py=kE(34,oy+5,e);hy=py-11;pieceD=0;if(KG.dropT>.5&&!KG.dropSpl){KG.dropSpl=KG.r+1}
    if(KG.dropT>=.5&&KG.dropSpl===KG.r+1){KG.dropSpl=-1;kSfx('splash');kFx(22,i=>({x:120+(Math.random()-.5)*24,y:oy,vx:(Math.random()-.5)*90,vy:-40-Math.random()*70,life:.6,max:.6,col:i%3?'#ffd45a':'#fff2b0',s:2,g:260}))}}
  else if(KG.state==='play'){hx=150+Math.sin(t*1.2)*4;hy=40;showChop=true;py=oy+5+Math.sin(t*3)*1.5}
  else if(A>=0){pieceD=cur.d;const k=A;if(k<.2){const e=kEase(k/.2);hx=kE(150,120,e);hy=kE(40,oy-6,e)}else if(k<.75){const e=kEase((k-.2)/.55);px=kE(120,154+KG.pieces.length*26+11,e);py=kE(oy+5,30,e)-Math.sin(e*Math.PI)*22;hx=px;hy=py-11;
      if(!KG.act.lift){KG.act.lift=1;kFx(14,i=>({x:120+(Math.random()-.5)*20,y:oy,vx:(Math.random()-.5)*50,vy:-30-Math.random()*40,life:.5,max:.5,col:'#ffd45a',s:1,g:200}))}
      if(Math.random()<.5)kFx(1,{x:px+(Math.random()-.5)*16,y:py+6,vx:0,vy:40,life:.3,max:.3,col:'#e0a832',s:1})}
    else{px=-99;hx=kE(154+KG.pieces.length*26+11,150,kEase((k-.75)/.25));hy=kE(19,40,kEase((k-.75)/.25))}}
  else{px=-99;hx=150;hy=40}
  if(px>-50&&KG.r<KG.D.rounds){const q=kCookCol(pieceD),cc=`rgb(${kE(243,q[0],q[3])|0},${kE(226,q[1],q[3])|0},${kE(176,q[2],q[3])|0})`;
    c.save();c.translate(px,py);R('rgba(0,0,0,.25)',-19,1,40,12);R(cc,-20,-6,40,14);R('rgba(255,255,255,.28)',-17,-5,14,2);for(let j=0;j<9;j++)R('rgba(70,35,10,.28)',-17+j*4,-1+(j%3)*2,2,2);c.restore();
    if(KG.state==='play'&&Math.random()<.5)kFx(1,{x:px-20+Math.random()*40,y:py-7,vx:(Math.random()-.5)*8,vy:-16,life:.4,max:.4,col:'#fff7d0',s:1})}
  if(showChop)kChop(c,hx+8,hy+8,-.55);
  kSwatch(c,R,6,6,'이 색이 되면!',kBatter(.71));
}
function kMix(a,b,k){const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));const A=h(a),B=h(b);return'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
/* 회뜨기: 도마 위 살, 칼을 당겨 썰고 접시에 놓기 */
function kFlesh(){const f=KG.f,red=/참치|참다랑어|방어|부시리|연어|삼치|가다랑어/.test(f.name);return red?['#d9544a','#ee8a7e','#f4b2a8']:['#f3d9cc','#fbe8de','#ffffff']}
function kPaintSash(c,R,t){
  R('#33404a',0,0,KW,KH);for(let y=0;y<KH;y+=12)R('#3a4853',0,y,KW,1);
  /* 접시 */
  c.fillStyle='#e9eef0';c.beginPath();c.ellipse(170,30,62,22,0,0,7);c.fill();c.fillStyle='#ffffff';c.beginPath();c.ellipse(170,29,54,17,0,0,7);c.fill();
  for(let i=0;i<22;i++)R('#f6f8f6',132+((i*13)%60),22+((i*7)%14),8,1);
  c.fillStyle='#3b8a3a';c.beginPath();c.ellipse(136,28,10,7,-.5,0,7);c.fill();R('#6fae42',130,27,12,1);
  c.fillStyle='#8fc85a';c.beginPath();c.arc(206,32,4,0,7);c.fill();
  /* 도마 */
  R('#b8874a',10,74,220,80);R('#c9985a',10,74,220,3);for(let i=0;i<9;i++)R('rgba(110,70,30,.25)',10,82+i*8+((i*3)%4),220,1);R('#8e6534',10,151,220,3);
  const X=p=>14+p*212,[F1,F2,F3]=kFlesh(),fy=92,fh=34,FR=.92;
  let FL=KG.FL;const A=KG.act&&KG.state==='wait'?KG.act.t/KACT:-1;
  /* 남은 살 덩어리 */
  const x0=X(FL),x1=X(FR);R(F1,x0,fy,x1-x0,fh);R(F2,x0,fy+6,x1-x0,fh-12);c.save();c.beginPath();c.rect(x0,fy,x1-x0,fh);c.clip();for(let x=x0+3;x<x1+10;x+=7){c.fillStyle=F3;c.globalAlpha=.55;c.beginPath();c.moveTo(x,fy+4);c.lineTo(x+3,fy+4);c.lineTo(x-5,fy+fh-4);c.lineTo(x-8,fy+fh-4);c.fill();c.globalAlpha=1}c.restore();R('rgba(0,0,0,.12)',x0,fy,2,fh);
  R(KG.f.col||'#5f8197',x0,fy-3,x1-x0,4);R(KG.f.belly||'#ddd',x0,fy+fh-1,x1-x0,2);R('rgba(0,0,0,.25)',x0+2,fy+fh+1,x1-x0,3);
  /* 접시 위 회 */
  KG.slices.forEach((s,i)=>{const age=KG.t-s.born,k=kEase(Math.min(1,age/.45)),w=Math.max(6,s.w*212);
    const sx=kE(X(KG.FL)-w/2,140+i*14,k),sy=kE(fy+fh/2,28,k)-Math.sin(k*Math.PI)*30,rot=kE(0,.45,k),sw=Math.max(7,Math.min(16,w*.7));
    c.save();c.translate(sx,sy);c.rotate(rot);R('rgba(0,0,0,.15)',-sw/2+1,-11,sw,24);R(s.s>=35?F1:'#c99a8a',-sw/2,-12,sw,24);R(F2,-sw/2+1,-9,sw-2,16);R(KG.f.col||'#5f8197',-sw/2,-12,sw,2);if(s.s<35){R('#0003',-sw/2,-12,3,24)}c.restore()});
  /* 점선 목표 */
  const A2=A>=0;if(KG.state==='play'||A2){const tx=X(KG.cut);c.fillStyle=A2?'#ffffff55':'#ffffffdd';for(let y=fy-8;y<fy+fh+8;y+=5)c.fillRect(Math.round(tx),y,1,3);if(!A2){R('#ffe14a',tx-2,fy-14,5,3);R('#ffe14a',tx-1,fy-11,3,2)}}
  /* 칼: 위에서 본 사시미 칼, 날이 살을 가로지르고 아래로 당겨 썬다 */
  let kx=X(KG.p),ky=fy-24,lift=1;
  if(A2){const k=A,cx=X(KG.act.cx);kx=cx;
    if(k<.12){lift=1-kEase(k/.12);ky=fy-24}
    else if(k<.45){const e=kEase((k-.12)/.33);lift=0;ky=kE(fy-24,fy-4,e);if(Math.random()<.6)kFx(1,{x:cx,y:fy+Math.random()*fh,vx:(Math.random()-.5)*14,vy:-6,life:.3,max:.3,col:'#ffffff',s:1})}
    else{const e=kEase((k-.45)/.4);lift=e;ky=kE(fy-4,fy-24,e)}}
  else if(KG.state==='play')ky=fy-24+Math.sin(t*5)*1.5;
  R('rgba(0,0,0,.22)',kx+4+lift*6,ky-12+lift*3,3,64);
  kKnife(c,kx,ky-30,Math.PI/2);
  if(A2&&A>=.12&&A<.5){R('rgba(255,255,255,.8)',X(KG.act.cx),fy,1,fh)}
}
$('kgTap').addEventListener('pointerdown',e=>{e.preventDefault();kgTap()});
$('kgCv').addEventListener('pointerdown',e=>{e.preventDefault();kgTap()});
$('kgQuit').addEventListener('click',()=>{if(KG&&KG.state!=='done'&&!confirm0()){return}$('kitGame').hidden=true;kitDraw()});
function confirm0(){if(confirm0.at&&Date.now()-confirm0.at<3000){confirm0.at=0;return true}confirm0.at=Date.now();toast('그만두면 생선은 아이스박스에 그대로 있어요 · 한 번 더 누르면 나가요',2200);return false}
$('kgBack').addEventListener('click',()=>{$('kitGame').hidden=true;kitDraw()});
$('kgAgain').addEventListener('click',()=>{if(!save.ice.length)return;KIT_SEL=0;kgStart(KG.g)});
document.addEventListener('keydown',e=>{if(!$('kitGame').hidden&&(e.code==='Space'||e.key==='Enter')){e.preventDefault();e.stopImmediatePropagation();kgTap()}},true);
/* 주방 버튼 */
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-go="kitchen"]');if(!b)return;e.stopImmediatePropagation();try{sfx.click()}catch(_){}try{$('mTree').hidden=true}catch(_){}openKitchen()},true);

