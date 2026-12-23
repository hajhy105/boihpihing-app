/* 12/22 🚤 배낚시 새 구도: 배를 비스듬히 내려다보는 화면 (SPOT().boat 일 때만) — 200×390 기준으로 그려서 화면 크기에 맞춰 늘림 */
const BV={W:200,H:390,HZ:112};
function bvQ34(look){const key=look+'q';if(LK_SPR[key])return key;const src=LK_SPR[look+'f']||LK_SPR['basicf'];const rows=src.split('|');
  let ft=rows.findIndex(r=>/E/.test(r)&&/F/.test(r));if(ft<0)ft=9;let fb=ft;for(let y=ft;y<rows.length;y++){if(/[GH]/.test(rows[y]))break;fb=y}
  LK_SPR[key]=rows.map((r,y)=>{if(y<ft||y>fb)return r;const a=r.split(''),L=a.indexOf('A'),R=a.lastIndexOf('A');if(L<0||R<=L+6)return r;const b=a.slice();
    for(let c=L+1;c<R;c++){const sc=c-3;b[c]=c<L+5?'F':(sc>L?a[sc]:'F')}b[L+1]='F';b[L+2]='F';return b.join('')}).join('|');return key}
function bvGeo(big){const S=[-40,350],B=[192,186],ux=B[0]-S[0],uy=B[1]-S[1],L=Math.hypot(ux,uy),nx=(-uy)/L,ny=(ux)/L*.62,W0=big?50:46;
  const A=s=>[S[0]+ux*s,S[1]+uy*s],wid=s=>W0*(s<.74?1:Math.max(.06,1-(s-.74)/.26*.94));
  return{nx,ny,A,wid,Rt:s=>{const a=A(s),w=wid(s);return[a[0]+nx*w,a[1]+ny*w]},Lt:s=>{const a=A(s),w=wid(s);return[a[0]-nx*w,a[1]-ny*w]}}}
const BV_SEATS=[.34,.45,.24,.56,.66,.76];
let BV_ME=null;
function bvDraw(c,w,h,t){const SP=SPOT(),big=SP.boat==='ship';const sx=w/BV.W,sy=h/BV.H;c.save();c.setTransform(1,0,0,1,0,0);c.imageSmoothingEnabled=false;c.scale(sx,sy);
  const R=(col,x,y,ww,hh)=>{c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),Math.max(1,Math.round(ww)),Math.max(1,Math.round(hh)))};
  const poly=(pts,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(const p of pts.slice(1))c.lineTo(p[0],p[1]);c.closePath();c.fill()};
  const NT=Math.max(0,Math.min(1,(TD&&TD.night)||0)),HZ=BV.HZ,W=BV.W,H=BV.H;
  /* 하늘·섬·바다 */
  let g=c.createLinearGradient(0,0,0,HZ);g.addColorStop(0,(PAL.sky&&PAL.sky[0])||'#8fc4ea');g.addColorStop(1,(PAL.sky&&PAL.sky[PAL.sky.length-1])||'#dcefff');c.fillStyle=g;c.fillRect(0,0,W,HZ);
  if(NT<.5)for(const[x,y,ww]of[[20,30,40],[120,18,52],[160,50,30]]){R('rgba(255,255,255,.75)',x+((t*2)%240)-20,y,ww,5)}
  else for(let i=0;i<30;i++)R('rgba(255,255,255,.7)',(i*53)%W,(i*29)%(HZ-20),1,1);
  poly([[0,HZ],[0,92],[14,86],[30,94],[48,90],[62,HZ]],NT>.5?'#1d2c40':'#7d9db3');poly([[130,HZ],[150,94],[166,88],[184,96],[200,92],[200,HZ]],NT>.5?'#22324a':'#86a6ba');poly([[90,HZ],[104,98],[118,HZ]],NT>.5?'#26384f':'#9ab4c6');
  const sea=(SP.sea||PAL.sea||['#4f9fd2','#2a74ad','#1d5f9e']);g=c.createLinearGradient(0,HZ,0,H);g.addColorStop(0,NT>.5?'#2a4a6e':'#8ccbe8');g.addColorStop(.25,sea[0]);g.addColorStop(1,sea[sea.length-1]);c.fillStyle=g;c.fillRect(0,HZ,W,H-HZ);
  R('rgba(255,255,255,.5)',0,HZ,W,1);
  for(let i=0;i<60;i++){const z=i/60,y=HZ+3+Math.pow(z,1.7)*(H-HZ),len=3+z*16,sp=8+z*34,off=(i*37+t*(6+z*20))%sp;for(let x=-sp+off;x<W;x+=sp){c.fillStyle=`rgba(255,255,255,${(.14+z*.2)*(1-NT*.5)})`;c.fillRect(Math.round(x),Math.round(y),Math.round(len),1);c.fillStyle=`rgba(10,50,100,${.10+z*.14})`;c.fillRect(Math.round(x+len*.3),Math.round(y+1+z*2),Math.round(len*.8),1)}}
  const G=bvGeo(big),{nx,ny,A,wid,Rt,Lt}=G,ts=[];for(let s=0;s<=1.0001;s+=.02)ts.push(s);
  const bob=Math.sin(t*1.3)*(big?1:1.8);
  /* 다른 사람·내 찌, 고기 (배 뒤쪽 물 위라 배보다 먼저) */
  const people=bvPeople(G,bob,t);
  for(const P of people)bvLine(c,R,P,t,NT);
  c.save();c.translate(0,bob);
  c.fillStyle='rgba(10,40,80,.25)';c.beginPath();ts.forEach((s,i)=>{const p=Rt(s);i?c.lineTo(p[0]+6,p[1]+36):c.moveTo(p[0]+6,p[1]+36)});[...ts].reverse().forEach(s=>{const p=Lt(s);c.lineTo(p[0],p[1]+22)});c.fill();
  const HH=31;c.fillStyle=NT>.5?'#c9d3dc':'#f4f6f8';c.beginPath();ts.forEach((s,i)=>{const p=Rt(s);i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1])});[...ts].reverse().forEach(s=>{const p=Rt(s),hh=HH*(s<.85?1:1-(s-.85)/.15*.6);c.lineTo(p[0],p[1]+hh)});c.fill();
  for(const[o,col,th]of[[8,'#1f3f7a',3],[13,'#1f3f7a',1],[HH-4,'#b8c3cc',3]]){c.strokeStyle=col;c.lineWidth=th;c.beginPath();ts.forEach((s,i)=>{if(s>.86)return;const p=Rt(s);i?c.lineTo(p[0],p[1]+o):c.moveTo(p[0],p[1]+o)});c.stroke()}c.lineWidth=1;
  ts.forEach(s=>{const p=Rt(s),hh=HH*(s<.85?1:1-(s-.85)/.15*.6);if(Math.sin(s*60+t*3)>.2)R('rgba(255,255,255,.8)',p[0],p[1]+hh-1,3,2)});
  for(const s of[.12,.24,.36,.48,.6,.72]){const p=Rt(s);c.fillStyle='#16181c';c.beginPath();c.ellipse(Math.round(p[0]+2),Math.round(p[1]+15),3,5,0,0,7);c.fill();R('#3a3f46',p[0]+1,p[1]+12,1,3)}
  {const p=Rt(.54);c.fillStyle='#ff7a3c';c.beginPath();c.arc(p[0]+3,p[1]+6,4,0,7);c.fill();c.fillStyle='#f4f6f8';c.beginPath();c.arc(p[0]+3,p[1]+6,2,0,7);c.fill()}
  c.fillStyle=NT>.5?'#556a62':'#7c968b';c.beginPath();ts.forEach((s,i)=>{const p=Rt(s);i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1])});[...ts].reverse().forEach(s=>{const p=Lt(s);c.lineTo(p[0],p[1])});c.fill();
  for(let k=-3;k<=3;k++){c.fillStyle='rgba(40,60,55,.3)';ts.forEach(s=>{const a=A(s),ww=wid(s)*k/3.6;c.fillRect(Math.round(a[0]+nx*ww),Math.round(a[1]+ny*ww),2,1)})}
  ts.forEach(s=>{const p=Lt(s);R('#e9eef2',p[0]-1,p[1]-5,3,6);R('#1f3f7a',p[0]-1,p[1]-2,3,1)});
  const lerp2=(p,q,k)=>[p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k];
  {const a0=A(big?.44:.5),a1=A(big?.72:.7),ww=big?20:16,ofs=-8,q=(a,d)=>[a[0]+nx*(ofs+d),a[1]+ny*(ofs+d)],hg=big?26:20,b1=q(a0,-ww),b2=q(a0,ww),b3=q(a1,ww),b4=q(a1,-ww);
    poly([b2,b3,[b3[0],b3[1]-hg],[b2[0],b2[1]-hg]],'#c9dbe6');poly([b1,b2,[b2[0],b2[1]-hg],[b1[0],b1[1]-hg]],'#a9c3d4');
    for(let i=0;i<3;i++){const p=lerp2(b2,b3,.15+i*.28);R(NT>.5?'#ffe9a0':'#5b86a6',p[0],p[1]-hg+5,6,6);R(NT>.5?'#fff6c8':'#8fb7d3',p[0],p[1]-hg+5,6,2)}
    R('#5b86a6',(b1[0]+b2[0])/2-3,(b1[1]+b2[1])/2-hg+5,7,13);
    poly([[b1[0],b1[1]-hg],[b2[0],b2[1]-hg],[b3[0],b3[1]-hg],[b4[0],b4[1]-hg]],'#eef3f6');
    const top=lerp2([b1[0],b1[1]-hg],[b3[0],b3[1]-hg],.5);R('#d0dae2',top[0]-6,top[1]-4,12,5);R('#fff',top[0]-5,top[1]-6,10,3);R('#cfd8df',top[0]+10,top[1]-24,2,22);R('#cfd8df',top[0]+4,top[1]-18,14,2);R('#2a2f36',top[0]-14,top[1]-6,4,4);
    if(Math.sin(t*3)>0)R('#ff4d4d',top[0]+10,top[1]-26,2,2);
    const nm=lerp2(b1,b2,.5);c.font='bold 7px Jua,sans-serif';const plw=c.measureText(big?'탐험호':'보이흐피힝호').width+4;R('#ff9b5c',nm[0]-19,nm[1]-hg-1,plw,9);c.fillStyle='#7a2a10';c.textBaseline='alphabetic';c.fillText(big?'탐험호':'보이흐피힝호',Math.round(nm[0]-17),Math.round(nm[1]-hg+6))}
  for(const s of[.15,.27,.39,.78,.88]){const p=Lt(s);R('#b9c4cc',p[0]+2,p[1]-16,1,11);R('#3a4048',p[0],p[1]-18,6,3);R(NT>.3?'#fffbe0':'#fff6c8',p[0]+1,p[1]-15,4,2);
    if(NT>.3){c.fillStyle=`rgba(255,245,190,${.18*NT})`;c.beginPath();c.arc(p[0]+3,p[1]-12,14,0,7);c.fill()}}
  ts.forEach(s=>{if(s>.95)return;const p=Rt(s);R('#d7e0e6',p[0],p[1]-8,3,1)});for(let s=.04;s<.95;s+=.08){const p=Rt(s);R('#d7e0e6',p[0],p[1]-8,1,8)}
  c.restore();
  /* 사람들 (앞쪽이 나중) */
  for(const P of people.slice().sort((a,b)=>a.y-b.y))bvPerson(c,R,P,t);
  /* 밤 어둡게 + 집어등 반사 */
  if(NT>0){c.fillStyle=`rgba(8,16,40,${NT*.45})`;c.fillRect(0,0,W,H);}
  c.restore();BV_ME=people.find(P=>P.me)||null;if(BV_ME){BV_ME.sx=sx;BV_ME.sy=sy}
  /* 이름표는 게임 공통 방식(선명한 글씨·겹침 피하기)으로 */
  CH_TAGS={tags:people.map(P=>({cx:(P.x+P.w/2)*sx,y:(P.y+2)*sy,nm:P.nick,col:P.me?'#1b2230':'#fff',bg:P.me?'#ffd36b':null,qc:P.say||undefined})),k:1.45};
  try{drawChTags(c)}catch(e){}}
/* 낚시꾼 목록: 나 + 같은 채널 사람(최대 5) */
function bvPeople(G,bob,t){const out=[];const add=(i,look,hat,state,me,nick,m)=>{const s=BV_SEATS[i]??.3,p=G.Rt(s),sc=1.05-(s-.3)*.5,w=Math.round(20*sc),h=Math.round(24*sc),x=Math.round(p[0]-G.nx*9-w/2),y=Math.round(p[1]+bob-G.ny*9-h+4);
    out.push({i,s,sc,w,h,x,y,look,hat,st:state,me,nick,m,hx:x+w-3,hy:y+Math.round(h*.55)})};
  add(0,LOOKS.some(l=>l.id===save.look)?save.look:'basic',save.hat,st,true,'나',null);
  try{if(chOn()){chMembers().slice(0,5).forEach((m,j)=>add(j+1,m.look||'basic',m.hat,m.st,false,String(m.nick||'').slice(0,8),m))}}catch(e){}
  for(const P of out){const sd=P.i*1.7;let tx=P.hx+Math.round(22*P.sc),ty=P.hy-Math.round(26*P.sc);const S=P.st;
    if(S==='aim'||(S==='cast'&&P.me&&castT<.25)){tx=P.hx-Math.round(6*P.sc);ty=P.hy-Math.round(30*P.sc)}
    if(S==='fight'){tx+=Math.round(Math.sin(t*20+sd)*2);ty+=Math.round(6*P.sc)}
    P.tx=tx;P.ty=ty;
    /* 찌 자리: 멀리 던질수록 위(수평선 쪽)·오른쪽 */
    const dist=P.me?Math.max(6,castM||18):12+P.i*5,rp=G.Rt(P.s);P.base=[rp[0]+G.nx*8,rp[1]+bob+35];let bx=P.base[0]+14+dist*2.1,by=P.base[1]+8+dist*.45;bx=Math.min(BV.W-8,bx);by=Math.min(BV.H-12,by);
    if(P.me&&S==='cast'){const q=Math.min(1,castT/.9);P.fly=q;bx=lerp(tx,bx,q);by=lerp(ty,by,q)-Math.sin(q*Math.PI)*40}
    P.bx=bx;P.by=by+(S==='wait'?Math.sin(t*2.3+sd)*1.2:0)+(S==='bite'&&Math.sin(t*18+sd)>.2?2:0)}
  return out}
function bvLine(c,R,P,t,NT){const S=P.st;if(!(S==='cast'||S==='wait'||S==='bite'||S==='fight'))return;
  let fx=P.bx,fy=P.by;
  if(S==='fight'){const g=P.me?Math.max(0,Math.min(1,(typeof gauge==='number'?gauge:0)/100)):(.5+Math.sin(t*.7+P.i)*.3);const rail=P.base||[P.tx+14,P.ty+44];fx=lerp(P.bx,rail[0],g*.85)+Math.sin(t*(run>0?11:5)+P.i)*(run>0?6:3);fy=lerp(P.by,rail[1],g*.85)+Math.cos(t*7+P.i)*2;
    c.strokeStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(fx,fy+4,14,4,0,0,7);c.stroke();
    try{const f=(P.me&&fish)?fish:FISH[(P.i*7)%FISH.length];const L=Math.min(30,14+((P.me?fw:2)||2)*1.5),sp=fishSprite(f,L);c.save();c.translate(fx,fy+2);c.rotate(Math.sin(t*(run>0?14:6))*.3);c.globalAlpha=.85;c.drawImage(sp,-sp.width/2,-sp.height/2);c.restore()}catch(e){}
    for(let i=0;i<(run>0&&P.me?12:6);i++){const a=i*.9+t*4,r=6+(i%4)*2;R('#fff',fx+Math.cos(a)*r,fy-4-Math.abs(Math.sin(a))*8,2,2)}}
  c.strokeStyle=S==='fight'?'rgba(255,245,235,.9)':'rgba(255,255,255,.6)';c.lineWidth=1;c.beginPath();c.moveTo(P.tx,P.ty);
  if(S==='fight')c.lineTo(fx,fy);else c.quadraticCurveTo((P.tx+fx)/2+6,Math.max(P.ty,fy)+10,fx,fy);c.stroke();
  if(S!=='fight'){if(S==='cast'&&P.fly<1){R('#ff4d4d',fx-1,fy-1,3,3);return}
    c.strokeStyle='rgba(255,255,255,.35)';c.beginPath();c.ellipse(fx+1,fy+3,5,1.5,0,0,7);c.stroke();R('#ff4d4d',fx,fy-3,3,3);R('#fff',fx,fy,3,2);R('#2a2f36',fx+1,fy-5,1,2);
    if(P.me&&(save.chumArmed||(chumUsed&&S!=='idle'))){for(let i=0;i<30;i++){const a=i*2.4+t*.25,rr=(i%9+1)/9*16;R('rgba(150,100,50,.4)',fx+Math.cos(a)*rr*1.4,fy+4+Math.sin(a)*rr*.35,2,1)}}
    try{if(!P.me&&P.m){const A=CH_ANIM[P.m.uid];if(A&&A.qc!=null&&performance.now()/1000-(A.qcAt||0)<4.2){P.say=QC[A.qc][1]}}}catch(e){}}}
const BV_QC=new WeakMap();
/* 입은 옷·모자·안경까지 그려진 앞모습 그림을 받아, 얼굴 부분만 오른쪽으로 3칸 밀어 사선 모습으로 */
function bvQ34Img(base,look){if(!base)return null;let q=BV_QC.get(base);if(q)return q;const rows=(LK_SPR[look+'f']||LK_SPR['basicf']).split('|');
  let ft=rows.findIndex(r=>/E/.test(r)&&/F/.test(r));if(ft<0)ft=9;let fb=ft;for(let y=ft;y<rows.length;y++){if(/[GH]/.test(rows[y]))break;fb=y}
  const cv=document.createElement('canvas');cv.width=base.width;cv.height=base.height;const x=cv.getContext('2d');x.imageSmoothingEnabled=false;x.drawImage(base,0,0);
  const src=x.getImageData(0,0,cv.width,cv.height),dst=x.getImageData(0,0,cv.width,cv.height),W=cv.width,px=(d,c,y)=>(y*W+c)*4;
  const hairAt=(()=>{const r=rows[ft]||'',L=r.indexOf('A');const i=px(src.data,L+1,ft);return[src.data[i],src.data[i+1],src.data[i+2],src.data[i+3]]})();
  for(let y=ft;y<=fb&&y<cv.height;y++){const r=rows[y]||'',L=r.indexOf('A'),Rr=r.lastIndexOf('A');if(L<0||Rr<=L+6)continue;
    for(let c=L+1;c<Rr;c++){const di=px(0,c,y);let si;if(c<L+5){dst.data[di]=hairAt[0];dst.data[di+1]=hairAt[1];dst.data[di+2]=hairAt[2];dst.data[di+3]=255;continue}si=px(0,c-3,y);for(let k=0;k<4;k++)dst.data[di+k]=src.data[si+k]}}
  x.putImageData(dst,0,0);BV_QC.set(base,cv);return cv}
function bvPerson(c,R,P,t){let im=null;try{const fk=P.look+'f';const base=P.me?angSpr(fk):((P.hat&&typeof angSprWith==='function'&&HATS.some(h=>h.id===P.hat))?angSprWith(fk,P.hat):angSprRaw(fk));im=bvQ34Img(base,P.look)}catch(e){}
  const br=Math.round(Math.sin(t*2+P.i)*.5),lean=P.st==='fight'?Math.round(Math.sin(t*13+P.i)*.8)-1:0;
  if(im)c.drawImage(im,P.x+lean,P.y+br,P.w,P.h);
  c.strokeStyle='#1b2230';c.lineWidth=1;c.beginPath();c.moveTo(P.hx+lean,P.hy+br);if(P.st==='fight')c.quadraticCurveTo(P.hx+12,P.hy-18,P.tx,P.ty);else c.lineTo(P.tx,P.ty);c.stroke();R('#ff8a3d',P.tx-1,P.ty-1,2,2);
  let say=null;try{const now=performance.now()/1000;if(P.me&&QC_ME&&now-QC_ME.at<4.2)say=QC[QC_ME.i][1];else if(P.m){const A=CH_ANIM[P.m.uid]||(CH_ANIM[P.m.uid]={});const s2=qcSeen(P.m,A,now);if(s2)say=s2}}catch(e){}
  P.say=say}
{const DF0=drawFrame;drawFrame=function(c,w,h,t,menu){let boat=false;try{boat=!menu&&!menuMode&&SPOT().boat&&!(ROOM&&ROOM.code)}catch(e){}if(!boat)return DF0.apply(this,arguments);
  try{TD=tod();bvDraw(c,w,h,t)}catch(e){console.error('boat view',e);return DF0.apply(this,arguments)}}}
{const R0=render;render=function(){R0.apply(this,arguments);try{if(!BV_ME||!SPOT().boat||(ROOM&&ROOM.code))return;const s=PXS,P=BV_ME,X=x=>x*P.sx*s,Y=y=>y*P.sy*s;
  const pop=$('pop'),dt=$('distTag'),rs=$('resist');
  if(st==='bite'&&pop)pop.style.transform=`translate(${X(P.bx)}px,${Y(P.by-6)}px) translate(-50%,-100%)`;
  if(dt&&!dt.hidden)dt.style.transform=`translate(${X(P.bx)}px,${Math.max(Y(P.by-8),150)}px) translate(-50%,-100%)`;
  if(rs&&!rs.hidden)rs.style.transform=`translate(${X(P.bx)}px,${Y(P.by-14)}px) translate(-50%,-100%)`}catch(e){}}}
window.__bvMe=()=>BV_ME&&{tx:BV_ME.tx,ty:BV_ME.ty,bx:BV_ME.bx,by:BV_ME.by,st:BV_ME.st,fly:BV_ME.fly};
