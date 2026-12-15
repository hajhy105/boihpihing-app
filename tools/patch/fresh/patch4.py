p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)
# junk text in fresh water
rep("<p class=\"stat\">${fw.toFixed(2)}kg · 바다 청소</p><p>${f.msg}","<p class=\"stat\">${fw.toFixed(2)}kg · ${SPOT().fresh?'물가':'바다'} 청소</p><p>${SPOT().fresh?f.msg.replace(/바다거북이/g,'물고기들이').replace(/바다/g,'물'):f.msg}")

# ---------- I. water tabs + region chips ----------
rep("  const chips=`<div class=\"regChips\">${WX_REGIONS.map(r=>`<button type=\"button\" class=\"regChip${r.id===reg?' on':''}\" data-region=\"${r.id}\">${r.name}</button>`).join('')}</div>`;",
"""  const fr=isFreshReg(reg);if(!save.lastReg||typeof save.lastReg!=='object')save.lastReg={sea:'busan',fresh:'yedang'};save.lastReg[fr?'fresh':'sea']=reg;
  const chips=`<div class="waterTabs"><button type="button" data-water="sea" class="${fr?'':'on'}">🌊 바다낚시</button><button type="button" data-water="fresh" class="${fr?'on':''}">🏞️ 민물낚시</button></div><div class="regChips">${WX_REGIONS.filter(r=>!!r.fresh===fr).map(r=>`<button type="button" class="regChip${r.id===reg?' on':''}" data-region="${r.id}">${r.name}</button>`).join('')}</div>`;""")
rep("""const T=seaTemp(reg),pk=seasonPicks(reg).slice(0,5);return `<p class="ecoBar">🌡️ 바다 수온 <b>${T.t}℃</b>""","""const T=seaTemp(reg),pk=seasonPicks(reg).slice(0,5);return `<p class="ecoBar">🌡️ ${T.fresh?'물 온도':'바다 수온'} <b>${T.t}℃</b>""")
rep("""<h3 class="ptHead">${regionName(reg)} 낚시 포인트 <small>""","""<h3 class="ptHead">${(WX_REGIONS.find(r=>r.id===reg)||{}).full||regionName(reg)} 낚시 포인트 <small>""")
rep("document.addEventListener('click',e=>{const rc=e.target.closest&&e.target.closest('[data-region]');",
    "document.addEventListener('click',e=>{const wt=e.target.closest&&e.target.closest('[data-water]');if(wt&&!$('spotScreen').hidden){const w=wt.dataset.water;if(waterOf(save.region)!==w){if(!save.lastReg)save.lastReg={sea:'busan',fresh:'yedang'};save.region=save.lastReg[w]||(w==='fresh'?'yedang':'busan');store();sfx.click();renderSpotList()}return}\n  const rc=e.target.closest&&e.target.closest('[data-region]');")
rep("</style>",".waterTabs{display:flex;gap:6px;margin:0 0 8px}.waterTabs button{flex:1;padding:8px 6px;border:3px solid #1a1420;border-radius:10px;background:#fff;font:17px Jua,sans-serif;color:#1a1420}.waterTabs button.on{background:#ffd23f}.waterTabs button[data-water=fresh].on{background:#9be07a}\n.law.inv{background:#fff1e0;border-color:#c0581a}\n</style>")

# ---------- L. dex tabs ----------
rep('<button type="button" data-f="lake">❄️ 얼음낚시</button>','<button type="button" data-f="lake">❄️ 얼음낚시</button><button type="button" data-f="seaw">🌊 바다</button><button type="button" data-f="fresh">🏞️ 민물</button>')
rep('<div class="card${d?\'\':\' lock\'}" data-g="${f.shark?\'shark \':\'\'}${f.isle?f.isle+\' \':\'\'}',
    '<div class="card${d?\'\':\' lock\'}" data-g="${f.water===\'fresh\'?\'fresh \':\'seaw \'}${f.shark?\'shark \':\'\'}${f.isle?f.isle+\' \':\'\'}')
rep('#dex[data-f="lake"]>.card:not([data-g~="lake"]){display:none!important}','#dex[data-f="lake"]>.card:not([data-g~="lake"]),#dex[data-f="fresh"]>.card:not([data-g~="fresh"]),#dex[data-f="seaw"]>.card:not([data-g~="seaw"]){display:none!important}')

# ---------- scene: mountains, calm / flowing water ----------
rep("  if(LAND==='volc'){","""  if(LAND==='mount'){/* 민물: 겹겹이 산 능선 */const rid=(amp,base,f1,f2,ph)=>{for(let x=0;x<w;x+=1){const v=Math.sin(x/w*f1+ph)*.55+Math.sin(x/w*f2+ph*2.3)*.3+Math.sin(x/w*f1*3.7+ph)*.15;const hh=Math.max(1,Math.round(base+v*amp));c.fillRect(x,yH-hh,1,hh)}};
    c.fillStyle=PAL.isl2;rid(u(9),u(20),5.2,11.3,1.1);c.fillStyle=PAL.isl;rid(u(6),u(10),7.1,15.7,2.7)}
  if(LAND==='volc'){""")
rep("for(let r=0;r<16;r++){const z=-7+r*.56+((t*.25)%.56),q=proj(0,0,z),y=Math.round(q[1]);if(y<=yH+1||y>=h)continue;",
    "for(let r=0;r<16;r++){if(SPw.calm&&r%2)continue;const z=-7+r*.56+((t*(SPw.calm?.12:.25))%.56),q=proj(0,0,z),y=Math.round(q[1]);if(y<=yH+1||y>=h)continue;")
rep("const len=Math.max(1,Math.round(q[2]*.35)),gap=Math.max(u(11),Math.round(q[2]*2.2)),off=Math.round((r*17+Math.sin(t+r)*q[2]*.3))%gap;",
    "const len=Math.max(1,Math.round(q[2]*(SPw.flow?.9:.35))),gap=Math.max(u(11),Math.round(q[2]*2.2)),off=((Math.round(r*17+Math.sin(t+r)*q[2]*.3+(SPw.flow?t*q[2]*1.2:0))%gap)+gap)%gap;")

# ---------- foregrounds ----------
rep("function drawFore(c,w,h,t){const s=SPOT();if(s.lake)return drawSnowBank(c,w,h,t);",
"""function drawBank(c,w,h,t){const top=Math.round(h*.9);px(c,0,top,w,h-top,'#6a5434');px(c,0,top,w,u(2),'#6c9a3e');px(c,0,top+u(2),w,u(1),'#4e7a2c');
  for(let i=0;i<80;i++){const x=(i*37)%w,y=top+u(4)+((i*53)%Math.max(1,h-top-u(4)));px(c,x,y,1,1,i%3?'#7a6440':'#54442a')}
  const reed=(x0,n,dir)=>{for(let i=0;i<n;i++){const x=x0+dir*i*u(3),hh=u(18)+((i*7)%5)*u(3),sw=Math.round(Math.sin(t*1.6+i)*u(1));for(let k=0;k<hh;k++)px(c,x+Math.round(sw*k/hh),top-k,1,1,i%2?'#6a8a3a':'#86a24a');px(c,x+sw-1,top-hh-u(4),u(2),u(4),'#8a5a2a')}};
  reed(u(3),6,1);reed(w-u(4),6,-1);
  // 받침틀 · 살림망
  px(c,w-u(34),top+u(3),u(16),u(2),'#3a3a3a');px(c,w-u(32),top+u(5),u(1),u(6),'#3a3a3a');px(c,w-u(21),top+u(5),u(1),u(6),'#3a3a3a');
  return top}
function drawJwa(c,w,h,t){const top=Math.round(h*.9),nt=typeof isNight==='function'&&isNight();px(c,0,top,w,h-top,'#9a6a3a');px(c,0,top,w,u(2),'#c08a52');
  for(let x=u(7);x<w;x+=u(14))px(c,x,top+u(2),1,h-top,'#6a4420');for(let i=0;i<40;i++){const x=(i*41)%w,y=top+u(4)+((i*29)%Math.max(1,h-top-u(4)));px(c,x,y,u(2),1,'#7a5028')}
  // 좌대 방(오른쪽 끝)과 난간(왼쪽)
  const rx=w-u(22);px(c,rx,top-u(38),u(26),u(38),'#e2d8c4');px(c,rx-u(2),top-u(41),u(28),u(4),'#4a6a8a');px(c,rx+u(5),top-u(30),u(10),u(9),nt?'#ffd86a':'#9cc4dc');px(c,rx+u(5),top-u(26),u(10),1,'#6a5a4a');px(c,rx+u(10),top-u(30),1,u(9),'#6a5a4a');
  px(c,0,top-u(10),u(18),u(1),'#6a4420');for(let x=u(2);x<u(18);x+=u(7))px(c,x,top-u(10),u(1),u(10),'#6a4420');
  if(nt){px(c,rx+u(1),top-u(36),u(2),u(2),'#fff2b0')}
  return top}
function drawGravel(c,w,h,t){const top=Math.round(h*.91);px(c,0,top,w,h-top,'#8c887a');px(c,0,top-u(1),w,u(1),'rgba(235,245,245,.7)');
  for(let i=0;i<110;i++){const x=(i*37)%w,y=top+u(1)+((i*53)%Math.max(1,h-top-u(1))),r=1+(i%3)*Math.max(1,Math.round(U/2));px(c,x,y,r+1,r,['#a8a494','#6e6a5e','#b8b4a4','#7c786a'][i%4])}
  return top}
function drawFore(c,w,h,t){const s=SPOT();if(s.lake)return drawSnowBank(c,w,h,t);if(s.fore==='bank')return drawBank(c,w,h,t);if(s.fore==='jwa')return drawJwa(c,w,h,t);if(s.fore==='gravel')return drawGravel(c,w,h,t);""")

# ---------- H. 찌올림 · 루어 ----------
rep("function bobPos(){","const freshFloat=()=>{const S=SPOT();return !!S.fresh&&!bait().lure};const lureMode=()=>{const S=SPOT();return !!S.fresh&&!!bait().lure};\nfunction bobPos(){")
rep("  if(st==='wait'){const s=Math.exp(-landAge*4);y+=Math.abs(Math.sin(landAge*13))*.16*s;y-=nib*.11}",
    "  if(st==='wait'&&lureMode()){const p=Math.max(0,Math.min(1,1-waitT/Math.max(.1,waitT0)));z=bz0+(1.1-bz0)*.62*p;x=bx0+Math.sin(p*9)*.14;return[x,wave(x,z,T)-.03,z,0,0]}\n  if(st==='wait'){const s=Math.exp(-landAge*4);y+=Math.abs(Math.sin(landAge*13))*.16*s;y-=nib*.11}")
rep("  if(st==='bite'){const a=biteAge,dv=a<.12?a/.12:1;y-=dv*.16+Math.sin(a*21)*.06*dv}",
    "  if(st==='bite'){const a=biteAge;if(freshFloat()){y+=Math.min(1,a/.8)*.32-Math.max(0,a-1.6)*.2}else{const dv=a<.12?a/.12:1;y-=dv*.16+Math.sin(a*21)*.06*dv}}")
rep("st='bite';biteAge=0;","if(lureMode()){const lb=bobPos();bx0=lb[0];bz0=lb[2]}st='bite';biteAge=0;")
rep("""    else{bobGlow=[x,y,s];px(c,x,y-s*4,1,s*2,PAL.yel);px(c,x-s,y-s*2,s*2+1,s*2,PAL.red);px(c,x-s,y,s*2+1,1,'rgba(255,255,255,.8)');if(!menu&&st==='bite'&&Math.sin(T*25)>0)px(c,x-s-2,y+1,s*2+5,1,PAL.white)}}""",
"""    else if(!menu&&SPv.fresh&&bait().lure){bobGlow=null;if(st==='wait'){const k=Math.max(1,s);px(c,x-k*3,y+k,k*2,1,'rgba(235,248,250,.8)');px(c,x+k,y+k,k*2,1,'rgba(235,248,250,.8)');px(c,x-k*4,y+k*2,k*2,1,'rgba(235,248,250,.5)');px(c,x+k*2,y+k*2,k*2,1,'rgba(235,248,250,.5)');px(c,x-1,y,2,2,'#c0c8cc')}else if(st==='bite')px(c,x-s*2,y+1,s*4+1,1,PAL.white)}
    else if(!menu&&SPv.fresh){/* 민물 붕어찌: 가늘고 긴 찌톱 마디, 밤엔 케미 불빛 */const wy=Math.round(proj(b[0],wave(b[0],b[2],T),b[2])[1]),tp=y-s*6,nt=isNight();bobGlow=nt?[x,tp,s]:null;const sg=['#ff3a2a','#ffd23f','#2fbf6a','#ff3a2a','#ffd23f','#2fbf6a','#ff7a2a','#ff7a2a'];
      for(let yy=tp;yy<wy;yy++){const i=Math.floor((yy-tp)/Math.max(1,s)),col=sg[Math.min(sg.length-1,i)];px(c,x,yy,Math.max(1,Math.round(s*.6)),1,col)}
      if(wy-tp>s*7)px(c,x-1,wy-Math.round(s*1.5),Math.max(1,Math.round(s*.6))+2,Math.round(s*1.5),'#e8762a');
      if(nt){px(c,x-1,tp-1,Math.max(1,Math.round(s*.6))+2,s+1,'#c8ff6a');px(c,x-2,tp-2,Math.max(1,Math.round(s*.6))+4,1,'rgba(200,255,106,.45)')}
      px(c,x-s,wy,s*2+1,1,'rgba(255,255,255,.75)');if(st==='bite'&&Math.sin(T*25)>0)px(c,x-s-2,wy+1,s*2+5,1,PAL.white)}
    else{bobGlow=[x,y,s];px(c,x,y-s*4,1,s*2,PAL.yel);px(c,x-s,y-s*2,s*2+1,s*2,PAL.red);px(c,x-s,y,s*2+1,1,'rgba(255,255,255,.8)');if(!menu&&st==='bite'&&Math.sin(T*25)>0)px(c,x-s-2,y+1,s*2+5,1,PAL.white)}}""")
open(p,'w').write(s)
print('ok4')
