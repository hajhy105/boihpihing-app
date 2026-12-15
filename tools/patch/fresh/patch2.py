p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)

# ---------- E. 민물 법령 ----------
rep(" jeo:{nm:'전어',season:[5,1,7,15],ex:['gangneung','pohang']}, ss:{nm:'삼치',season:[5,1,5,31]}};",
""" jeo:{nm:'전어',season:[5,1,7,15],ex:['gangneung','pohang']}, ss:{nm:'삼치',season:[5,1,5,31]},
 /* v11.0 내수면어업법 시행령 별표 1 (2024.12.24 개정) */
 sgr:{nm:'쏘가리',size:18,fw:'sgr'}, bje:{nm:'뱀장어',season:[10,1,3,31],river:true}, scs:{nm:'산천어',size:20}, sng:{nm:'송어',size:12}, smelt:{nm:'빙어',season:[3,1,3,20]}};
/* 쏘가리 금어기: 전북·전남·경북·경남 4/20~5/30(댐·호소 5/10~6/20), 그 밖 5/1~6/10(댐·호소 5/20~6/30) */
const FW_SOUTH=['jangseong','gurye','andong'];
function lawSeason(L,reg,ptype){if(L.fw==='sgr'){const so=FW_SOUTH.includes(reg),lake=ptype!=='river';return so?(lake?[5,10,6,20]:[4,20,5,30]):(lake?[5,20,6,30]:[5,1,6,10])}
  if(L.river&&ptype&&ptype!=='river')return null;return L.season||null}""")
rep("""  if(L.season&&inSeason(L.season)&&!(L.ex&&P&&L.ex.includes(P.r)))return{why:`금어기 (${fmtSe(L.season)})`,tip:`지금은 ${L.nm} 산란기라 놓아줘야 해요.`};""",
"""  {const se=lawSeason(L,P&&P.r,P&&P.type);if(se&&inSeason(se)&&!(L.ex&&P&&L.ex.includes(P.r)))return{why:`금어기 (${fmtSe(se)})`,tip:`지금은 ${L.nm} 산란기라 놓아줘야 해요.`}}""")
rep("function closedNow(reg){return Object.entries(LAW).filter(([id,L])=>(L.all||(L.season&&inSeason(L.season)&&!(L.ex&&L.ex.includes(reg))))&&FISH.some(f=>f.id===id&&(!f.reg||f.reg.includes(reg)))).map(",
    "function closedNow(reg){const fr=isFreshReg(reg),tys=POINTS.filter(p=>p.r===reg).map(p=>p.type);return Object.entries(LAW).filter(([id,L])=>(L.all||((tys.length?tys:[null]).some(ty=>{const se=lawSeason(L,reg,ty);return se&&inSeason(se)})&&!(L.ex&&L.ex.includes(reg))))&&FISH.some(f=>f.id===id&&(f.water==='fresh')===fr&&(!f.reg||f.reg.includes(reg)))).map(")

# ---------- invasive: 놓아주지 않음 + 퇴치 보상 ----------
rep("if(window.__fwOn&&__fwOn())coin=Math.round(coin*1.5);","if(window.__fwOn&&__fwOn())coin=Math.round(coin*1.5);if(f.invasive)coin+=Math.max(2,Math.round(fw*8));")
rep("""<p class="law">🐟 방생 · <b>${LAWX.why}</b><br><small>${LAWX.tip} 판매 대신 방생 칭찬 +2코인</small></p>`:''}""",
    """<p class="law">🐟 방생 · <b>${LAWX.why}</b><br><small>${LAWX.tip} 판매 대신 방생 칭찬 +2코인</small></p>`:''}${f.invasive?`<p class="law inv">🚫 생태계교란 어종 · <b>다시 놓아주면 안 돼요</b><br><small>살려서 풀어 주면 법으로 금지된 「방사」예요. 수거함에 넣고 퇴치 보상을 받았어요.</small></p>`:''}""")

# ---------- 수온 · 제철 (민물) ----------
rep("function seaTemp(reg){reg=reg||(POINT()||{}).r||save.region;",
    "const FW_CLIM=[4,4,7,12,17,22,26,27,23,17,11,6];/* 내륙 호수·강 표층 수온 평년값(대략) */\nfunction seaTemp(reg){reg=reg||(POINT()||{}).r||save.region;if(isFreshReg(reg))return{t:FW_CLIM[kstMon()-1],real:false,fresh:true};")
rep("async function fetchSst(reg){reg=reg||save.region;if(!(save.wxSet&&save.wxSet.real))return;",
    "async function fetchSst(reg){reg=reg||save.region;if(!(save.wxSet&&save.wxSet.real)||isFreshReg(reg))return;")
rep("  let sea=1;if(!f.reg){const seas=","  let sea=1;if(!f.reg&&f.water!=='fresh'){const seas=")
rep("function seasonPicks(reg){const m=kstMon(),seas=REG_SEA[reg]||'S';let cl=[];try{cl=closedNow(reg)}catch(e){}return FISH.filter(f=>{if(cl.includes(f.name))return false;const e=ECO[f.id];if(!e||!e[1].includes(m))return false;if(f.reg)",
    "function seasonPicks(reg){const m=kstMon(),seas=REG_SEA[reg]||'S',fr=isFreshReg(reg);let cl=[];try{cl=closedNow(reg)}catch(e){}return FISH.filter(f=>{if(cl.includes(f.name))return false;if((f.water==='fresh')!==fr||f.isle==='lake')return false;const e=ECO[f.id];if(!e||!e[1].includes(m))return false;if(fr)return true;if(f.reg)")
rep(" grd:['WSEJ',[12,1,2,3],12,22],ndb:['WSEJ',[9,10,11,12,1],12,22]};",
""" grd:['WSEJ',[12,1,2,3],12,22],ndb:['WSEJ',[9,10,11,12,1],12,22],
 /* v11.0 민물 (바다 구분 없음 'F') */
 bng:['F',[3,4,5,10,11],6,28],ddb:['F',[4,5,6,9,10],10,28],img:['F',[4,5,6,9,10],10,30],hye:['F',[5,6,7,8,9],14,30],bas:['F',[3,4,5,9,10,11],8,28],blg:['F',[5,6,7,8],15,30],
 sgr:['F',[6,7,8,9,10],12,26],kkj:['F',[6,7,8,9],12,26],kkr:['F',[5,6,7,8],12,28],nuc:['F',[4,5,6,9,10],10,26],mgi:['F',[5,6,7,8,9],16,30],dja:['F',[6,7,8,9],16,30],gmc:['F',[6,7,8],18,32],bje:['F',[6,7,8,9],16,30]};""")

# ---------- 기록급 민물 대물 ----------
rep("""  {id:'b_cs',name:'기록급 참다랑어',title:'먼바다의 대물',boss:true,min:120,max:280,rar:0,h:.3,col:'#16263c',belly:'#e7ecf0',fin:'#ffd23f',pat:'tuna',c:40,hard:true,cond:{spot:'sea'},hint:'먼바다'}];""",
"""  {id:'b_cs',name:'기록급 참다랑어',title:'먼바다의 대물',boss:true,min:120,max:280,rar:0,h:.3,col:'#16263c',belly:'#e7ecf0',fin:'#ffd23f',pat:'tuna',c:40,hard:true,cond:{spot:'sea'},hint:'먼바다'},
  {id:'b_img',name:'기록급 잉어',title:'좌대의 전설 · 1m급',water:'fresh',boss:true,min:14,max:24,rar:0,h:.33,col:'#8a6420',belly:'#f0d090',fin:'#7a4a1a',pat:'freck',c:38,hard:true,cond:{spot:'jwa',night:true},hint:'수상좌대 · 밤'},
  {id:'b_mgi',name:'기록급 메기',title:'강바닥의 주인',water:'fresh',boss:true,min:9,max:18,rar:0,h:.24,col:'#3a3a2c',belly:'#d0ccb4',fin:'#2c2c20',pat:'cod',c:40,hard:true,cond:{spot:'river',night:true},hint:'강 · 밤'}];""")

# ---------- F. 미끼 (민물) ----------
rep("  {id:'krill',name:'크릴',ico:'🦐',price:0,desc:","  {id:'krill',name:'크릴',ico:'🦐',price:0,w:'sea',desc:")
rep("""  {id:'minnow',name:'미노우',ico:'🎏',price:40,pack:1,lure:true,""","""  /* v11.0 민물 미끼 (w:'fresh') */
  {id:'paste',name:'어분 떡밥',ico:'🟫',price:0,w:'fresh',desc:'민물 기본 미끼. 붕어·잉어 등 대부분의 민물고기가 고르게 물어요. 무제한.'},
  {id:'glu',name:'글루텐',ico:'🍥',price:8,pack:10,use:true,w:'fresh',desc:'부드럽게 부푸는 떡밥. 떡붕어 2.5배, 붕어 2배, 향어도 잘 물어요. 던질 때마다 1개씩 써요.',mul:{ddb:2.5,bng:2,hye:1.5,img:1.2}},
  {id:'corn',name:'옥수수',ico:'🌽',price:10,pack:10,use:true,w:'fresh',desc:'잔챙이를 피하는 대물 미끼. 잉어 2배, 붕어 1.8배, 향어 1.5배, 작은 고기는 덜 물어요. 던질 때마다 1개씩 써요.',mul:{img:2,bng:1.8,hye:1.5},small:.6},
  {id:'ewm',name:'지렁이',ico:'🪱',price:10,pack:10,use:true,w:'fresh',desc:'민물 만능 생미끼. 빠가사리 2.5배, 메기·장어 2배, 꺽지·붕어·블루길도 잘 물어요. 던질 때마다 1개씩 써요.',mul:{dja:2.5,mgi:2,bje:2,kkj:1.5,bng:1.5,blg:1.5}},
  {id:'fshr',name:'민물새우',ico:'🦐',price:15,pack:10,use:true,w:'fresh',desc:'살아 있는 민물새우. 대물 붕어·쏘가리·꺽지가 1.8배, 메기도 잘 물어요. 던질 때마다 1개씩 써요.',mul:{bng:1.8,sgr:1.8,kkj:1.8,mgi:1.5}},
  {id:'bworm',name:'배스 웜',ico:'🪝',price:25,pack:3,lure:true,w:'fresh',desc:'바닥을 끄는 고무 웜. 배스 2.5배, 쏘가리·꺽지 1.5배, 작은 고기는 덜 물어요. 줄이 끊어지면 잃어버려요.',mul:{bas:2.5,sgr:1.5,kkj:1.5,gmc:1.3},small:.5},
  {id:'spin',name:'스피너베이트',ico:'✨',price:40,pack:1,lure:true,w:'fresh',desc:'반짝이는 날개가 도는 루어. 끄리 2.5배, 배스 2배, 쏘가리·가물치 1.5배. 줄이 끊어지면 잃어버려요.',mul:{kkr:2.5,bas:2,sgr:1.5,gmc:1.5},small:.4},
  {id:'frog',name:'프로그',ico:'🐸',price:45,pack:1,lure:true,w:'fresh',desc:'수초 위를 기어가는 개구리 루어. 가물치 3배, 배스 1.5배, 작은 고기는 거의 안 물어요. 줄이 끊어지면 잃어버려요.',mul:{gmc:3,bas:1.5},small:.2},
  {id:'minnow',name:'미노우',ico:'🎏',price:40,pack:1,lure:true,""")
# default bait per water
rep("const bait=()=>BAITS.find(b=>b.id===save.bait)||BAITS[0];",
"""const curWater=()=>{try{const P=POINT();if(P)return waterOf(P.r)}catch(e){}return waterOf(save.region)};
const baitOk=(b,w)=>!b.w||b.w===(w||curWater());
const baseBait=()=>curWater()==='fresh'?'paste':'krill';
const bait=()=>{const b=BAITS.find(x=>x.id===save.bait);return b&&baitOk(b)&&(b.price===0||b.chum||(save.baits[b.id]||0)>0)?b:BAITS.find(x=>x.id===baseBait())};""")
rep("function setBait(id){if(id!=='krill'&&!(save.baits[id]>0))return;","function setBait(id){const B=BAITS.find(x=>x.id===id);if(!B||!baitOk(B)||(B.price>0&&!(save.baits[id]>0)))return;")
rep("for(const b of BAITS)if(b.id!=='krill'&&typeof save.baits[b.id]!=='number')save.baits[b.id]=0;","for(const b of BAITS)if(b.price>0&&typeof save.baits[b.id]!=='number')save.baits[b.id]=0;")
s=s.replace("save.bait='krill';toast(`${B.ico} ${eulN(B.name)} 다 썼어요. 크릴로 바꿨어요`)","save.bait=baseBait();toast(`${B.ico} ${eulN(B.name)} 다 썼어요. ${bait().name}(으)로 바꿨어요`)")
rep("if(left<=0)save.bait='krill';setTimeout(()=>toast(`${B.ico} 줄이 끊어지며 ${eulN(B.name)} 잃어버렸어요${left>0?` (남은 ${left}개)`:' — 크릴로 바꿨어요'}`,3600),700)",
    "if(left<=0)save.bait=baseBait();setTimeout(()=>toast(`${B.ico} 줄이 끊어지며 ${eulN(B.name)} 잃어버렸어요${left>0?` (남은 ${left}개)`:` — ${bait().name}(으)로 바꿨어요`}`,3600),700)")
rep("el.innerHTML=BAITS.filter(b=>b.price>0).map(b=>{const can=save.coins>=b.price;","el.innerHTML=BAITS.filter(b=>b.price>0&&baitOk(b)).map(b=>{const can=save.coins>=b.price;")
rep("const bs=BAITS.filter(b=>b.price>0);$('baitShop')","const bs=BAITS.filter(b=>b.price>0&&baitOk(b));$('baitShop')")
open(p,'w').write(s)
print('ok2')
