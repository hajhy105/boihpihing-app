/* ===== 얼음낚시 전용대 · 카드채비 (12/25, 빙어 축제 1/11에 맞춤) ===== */
/* 전용대: 얼음 구멍에서만. [빙어 +1 확률, 입질 대기, 빠른 챔질 시간(초), 구멍이 어는 횟수] */
const ICE_T={0:[0,1,.8,8],1:[.2,.9,1,10],2:[.35,.82,1.15,12],3:[.5,.75,1.3,15]};
function iceTier(){const R=curRod();return R.fx==='ice'?R.tier:0}
function iceV(i){return ICE_T[iceTier()][i]}
function iceHooks(){try{return SPOT().lake&&tkEq('hook').id==='hk_ice'?7:5}catch(e){return 5}}
function iceBonus(){let n=Math.random()<iceV(0)?1:0;if(iceHooks()===7){const r=Math.random();n+=r<.15?2:r<.5?1:0}return n}
{const o=tkWait;tkWait=function(){const m=o.apply(this,arguments);return SPOT().lake?m*iceV(1):m}}
/* 얼음 호수에 가면 전용대로, 나오면 쓰던 대로 바꿔 끼움 */
function iceSwap(){const R=curRod(),lake=SPOT().lake;
  if(lake&&R.fx!=='ice'){if(save.iceNo)return;const own=RODS.filter(r=>r.fx==='ice'&&rodOwn(r)).sort((a,b)=>b.tier-a.tier)[0];if(!own)return;save.rodPrev=save.rod;save.rod=own.id;store();renderSide();setTimeout(()=>toast(`❄️ ${own.name}로 바꿔 끼웠어요`,2200),700)}
  else if(!lake&&R.fx==='ice'){const p=RODS.find(r=>r.id===save.rodPrev&&r.fx!=='ice'&&rodOwn(r))||RODS[0];save.rod=p.id;store();renderSide();setTimeout(()=>toast(`🎣 얼음낚시대는 얼음 구멍에서만 써요 · ${p.name}로 바꿨어요`,2600),300)}
  if(!lake)save.iceNo=0}
{const o=goPoint;goPoint=function(){const r=o.apply(this,arguments);try{if(r)iceSwap()}catch(e){}return r}}
{const o=cast;cast=function(){try{if(!SPOT().lake&&curRod().fx==='ice')iceSwap()}catch(e){}return o.apply(this,arguments)}}
$('shop').addEventListener('click',e=>{const b=e.target.closest('[data-eq]');if(!b)return;const R=RODS.find(r=>r.id===b.dataset.eq);if(R&&R.fx!=='ice'){if(SPOT().lake)save.iceNo=1}else if(R)save.iceNo=0},true);
/* 낚싯대 그림: 짧은 대 + 부채꼴 얼레 */
{const o=drawRodPx;drawRodPx=function(c,a,b,d,R,t,spin,big,flip){if(!R||R.fx!=='ice'||R.skin)return o.apply(this,arguments);const C=ICE_COL[R.tier]||ICE_COL[1];
  const L=Math.hypot(d[0]-a[0],d[1]-a[1])||1,ux=(d[0]-a[0])/L,uy=(d[1]-a[1])/L,s=Math.max(1,Math.round(L/60)),A=[a[0]+ux*L*.2,a[1]+uy*L*.2],n=Math.round(L*.62);
  const P=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),w,h)};
  const hx=A[0],hy=A[1];for(let p=0;p<2;p++)for(let i=-3;i<=3;i++){const an=Math.PI*.62+i*.24,l=11*s;for(let k=2*s;k<l;k++){const x=hx+Math.cos(an)*k,y=hy+Math.sin(an)*k*.9;if(!p)P(x-1,y-1,3,3,'#14202c');else P(x,y,1,1,C.fan)}}
  for(let p=0;p<2;p++)for(let i=0;i<n;i++){const k=i/n,x=A[0]+ux*i,y=A[1]+uy*i,w=k<.24?3*s:k<.7?2*s:s;if(!p)P(x-w/2-1,y-w/2-1,w+2,w+2,'#14202c');else P(x-w/2,y-w/2,w,w,k<.24?C.grip:k>.82?C.tip:C.rod)}
  if(C.band)for(const k of[.26,.5])P(A[0]+ux*n*k-s,A[1]+uy*n*k-s,2*s,2*s+1,C.band)}}
/* 카드채비: 무리 지어 다니는 바닷고기가 한꺼번에 */
const RIG_F=new Set(['gd','jg','yg','gc','cheo','drm','cgr']);let RIG_N=1;
function rigOn(){try{const h=tkHookNow();return !!(h&&h.id==='hk_card'&&!SPOT().lake&&!SPOT().fresh)}catch(e){return false}}
function rigRoll(){const r=Math.random();return r<.42?1:r<.74?2:r<.92?3:4}
{const o=startFight;startFight=function(){RIG_N=1;const r=o.apply(this,arguments);try{if(rigOn()&&fish&&RIG_F.has(fish.id)&&!fish.boss){RIG_N=rigRoll();if(RIG_N>1){P.up*=1-.07*(RIG_N-1);toast(`🎏 우두두! ${RIG_N}마리가 한꺼번에 물었어요`,1700);buzz([30,30,30,30,60])}}}catch(e){}return r}}
{const o=finish;finish=function(ok){const f=fish,n=RIG_N,w0=fw,c0=save.coins,p0=save.pts,rel0=save.released||0;RIG_N=1;const r=o.apply(this,arguments);
  if(!ok||n<2||!f||!RIG_F.has(f.id)||(save.released||0)>rel0||STOLE&&save.log[0]&&save.log[0].k==='stolen')return r;
  try{const c1=Math.max(0,save.coins-c0),p1=Math.max(0,save.pts-p0),ws=[];let coin=0,pts=0;
    for(let i=1;i<n;i++){const w=+Math.min(f.max,Math.max(f.min,w0*(.65+Math.random()*.5))).toFixed(2);ws.push(w);coin+=Math.round(c1*.7*Math.min(1.1,w/w0));pts+=Math.round(p1*.5)}
    save.coins+=coin;save.pts+=pts;const d=save.dex[f.id];if(d){d.n+=n-1;const b=Math.max(...ws);if(b>d.best)d.best=b}
    try{rkAdd(pts,f,Math.max(...ws))}catch(e){}
    setTimeout(()=>{for(const w of ws)try{questEvent('catch',f,w)}catch(e){}},1100);store();
    const box=$('res'),h=box.querySelector('h3');if(h){h.textContent=`${f.name} ${n}마리 줄줄이!`;const st0=box.querySelector('.stat')||h,row=document.createElement('div');row.className='rigRow';row.innerHTML=ws.map(()=>'<canvas></canvas>').join('');
      const tx=document.createElement('p');tx.className='rigTx';tx.textContent=`🎏 ${n-1}마리 더! +${coin.toLocaleString('ko-KR')}코인 · +${pts}점`;st0.after(row,tx);row.querySelectorAll('canvas').forEach(cv=>fishCanvas(cv,f,false,92,42))}
    renderSide()}catch(e){console.error('rig',e)}return r}}
/* 카드채비 아이콘 */
{const o=tkPix;tkPix=function(cv,g,it){if(g!=='hook'||(it.id!=='hk_card'&&it.id!=='hk_ice'))return o.apply(this,arguments);const x=cv.getContext('2d'),u=cv.width/24;x.imageSmoothingEnabled=false;x.clearRect(0,0,cv.width,cv.height);
  const R=(c,a,b,w,h)=>{x.fillStyle=c;x.fillRect(Math.round(a*u),Math.round(b*u),Math.ceil(w*u),Math.ceil(h*u))},O='#1b2230',ice=it.id==='hk_ice',col=ice?['#7fd0f0','#ff8fb0','#ffd23f']:['#ff5a4a','#4ac07a','#ffd23f'];
  R(O,3,1,18,22);R(ice?'#dff2fb':'#fff3d8',4,2,16,20);R(ice?'#4a9ad0':'#e8703a',4,2,16,3);R('#6a7688',8,5,1,16);
  const n=ice?5:4,gap=ice?3:4;for(let i=0;i<n;i++){const y=7+i*gap;R('#9aa4b4',9,y,5,1);R(col[i%3],11,y-(ice?0:1),2,ice?1:2);R(O,14,y,1,2);R(O,15,y+1,1,1)}R('#5a6270',7,20,3,2)}}
/* 빙어 카드채비는 어떤 낚싯대를 들고 있어도 얼음낚시대에 끼워 둔다 */
{const o=tkSet;tkSet=function(g,it){if(it&&it.id==='hk_ice'&&curRod().fx!=='ice'){if(!save.tk.by)save.tk.by={};save.tk.by['ice:hook']=it.id;setTimeout(()=>toast('❄️ 얼음낚시대에 끼워 뒀어요. 얼음낚시터에서 바로 쓸 수 있어요',2400),30);return}return o.apply(this,arguments)}}
