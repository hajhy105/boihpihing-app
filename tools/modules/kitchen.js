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

/* ---------- 타이밍 게임 ---------- */
let KG=null;
const KG_DEF={
 grill:{title:'생선구이',rounds:2,rn:['앞면','뒷면'],L:'날것',R:'탐'},
 fry:{title:'생선튀김',rounds:3,rn:['첫 조각','둘째 조각','셋째 조각'],L:'140℃',R:'200℃'},
 sash:{title:'회뜨기',rounds:4,rn:['첫 점','둘째 점','셋째 점','넷째 점'],L:'',R:''}};
function kgStart(g){if(KIT_SEL<0||!save.ice[KIT_SEL])return;const o=save.ice[KIT_SEL];
  KG={g,D:KG_DEF[g],o,f:kitFish(o),r:0,sc:[],p:0,dir:1,t:0,state:'play',wait:0,slices:[],pieces:[],cook:[0,0],last:performance.now()};
  $('kgTitle').textContent=`${KG.D.title} · ${KG.f.name}`;$('kgRes').hidden=true;$('kitGame').hidden=false;$('kgTrack').style.background=g==='grill'?'':g==='fry'?'linear-gradient(90deg,#7fb3d5,#f6dfa8 50%,#e8873a 75%,#c9402e)':'linear-gradient(90deg,#e8e0cc,#f3ecdc)';
  $('kgL').textContent=KG.D.L;$('kgR').textContent=KG.D.R;kgRound();try{sfx.click()}catch(_){}
  if(!KG.raf)kgLoop()}
function kgRound(){const g=KG.g,r=KG.r;$('kgRound').textContent=`${KG.D.rn[r]} (${r+1}/${KG.D.rounds})`;$('kgJudge').textContent='';
  if(g==='grill'){KG.p=0;KG.spd=.30+r*.06+Math.random()*.05;KG.zone=[.62,.80];KG.core=[.68,.74];$('kgMsg').textContent='지글지글… 노릇한 초록 칸에서 뒤집어요!';$('kgTap').textContent='뒤집기!'}
  if(g==='fry'){KG.p=Math.random()*.3;KG.dir=1;KG.spd=.55+r*.22;const c=.5+.08*(r%2?1:-1)*0;KG.zone=[.5,.667];KG.core=[.55,.617];$('kgMsg').textContent='온도계 바늘이 170~180℃일 때 넣어요!';$('kgTap').textContent='넣기!'}
  if(g==='sash'){KG.p=0;KG.dir=1;KG.spd=.6+r*.2;const c=.25+Math.random()*.5;KG.cut=c;KG.zone=[c-.06,c+.06];KG.core=[c-.022,c+.022];$('kgMsg').textContent='칼이 점선 위에 올 때 썰어요!';$('kgTap').textContent='썰기!'}
  const Z=$('kgZone'),C=$('kgCore');Z.style.left=KG.zone[0]*100+'%';Z.style.width=(KG.zone[1]-KG.zone[0])*100+'%';C.style.left=KG.core[0]*100+'%';C.style.width=(KG.core[1]-KG.core[0])*100+'%';
  KG.state='play'}
function kgTap(){if(!KG||KG.state!=='play')return;const p=KG.p,[a,b]=KG.zone,[c,d]=KG.core;let s,t;
  if(p>=c&&p<=d){s=100;t='✨ 완벽!'}else if(p>=a&&p<=b){s=70;t='👍 좋아요'}else{const dz=p<a?a-p:p-b;if(dz<(b-a)*.6){s=35;t=KG.g==='grill'?(p<a?'😅 덜 익었어요':'😅 조금 탔어요'):KG.g==='fry'?(p<a?'😅 기름이 미지근해요':'😅 기름이 너무 뜨거워요'):'😅 삐뚤어졌어요'}else{s=0;t=KG.g==='grill'?(p<a?'❌ 날것이에요':'❌ 새까맣게 탔어요'):KG.g==='fry'?(p<a?'❌ 눅눅해요':'❌ 타 버렸어요'):'❌ 엉망으로 썰렸어요'}}
  kgScore(s,t)}
function kgScore(s,t){KG.sc.push(s);KG.state='wait';KG.wait=.9;const J=$('kgJudge');J.textContent=t;J.style.color=s>=100?'#ffe14a':s>=70?'#7af08a':s>=35?'#ffb36b':'#ff7a6b';
  try{buzz(s>=100?[20,30,40]:s>=70?25:[60])}catch(_){}try{s>=70?(sfx.coin&&sfx.coin()):(sfx.click&&sfx.click())}catch(_){}
  if(KG.g==='grill')KG.cook[KG.r]=KG.p;if(KG.g==='fry')KG.pieces.push(s);if(KG.g==='sash')KG.slices.push({x:KG.p,s})}
function kgEnd(){const avg=KG.sc.reduce((a,b)=>a+b,0)/KG.sc.length,R=KIT_REC.find(r=>r.g===KG.g),big=KG.o.w>=2?1:0;
  let n,tt;if(avg>=85){n=2+big;tt=`🏅 일품 ${R.name}!`}else if(avg>=50){n=1+big;tt=`😋 맛있는 ${R.name}`}else{n=0;tt=`😢 ${R.name}를 망쳤어요`}
  save.ice.splice(KIT_SEL,1);KIT_SEL=-1;if(n)save.foods[R.id]=(save.foods[R.id]||0)+n;store();
  KG.state='done';$('kgResT').textContent=tt;
  $('kgResP').innerHTML=n?`점수 <b>${Math.round(avg)}</b>점 · ${R.name} <b>${n}개</b>를 🎒 가방에 넣었어요${big?' (큰 생선이라 +1개)':''}.<br>먹으면 입질 ${FOOD_N}번 동안 <b>${R.fx}</b>`:`점수 <b>${Math.round(avg)}</b>점 · 생선이 아깝지만 다음엔 잘할 수 있어요!`;
  kitFoodCv($('kgResCv'),R.id);$('kgResCv').style.opacity=n?1:.3;$('kgAgain').disabled=!save.ice.length;$('kgRes').hidden=false;try{n?sfx.coin&&sfx.coin():0}catch(_){}try{renderSide()}catch(_){}}
function kgLoop(){KG.raf=requestAnimationFrame(kgLoop);if($('kitGame').hidden){cancelAnimationFrame(KG.raf);KG.raf=0;return}
  const now=performance.now(),dt=Math.min(.05,(now-KG.last)/1000);KG.last=now;KG.t+=dt;
  if(KG.state==='play'){
    if(KG.g==='grill'){KG.p+=dt*KG.spd*(1+KG.p*.6);if(KG.p>=1){KG.p=1;kgScore(0,'❌ 새까맣게 탔어요')}}
    else{KG.p+=dt*KG.spd*KG.dir;if(KG.p>1){KG.p=1;KG.dir=-1}if(KG.p<0){KG.p=0;KG.dir=1}}}
  else if(KG.state==='wait'){KG.wait-=dt;if(KG.wait<=0){KG.r++;if(KG.r>=KG.D.rounds)kgEnd();else kgRound()}}
  $('kgMark').style.left=KG.p*100+'%';kgPaint()}
function kgPaint(){const cv=$('kgCv'),c=cv.getContext('2d'),W=160,H=110,t=KG.t;c.imageSmoothingEnabled=false;
  const R=(col,x,y,w,h)=>{c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))};
  const sp=fishSprite(KG.f,70);
  if(KG.g==='grill'){R('#2a1d16',0,0,W,H);R('#3a2a1e',0,70,W,40);for(let i=0;i<14;i++){const fl=(Math.sin(t*9+i*1.7)+1)/2;R(fl>.5?'#f2a23a':'#c9402e',10+i*10,92-fl*6,7,6+fl*6)}
    R('#555c63',12,74,136,4);for(let i=0;i<9;i++)R('#7d878e',16+i*16,60,3,18);R('#7d878e',12,60,136,3);
    const side=KG.state==='wait'&&KG.r<KG.D.rounds?Math.min(1,(.9-KG.wait)*3):0,cookNow=KG.state==='play'?KG.p:KG.cook[KG.r]||KG.p;
    c.save();const x0=(W-sp.width)/2,y0=58-sp.height;const jump=side>0&&side<1?-Math.sin(side*Math.PI)*16:0;c.translate(0,jump);
    c.drawImage(sp,x0,y0);c.globalCompositeOperation='source-atop';const d=Math.min(1,cookNow);
    const off=document.createElement('canvas');off.width=sp.width;off.height=sp.height;const o=off.getContext('2d');o.drawImage(sp,0,0);o.globalCompositeOperation='source-atop';o.fillStyle=d<.62?`rgba(200,120,60,${d*.5})`:d<.82?`rgba(190,120,40,${.35+(d-.62)})`:`rgba(30,18,10,${Math.min(.92,.5+(d-.8)*2.5)})`;o.fillRect(0,0,off.width,off.height);
    if(d>.5){o.fillStyle=`rgba(60,30,10,${Math.min(.8,(d-.5)*2)})`;for(let i=0;i<4;i++)o.fillRect(Math.round(off.width*.25+i*off.width*.14),0,2,off.height)}
    c.globalCompositeOperation='source-over';c.drawImage(off,x0,y0);c.restore();
    if(cookNow>.55){const k=Math.min(1,(cookNow-.55)*2.2);for(let i=0;i<6;i++){const yy=(t*18+i*9)%40;c.globalAlpha=k*(1-yy/40)*.7;R(cookNow>.85?'#555':'#ddd',W/2-24+i*9+Math.sin(t*2+i)*4,y0-6-yy,4,4)}c.globalAlpha=1}}
  if(KG.g==='fry'){R('#2e3a44',0,0,W,H);R('#20282f',0,84,W,26);R('#555c63',28,46,104,46);R('#7d878e',24,44,112,5);R('#c98a2b',32,52,96,36);
    for(let i=0;i<10;i++){const bx=36+((i*23+t*40)%88),by=56+((i*13)%26);R('#f2c84b',bx,by-(t*12+i)%4,2,2)}
    KG.pieces.forEach((s,i)=>{const col=s>=70?'#e8b030':s>=35?'#d9a07a':s>0?'#f3ecdc':'#3a2a1e';R(col,44+i*26,58+Math.sin(t*4+i)*2,18,10);R(s>=70?'#f6dfa8':'#0002',46+i*26,60+Math.sin(t*4+i)*2,6,3)});
    const tx=146;R('#f3ecdc',tx,8,8,76);R('#c9402e',tx+2,10+72*(1-KG.p),4,72*KG.p);R('#3fbf7f',tx-3,10+72*(1-.667),2,72*.167);R('#c9402e',tx-1,82,10,10);
    if(KG.state==='play'){c.drawImage(fishSprite(KG.f,30),6,12+Math.sin(t*3)*2)}}
  if(KG.g==='sash'){R('#3a4652',0,0,W,H);R('#d9b26a',8,40,144,56);R('#b88a4a',8,90,144,6);
    const fx=(W-sp.width)/2,fy=70-sp.height/2;c.drawImage(sp,fx,fy);
    KG.slices.forEach(s=>{const x=12+s.x*136;c.fillStyle=s.s>=70?'#c9402e':'#8e2a20';c.fillRect(Math.round(x),fy-2,s.s>=100?1:2,sp.height+4)});
    KG.slices.forEach((s,i)=>{R(s.s>=70?'#eab0a8':'#d9a07a',14+i*12,22,10,6);R('#f4efe4',14+i*12,22,10,2)});
    if(KG.state==='play'){const cx=12+KG.cut*136;c.fillStyle='#ffffffcc';for(let y=fy-6;y<fy+sp.height+6;y+=4)c.fillRect(Math.round(cx),y,1,2);
      const kx=12+KG.p*136;R('#c3cbd1',kx-1,fy-28,3,24);R('#f4efe4',kx,fy-28,1,24);R('#3a2a1e',kx-2,fy-38,5,10)}}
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

