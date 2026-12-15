/* ====================== 시즌2: 지역 채널 (Realtime Database REST) ======================
   cs/{지역}/{포인트}/{번호}/{자리0~7} = {uid,t}      자리표(정원 8명) — 채널 목록은 이것만 읽음
   ch/{지역}/{포인트}/{번호}/m/{uid}  = 내 상태      ch/.../ev/{push} = 조과(희귀 이상) */
const CH_MAX=8,CH_ALIVE=60e3;
var CH={key:null,r:null,p:null,n:0,seat:-1,es:null,esT:0,tree:{},joinT:0,lastPush:0,lastSt:'',seen:{},busy:false,beatT:0,skew:0};
const chOn=()=>!!(CH.key&&CH.seat>=0);
const chPath=()=>`${CH.r}/${CH.p}/${CH.n}`;
function chMembers(){const m=(CH.tree&&CH.tree.m)||{},now=Date.now()+(CH.skew||0),me=RK.auth&&RK.auth.uid,out=[];
  for(const[uid,v]of Object.entries(m)){if(!v||typeof v!=='object'||uid===me)continue;if(v.t&&now-v.t>45e3)continue;out.push({uid,...v})}
  out.sort((a,b)=>(a.seat||0)-(b.seat||0));return out}
function chCount(){return chMembers().length+(chOn()?1:0)}
async function chJoin(){const P=POINT();if(!P||ROOM.code||CH.busy)return;const key=P.r+'/'+P.id;if(CH.key===key&&CH.seat>=0)return;
  CH.busy=true;try{await chLeave(true);const a=await fbAuth();
    const all=(await rt(`cs/${P.r}/${P.id}`))||{},now=Date.now();
    // 채널별 살아 있는 인원 세기
    const list=[];for(const[n,seats]of Object.entries(all)){if(!seats||typeof seats!=='object')continue;let alive=0,mine=-1;
      for(const[i,s]of Object.entries(seats)){if(!s)continue;if(s.uid===a.uid){mine=+i;continue}if(s.t&&now-s.t<CH_ALIVE)alive++}list.push({n:+n,alive,mine,seats})}
    list.sort((x,y)=>y.alive-x.alive||x.n-y.n);
    // 사람이 가장 많고 자리가 남은 채널 → 없으면 새 채널
    let pick=list.find(c=>c.alive<CH_MAX);if(!pick){let n=1;while(list.some(c=>c.n===n))n++;pick={n,alive:0,mine:-1,seats:{}}}
    const order=[];if(pick.mine>=0)order.push(pick.mine);for(let i=0;i<CH_MAX;i++){const s=pick.seats[i];if(!s||s.uid===a.uid||!s.t||now-s.t>=CH_ALIVE)if(!order.includes(i))order.push(i)}
    let got=-1;for(const i of order){try{await rt(`cs/${P.r}/${P.id}/${pick.n}/${i}`,'PUT',{uid:a.uid,t:TS});got=i;break}catch(e){}}
    if(got<0)throw new Error('seat');
    CH.key=key;CH.r=P.r;CH.p=P.id;CH.n=pick.n;CH.seat=got;CH.tree={};CH.seen={};CH.joinT=Date.now();CH.lastSt='';
    await rt(`ch/${chPath()}/m/${a.uid}`,'PUT',chBody());
    chOpen();renderSpot();toast(`👥 ${regionName(P.r)} · ${P.name} ${pick.n}채널에 들어왔어요`,2200)}
  catch(e){CH.key=null;CH.seat=-1}finally{CH.busy=false}}
function chBody(){const R=rod();return{nick:save.nick||'낚시꾼',look:save.look||'basic',pk:petActive()?save.pet:'',rod:R.base?R.base.id:R.id,lv:R.lv||0,seat:CH.seat,st,t:TS}}
async function chLeave(silent){if(!CH.key)return;const path=chPath(),seat=CH.seat,a=RK.auth;chClose();CH.key=null;CH.seat=-1;CH.tree={};
  if(a){rt(`ch/${path}/m/${a.uid}`,'DELETE').catch(()=>{});rt(`cs/${path}/${seat}`,'DELETE').catch(()=>{})}
  try{renderSpot()}catch(e){}}
function chOpen(){chClose();if(!CH.key)return;const key=CH.key,path=chPath();
  fbAuth().then(a=>{if(CH.key!==key)return;const es=new EventSource(`${RTDB}/ch/${path}.json?auth=${encodeURIComponent(a.tok)}`);CH.es=es;CH.esT=Date.now();
    const h=kind=>e=>{try{const d=JSON.parse(e.data);const segs=d.path.split('/').filter(Boolean);
      if(kind==='put')CH.tree=setPath(CH.tree,segs,d.data)||{};else if(d.data&&typeof d.data==='object')for(const[k,v]of Object.entries(d.data))CH.tree=setPath(CH.tree,[...segs,...k.split('/').filter(Boolean)],v)||{};
      chChanged()}catch(_){}};
    es.addEventListener('put',h('put'));es.addEventListener('patch',h('patch'));
    es.addEventListener('auth_revoked',()=>{if(RK.auth)RK.auth.exp=0;chOpen()});
    es.addEventListener('cancel',()=>{if(RK.auth)RK.auth.exp=0;setTimeout(chOpen,1500)});
  }).catch(()=>setTimeout(chOpen,4000))}
function chClose(){if(CH.es){try{CH.es.close()}catch(e){}CH.es=null}}
function chChanged(){const me=RK.auth&&RK.auth.uid,t=CH.tree||{};
  // 내 서버 시각 차이(시계가 틀린 폰 보정)
  const mine=t.m&&me&&t.m[me];if(mine&&mine.t&&Math.abs(Date.now()-CH.lastPush)<3000)CH.skew=mine.t-CH.lastPush;
  for(const[id,e]of Object.entries(t.ev||{})){if(CH.seen[id]||!e)continue;CH.seen[id]=1;if(!e.t||e.t<CH.joinT-2000||e.uid===me)continue;
    toast(`🎉 ${esc(e.nick||'낚시꾼')}님이 ${esc(e.f||'물고기')} ${(+e.kg||0).toFixed(1)}kg!`,2600)}
  try{renderSpot()}catch(e){}}
function chPush(force){if(!chOn()||!RK.auth)return;const now=Date.now(),changed=st!==CH.lastSt;
  const gap=st==='fight'?900:4000;if(!force&&!changed&&now-CH.lastPush<gap)return;if(!force&&now-CH.lastPush<300)return;
  CH.lastPush=now;CH.lastSt=st;rt(`ch/${chPath()}/m/${RK.auth.uid}`,'PATCH',chBody()).catch(()=>{})}
function chBeat(){if(!chOn()||!RK.auth)return;rt(`cs/${chPath()}/${CH.seat}`,'PUT',{uid:RK.auth.uid,t:TS}).catch(()=>{CH.key=null;CH.seat=-1;chClose();setTimeout(chSync,1000)});chPush(true)}
const chRare=f=>f&&(f.boss||f.rar<=3.6);
function chCatch(f,w){if(!chOn()||!RK.auth||!chRare(f))return;rt(`ch/${chPath()}/ev`,'POST',{uid:RK.auth.uid,nick:save.nick||'낚시꾼',f:f.name,fid:f.id,kg:+(+w).toFixed(2),t:TS}).catch(()=>{});chPush(true)}
// 지금 있어야 할 채널과 맞추기 (포인트를 바꾸면 옮기고, 메뉴·같이 낚시 방이면 나감)
function chSync(){const P=POINT(),inGame=$('menu')&&$('menu').hidden;
  if(!P||!inGame||ROOM.code||!navigator.onLine){if(CH.key)chLeave(true);return}
  if(CH.key!==P.r+'/'+P.id||CH.seat<0)chJoin()}
setInterval(()=>{chSync();if(chOn()){if(Date.now()-CH.beatT>20e3){CH.beatT=Date.now();chBeat()}else chPush(false);if(Date.now()-CH.esT>45*60e3)chOpen()}},1500);
addEventListener('pagehide',()=>{if(!CH.key||!RK.auth)return;const q=`?auth=${encodeURIComponent(RK.auth.tok)}`;
  try{fetch(`${RTDB}/cs/${chPath()}/${CH.seat}.json${q}`,{method:'DELETE',keepalive:true});fetch(`${RTDB}/ch/${chPath()}/m/${RK.auth.uid}.json${q}`,{method:'DELETE',keepalive:true})}catch(e){}});
{const rp=roomPush;roomPush=function(){try{chPush(false)}catch(e){}return rp.apply(this,arguments)}}
{const rc=roomCatch;roomCatch=function(f,w){try{chCatch(f,w)}catch(e){}return rc.apply(this,arguments)}}
/* 채널 사람들 그리기: 나는 앞줄 왼쪽(시즌1 자리), 나머지 7명은 앞줄 3 + 뒷줄 4 */
const CH_SLOTS=[[.40,0],[.64,0],[.88,0],[.28,1],[.52,1],[.76,1],[.04,1]];
function drawChannelPeople(c,w,h){if(!chOn())return;const ms=chMembers();if(!ms.length)return;const G=angGeo(w,h),k=G.k;
  const order=ms.slice(0,7);
  // 뒷줄 먼저(멀리), 그다음 앞줄
  const placed=order.map((m,i)=>({m,s:CH_SLOTS[i]})).sort((a,b)=>b.s[1]-a.s[1]);
  for(const{m,s}of placed){const back=s[1]===1,x=Math.round(w*s[0]),y=G.y0-(back?Math.round(10*k):0),im=angSpr((m.look||'basic')+'n');
    const sh=back?.85:1,W=Math.round(30*k*sh),H=Math.round(36*k*sh),yy=y+Math.round(36*k-H);
    // 낚시대·줄·찌
    const hx=x+Math.round(W*.75),hy=yy+Math.round(H*.55),tx=hx+Math.round(10*k),ty=hy-Math.round(22*k);
    const bx=x+Math.round(w*.06),by=Math.round(h*(.56+((m.seat||0)%4)*.035)+(back?-h*.03:0));
    if(m.st==='wait'||m.st==='bite'||m.st==='fight'){pline(c,tx,ty,bx,by,'rgba(255,255,255,.55)');px(c,bx-1,by-2,3,2,PAL.red);px(c,bx-1,by,3,1,'#fff')}
    pline(c,hx,hy,tx,ty,'#2b2c33');
    c.drawImage(im,x,yy,W,H);
    if(m.pk){try{const pi=angSpr(m.pk);c.drawImage(pi,x-Math.round(15*k*sh),yy+H-Math.round(12*k*sh),Math.round(14*k*sh),Math.round(12*k*sh))}catch(e){}}
    if(m.st==='bite'&&Math.sin(T*10)>-.3){px(c,bx-3,by-15,7,9,'#fff');px(c,bx-3,by-15,7,1,'#1a1420');px(c,bx,by-13,1,4,'#e03030');px(c,bx,by-8,1,1,'#e03030')}
    c.save();c.font=`${Math.max(6,Math.round(5*k))}px Jua,sans-serif`;c.textAlign='center';c.fillStyle='rgba(0,0,0,.55)';const nm=String(m.nick||'').slice(0,8);c.fillText(nm,x+W/2+1,yy-2);c.fillStyle='#fff';c.fillText(nm,x+W/2,yy-3);c.restore()}}
