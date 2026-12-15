p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
rep("function playRegionTravel(from,to,done){const plane=from==='jeju'||to==='jeju';trReg={from,to,mode:plane?'plane':'train'};trDur=plane?4.6:4.2;",
"""/* v11.6 가까운 지역·민물은 자동차, 먼 육지는 고속열차, 제주는 비행기 */
function regKm(a,b){const A=WX_REGIONS.find(r=>r.id===a),B=WX_REGIONS.find(r=>r.id===b);if(!A||!B)return 999;const R=6371,d2r=Math.PI/180,dl=(B.lat-A.lat)*d2r,dn=(B.lon-A.lon)*d2r,x=Math.sin(dl/2)**2+Math.cos(A.lat*d2r)*Math.cos(B.lat*d2r)*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))}
function travelMode(a,b){if(a==='jeju'||b==='jeju')return'plane';const fr=r=>{const R=WX_REGIONS.find(x=>x.id===r);return !!(R&&R.fresh)};if(fr(a)||fr(b))return'car';return regKm(a,b)<170?'car':'train'}
function playRegionTravel(from,to,done){const mode=travelMode(from,to),plane=mode==='plane';trReg={from,to,mode,km:Math.round(regKm(from,to)*1.25)};trDur=plane?4.6:4.2;""")
rep("$('trTxt').textContent=plane?`✈️ 비행기 타고 ${regNm(to)}(으)로 가는 중`:`🚄 고속열차 타고 ${regNm(to)}(으)로 가는 중`;",
    "$('trTxt').textContent=plane?`✈️ 비행기 타고 ${regNm(to)}(으)로 가는 중`:mode==='car'?`🚗 차 타고 ${regNm(to)}(으)로 가는 중`:`🚄 고속열차 타고 ${regNm(to)}(으)로 가는 중`;")
rep("if(plane){sfx.engine(true);trSnd=.11}else{sfx.step();","if(plane){sfx.engine(true);trSnd=.11}else if(R.mode==='car'){sfx.engine(false);trSnd=.14}else{sfx.step();")
CAR=r"""    if(mode==='car'){drawCarView(c,w,h,t,k,night,face)}
    else if(mode==='train'){"""
rep("    if(mode==='train'){const hz=Math.round(h*.5);sky(hz);",CAR+"const hz=Math.round(h*.5);sky(hz);")
FN=r"""
/* v11.6 자동차 안에서 본 고속도로 (운전석 시점) */
function drawCarView(c,w,h,t,k,night,face){const hz=Math.round(h*.4),db=Math.round(h*.7),vx=Math.round(w/2),sp=t*1.35,O='#14161b';
  const skyC=night?['#0b1030','#111a42','#18245a','#203170']:['#7ec3ee','#95cff1','#acdaf4','#c4e5f7'];const bh=hz/skyC.length;for(let i=0;i<skyC.length;i++)px(c,0,Math.floor(i*bh),w,Math.ceil(bh)+1,skyC[i]);
  if(night)for(let i=0;i<30;i++)px(c,Math.round((i*97.3)%w),Math.round((i*37)%Math.max(1,hz-6)),1,1,'#dfe6ff');
  for(const[sh,col,amp]of[[.02,night?'#1e2a3a':'#9fb7b0',k(22)],[.06,night?'#16222a':'#6f9a7c',k(12)]]){for(let x=0;x<w;x++){const wx=x+t*sh*60*U,y=Math.round(hz-amp*(.5+.35*Math.sin(wx*.011)+.15*Math.sin(wx*.037)));px(c,x,y,1,hz-y+1,col)}}
  px(c,0,hz,w,db-hz,night?'#1c2a20':'#79a861');
  const Y=s0=>hz+(db-hz)*s0*s0,X=(s0,off)=>vx+off*w*.95*s0*s0;
  c.fillStyle=night?'#2a2d34':'#5a5e66';c.beginPath();c.moveTo(vx-k(3),hz);c.lineTo(vx+k(3),hz);c.lineTo(vx+w*.95,db);c.lineTo(vx-w*.95,db);c.closePath();c.fill();
  for(const side of[-1,1]){c.strokeStyle=night?'#8a8f99':'#e8e8e8';c.lineWidth=Math.max(1,k(1));c.beginPath();c.moveTo(vx+side*k(2),hz);c.lineTo(vx+side*w*.8,db);c.stroke();
    c.strokeStyle=night?'#6a7078':'#c4c8ce';c.lineWidth=Math.max(1,k(2));c.beginPath();c.moveTo(vx+side*k(4),hz-k(1));c.lineTo(vx+side*w*1.05,db-k(18));c.stroke()}
  for(let i=0;i<7;i++){const s0=((i/7)+sp)%1;if(s0<.05)continue;const y0=Y(s0),y1=Y(Math.min(1,s0+.05)),wd=Math.max(1,k(1.5)*s0*2.5);c.fillStyle=night?'#e8d77a':'#f4f4f4';c.beginPath();c.moveTo(vx-wd*.5,y0);c.lineTo(vx+wd*.5,y0);c.lineTo(vx+wd,y1);c.lineTo(vx-wd,y1);c.closePath();c.fill()}
  for(let i=0;i<6;i++){const s0=((i/6)+sp*.9+.08)%1;if(s0<.08)continue;const side=i%2?1:-1,xx=X(s0,side*1.12),yy=Y(s0),hh=k(40)*s0*s0*1.6;
    if(i%3===0){px(c,Math.round(xx),Math.round(yy-hh),Math.max(1,Math.round(k(2)*s0)),Math.round(hh),'#6c7178');px(c,Math.round(xx-k(5)*s0*side),Math.round(yy-hh),Math.round(k(6)*s0)+1,Math.max(1,Math.round(k(2)*s0)),night?'#ffe08a':'#9aa0a8')}
    else{c.fillStyle=night?'#12301c':'#3f7a42';c.beginPath();c.moveTo(xx,yy-hh*1.2);c.lineTo(xx+hh*.35,yy-hh*.2);c.lineTo(xx-hh*.35,yy-hh*.2);c.closePath();c.fill();px(c,Math.round(xx-1),Math.round(yy-hh*.2),Math.max(1,Math.round(hh*.06)),Math.round(hh*.2),'#5a3e26')}}
  {const s0=Math.min(1,Math.max(0,(t-.4)/2.6));if(s0>.08&&s0<1){const xx=X(s0,.62),yy=Y(s0),sw=Math.round(w*.42*s0*s0),sh2=Math.round(sw*.45);if(sw>6){px(c,Math.round(xx-k(1)),Math.round(yy-sh2*2.2),Math.max(1,Math.round(k(2)*s0)),Math.round(sh2*2.2),'#6c7178');
    px(c,Math.round(xx-sw*.5)-1,Math.round(yy-sh2*2.6)-1,sw+2,sh2+2,'#f4f6f8');px(c,Math.round(xx-sw*.5),Math.round(yy-sh2*2.6),sw,sh2,'#1f7a4a');
    if(sw>40){c.save();c.fillStyle='#fff';c.font=`${Math.max(8,Math.round(sh2*.36))}px Jua,sans-serif`;c.textAlign='center';c.textBaseline='middle';c.fillText(`${regNm(trReg.to)} ${Math.max(1,Math.round((trReg.km||60)*(1-t/trDur)))}km`,xx,Math.round(yy-sh2*2.6+sh2*.5));c.restore()}}}}
  if(night){c.save();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(vx,db,k(10),vx,db,w*.7);g.addColorStop(0,'rgba(255,240,190,.28)');g.addColorStop(1,'rgba(255,240,190,0)');c.fillStyle=g;c.beginPath();c.moveTo(vx-w*.55,db);c.lineTo(vx-k(6),hz+k(6));c.lineTo(vx+k(6),hz+k(6));c.lineTo(vx+w*.55,db);c.closePath();c.fill();c.restore()}
  // 앞 유리 틀(A필러)·지붕
  c.fillStyle=O;c.beginPath();c.moveTo(0,0);c.lineTo(Math.round(w*.13),0);c.lineTo(Math.round(w*.02),db);c.lineTo(0,db);c.closePath();c.fill();c.beginPath();c.moveTo(w,0);c.lineTo(Math.round(w*.87),0);c.lineTo(Math.round(w*.98),db);c.lineTo(w,db);c.closePath();c.fill();px(c,0,0,w,k(8),O);
  // 룸미러에 비친 내 얼굴
  {const mw=Math.round(w*.3),mh=k(22),mx=Math.round(w/2-mw/2),my=k(14);px(c,Math.round(w/2)-k(1),k(6),k(2),k(9),O);px(c,mx-k(2),my-k(2),mw+k(4),mh+k(4),O);px(c,mx,my,mw,mh,night?'#2a3348':'#a9c4d6');face(Math.round(w/2-k(9)),my+k(2),k(18));px(c,mx,my,mw,k(2),'rgba(255,255,255,.35)')}
  // 계기판·대시보드
  const bob=Math.round(Math.sin(t*22)*.6);c.fillStyle=night?'#1d2026':'#2a2e35';c.beginPath();c.moveTo(0,db+bob);c.quadraticCurveTo(w/2,db-k(10)+bob,w,db+bob);c.lineTo(w,h);c.lineTo(0,h);c.closePath();c.fill();
  px(c,0,Math.round(db-k(2))+bob,w,k(2),night?'#353a44':'#3c414a');
  // 내비게이션
  {const nx=Math.round(w*.56),ny=Math.round(db+k(10))+bob,nw=Math.round(w*.38),nh=Math.round(h*.13);px(c,nx-k(2),ny-k(2),nw+k(4),nh+k(4),O);px(c,nx,ny,nw,nh,night?'#14202c':'#e9efe6');
    c.save();c.beginPath();c.rect(nx,ny,nw,nh);c.clip();c.strokeStyle=night?'#2e4a5c':'#c7d3c2';c.lineWidth=Math.max(1,k(1));for(let i=-2;i<6;i++){const yy=ny+((i*k(14)+t*k(18))%(nh+k(28)));c.beginPath();c.moveTo(nx,yy);c.lineTo(nx+nw,yy-k(10));c.stroke()}
    c.strokeStyle='#2f7ae0';c.lineWidth=Math.max(2,k(3));c.beginPath();c.moveTo(nx+nw*.45,ny+nh);c.quadraticCurveTo(nx+nw*.4,ny+nh*.5,nx+nw*.62,ny);c.stroke();
    c.fillStyle='#ff5a3c';c.beginPath();c.moveTo(nx+nw*.45,ny+nh*.62);c.lineTo(nx+nw*.45-k(4),ny+nh*.62+k(7));c.lineTo(nx+nw*.45+k(4),ny+nh*.62+k(7));c.closePath();c.fill();
    const left=Math.max(1,Math.round((trReg.km||60)*(1-t/trDur))),mins=Math.max(1,Math.round(left/80*60));c.fillStyle=night?'#ffffff':'#1b2230';c.font=`${Math.max(8,k(7))}px Jua,sans-serif`;c.textBaseline='top';
    c.fillText(`📍 ${regNm(trReg.to)}`,nx+k(3),ny+k(3));c.fillText(mins>=60?`${Math.floor(mins/60)}시간 ${mins%60}분`:`${mins}분`,nx+k(3),ny+nh-k(10));c.restore()}
  // 계기판 바늘
  {const gx=Math.round(w*.3),gy=Math.round(db+k(18))+bob,r=k(9);c.fillStyle=O;c.beginPath();c.arc(gx,gy,r+k(1),0,Math.PI*2);c.fill();c.fillStyle=night?'#1a2a3a':'#f4f2e8';c.beginPath();c.arc(gx,gy,r,0,Math.PI*2);c.fill();const a=-Math.PI*.9+Math.PI*.95+Math.sin(t*3)*.05;c.strokeStyle='#e04030';c.lineWidth=Math.max(1,k(1));c.beginPath();c.moveTo(gx,gy);c.lineTo(gx+Math.cos(a)*r*.85,gy+Math.sin(a)*r*.85);c.stroke()}
  // 핸들과 두 손
  {const hx=Math.round(w*.3),hy=Math.round(h*.98)+bob,R=Math.round(w*.24),sw=Math.sin(t*1.3)*.06;c.save();c.translate(hx,hy);c.rotate(sw);c.strokeStyle=O;c.lineWidth=k(9);c.beginPath();c.arc(0,0,R,Math.PI*1.05,Math.PI*1.95);c.stroke();c.strokeStyle=night?'#2c3038':'#3a3f48';c.lineWidth=k(6);c.beginPath();c.arc(0,0,R,Math.PI*1.05,Math.PI*1.95);c.stroke();
    px(c,-k(4),-R,k(8),R,O);for(const a of[Math.PI*1.18,Math.PI*1.82]){const x=Math.cos(a)*R,y=Math.sin(a)*R;c.fillStyle=O;c.fillRect(x-k(6),y-k(5),k(12),k(10));c.fillStyle='#f2c49a';c.fillRect(x-k(5),y-k(4),k(10),k(8));c.fillStyle='#e0a87e';c.fillRect(x-k(5),y+k(1),k(10),k(3))}c.restore()}
  // 대시보드 위 작은 물고기 인형 (흔들흔들)
  {const fx=Math.round(w*.48),fy=Math.round(db-k(6))+bob,a=Math.sin(t*6)*.25;c.save();c.translate(fx,fy);c.rotate(a);px(c,-k(5),-k(4),k(10),k(5),'#ff9a3c');px(c,k(5),-k(5),k(3),k(7),'#ff9a3c');px(c,-k(3),-k(3),k(1),k(1),O);c.restore();px(c,fx-k(1),fy,k(2),k(3),'#888')}
}
"""
rep("function drawRegionTravel(c,w,h,t,mode){",FN+"function drawRegionTravel(c,w,h,t,mode){")
open(p,'w').write(s);print('ok')
