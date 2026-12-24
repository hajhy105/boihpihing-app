# 2026-12-25 전국 확장 패치
import re,json,math,heapq
s=open('s2.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,('없음',a[:80]);assert n==0 or s.count(a)==n,('개수',s.count(a),a[:80]);s=s.replace(a,b)
A=json.load(open('lm/new10.json'))
# 1) 지역
i=s.index('const WX_REGIONS=[');j=s.index('const isFreshReg',i)
s=s[:i]+'''/* 12/25 전국 확장: 바다 18곳(서해→남해→동해→제주 순) + 민물 9곳. sea = 낚시터 고르는 화면의 묶음 */
const WX_REGIONS=[
  {id:'incheon',name:'인천',sea:'서해',lat:37.45,lon:126.6,slat:37.4,slon:126.3},
  {id:'taean',name:'태안',sea:'서해',lat:36.75,lon:126.3,slat:36.75,slon:126.1},
  {id:'boryeong',name:'보령',sea:'서해',lat:36.33,lon:126.6,slat:36.3,slon:126.4},
  {id:'gunsan',name:'군산',sea:'서해',lat:35.97,lon:126.71,slat:35.8,slon:126.35},
  {id:'mokpo',name:'목포',sea:'남해',lat:34.81,lon:126.39,slat:34.75,slon:126.2},
  {id:'wando',name:'완도',sea:'남해',lat:34.31,lon:126.75,slat:34.2,slon:126.85},
  {id:'yeosu',name:'여수',sea:'남해',lat:34.76,lon:127.66,slat:34.65,slon:127.75},
  {id:'namhae',name:'남해',sea:'남해',lat:34.84,lon:127.89,slat:34.65,slon:128.0},
  {id:'tongyeong',name:'통영',sea:'남해',lat:34.85,lon:128.43,slat:34.75,slon:128.45},
  {id:'geoje',name:'거제',sea:'남해',lat:34.88,lon:128.62,slat:34.7,slon:128.75},
  {id:'busan',name:'부산',sea:'남해',lat:35.1,lon:129.04,slat:35.05,slon:129.15},
  {id:'ulsan',name:'울산',sea:'동해',lat:35.54,lon:129.31,slat:35.5,slon:129.5},
  {id:'pohang',name:'포항',sea:'동해',lat:36.03,lon:129.37,slat:36.05,slon:129.5},
  {id:'uljin',name:'울진',sea:'동해',lat:36.68,lon:129.45,slat:36.7,slon:129.6},
  {id:'gangneung',name:'강릉',sea:'동해',lat:37.75,lon:128.9,slat:37.8,slon:129.1},
  {id:'sokcho',name:'속초',sea:'동해',lat:38.2,lon:128.59,slat:38.25,slon:128.7},
  {id:'ulleung',name:'울릉도',sea:'동해',lat:37.48,lon:130.9,slat:37.5,slon:130.75},
  {id:'jeju',name:'제주',sea:'제주',lat:33.5,lon:126.53,slat:33.55,slon:126.5},
  /* v11.0 민물낚시 지역 (fresh:true) — 실제 낚시 명소, 날씨는 그 지역 좌표 */
  {id:'hangang',name:'한강',full:'서울 · 한강',fresh:true,lat:37.51,lon:126.99},
  {id:'chuncheon',name:'춘천호',full:'춘천 · 의암호·춘천호',fresh:true,lat:37.88,lon:127.73},
  {id:'paro',name:'파로호',full:'화천 · 파로호',fresh:true,lat:38.11,lon:127.78},
  {id:'yedang',name:'예당지',full:'예산 · 예당저수지',fresh:true,lat:36.65,lon:126.82},
  {id:'chungju',name:'충주호',full:'충주 · 충주호',fresh:true,lat:36.98,lon:128.0},
  {id:'daecheong',name:'대청호',full:'보은 · 대청호 회남',fresh:true,lat:36.45,lon:127.58},
  {id:'andong',name:'안동호',full:'안동 · 안동호',fresh:true,lat:36.62,lon:128.8},
  {id:'jangseong',name:'장성호',full:'장성 · 장성호',fresh:true,lat:35.37,lon:126.8},
  {id:'gurye',name:'섬진강',full:'구례 · 섬진강',fresh:true,lat:35.2,lon:127.46}];
'''+s[j:]
rep("WX_REGIONS.find(r=>r.id===save.wxSet.region)||WX_REGIONS[4]","WX_REGIONS.find(r=>r.id===save.wxSet.region)||WX_REGIONS.find(r=>r.id==='busan')")
# 2) 포인트
NEW=[
# 보령
('br_oc','boryeong','boat','오천항 출항 선상','선상','가을 주꾸미 · 갑오징어 배낚시','jkm:2.4,gbo:2'),
('br_dc','boryeong','pier','대천항 방파제','방파제','해수욕장 옆 큰 항구 · 전어 · 우럭','jeo:1.7,ur:1.4,md:1.3'),
('br_mc','boryeong','pier','무창포항 방파제','방파제','바닷길이 열리는 마을 · 도다리','dd:1.8,jkm:1.4,gw:1.3'),
('br_ws','boryeong','rock','원산도 갯바위','섬 갯바위','해저터널로 이어진 섬 · 우럭 · 노래미','ur:1.7,nr:1.6,ny:1.3'),
('br_oy','boryeong','sea','외연도 원정','먼바다','서해 먼 섬 · 광어 · 참돔 타이라바','gw:1.8,cd:1.8,ur:1.4'),
# 군산
('gs_sy','gunsan','rock','선유도 남쪽 갯바위','섬 갯바위','망주봉이 보이는 고군산군도','ur:1.6,ny:1.5,nr:1.4'),
('gs_mn','gunsan','rock','무녀도 갯바위','섬 갯바위','다리로 이어진 섬 · 광어 루어','gw:1.7,ur:1.5,ny:1.3'),
('gs_gg','gunsan','boat','고군산군도 선상','선상','가을 갑오징어 · 주꾸미 배낚시','gbo:2.2,jkm:2,gw:1.3'),
('gs_yd','gunsan','boat','연도 앞바다 선상','선상','비응항에서 출항 · 문어 · 참돔','mun:2.4,cd:1.8'),
('gs_ec','gunsan','sea','어청도 원정','먼바다','서해 끝 등대섬 · 우럭 · 참돔','ur:1.8,cd:1.6,ny:1.4'),
# 완도
('wn_sj','wando','rock','신지도 동고리 갯바위','섬 갯바위','가을 감성돔으로 이름난 섬','gs:1.9,ny:1.3'),
('wn_cs','wando','rock','청산도 갯바위','섬 갯바위','슬로시티 섬 · 감성돔 · 벵에돔','gs:1.6,bd:1.5,dl:1.3'),
('wn_dm','wando','rock','대모도 갯바위','섬 갯바위','조용한 섬 갯바위 · 농어 · 참돔','ny:1.6,cd:1.4,gs:1.4'),
('wn_sb','wando','boat','신지도 앞바다 선상','선상','감성돔 · 참돔 배낚시','gs:1.8,cd:1.7'),
('wn_ys','wando','sea','여서도 원정','먼바다','완도 끝 외딴섬 · 부시리 · 돌돔','bs:2,dl:1.6,cd:1.5'),
# 남해
('nh_sl','namhae','pier','설리 바다낚시터','유료 낚시터','미조면 설리 · 참돔 · 볼락','cd:1.7,bl:1.7,gs:1.3'),
('nh_sh','namhae','pier','사항 어촌계 낚시터','유료 낚시터','미조면 · 감성돔 · 볼락 · 문어','gs:1.5,bl:1.6,mun:1.7,dd:1.5'),
('nh_hh','namhae','rock','홍현 갯바위','갯바위','다랭이마을 옆 · 발밑 문어 낚시','mun:2.4,gbo:1.5,mno:1.4'),
('nh_md','namhae','rock','미조 조도 · 호도','섬 갯바위','남해 끝 작은 섬들 · 볼락 · 감성돔','bl:1.7,gs:1.6'),
('nh_mj','namhae','boat','미조 앞바다 선상','선상','참돔 · 도다리 배낚시','cd:1.7,dd:1.6,ur:1.2'),
# 거제
('gj_is','geoje','rock','이수도 갯바위','섬 갯바위','가을 감성돔 명당 섬','gs:1.9,bd:1.4'),
('gj_si','geoje','rock','서이말 갯바위','갯바위','등대 아래 절벽 · 벵에돔','bd:1.8,cd:1.3,dl:1.3'),
('gj_hg','geoje','rock','해금강 갯바위','갯바위','해금강 마을 끝 · 참돔 · 돌돔','cd:1.5,dl:1.6,bd:1.4'),
('gj_yc','geoje','rock','여차 남쪽 갯바위','갯바위','몽돌해변 끝 · 감성돔 · 농어','gs:1.6,ny:1.6'),
('gj_bt','geoje','boat','거제 앞바다 선상','선상','감성돔 · 참돔 · 우럭 배낚시','gs:1.5,cd:1.7,ur:1.4'),
# 울산
('us_sd','ulsan','rock','슬도','섬 갯바위','파도 소리가 거문고 같은 섬 · 전갱이 · 벵에돔','jg:1.8,bd:1.5,gd:1.4,mno:1.4'),
('us_jj','ulsan','rock','제전 갯바위','갯바위','북구 제전마을 남쪽 · 감성돔 · 볼락','gs:1.6,bl:1.5'),
('us_sa','ulsan','rock','신암 갯바위','갯바위','간절곶 남쪽 마을 · 숭어 · 감성돔','sn:1.8,gs:1.5,bd:1.3'),
('us_ss','ulsan','sea','울산 먼바다','먼바다','부시리 · 방어 · 참돔 선상','bs:1.8,by:1.7,cd:1.4'),
# 울진
('uj_gp','uljin','pier','거일 바다목장 해상낚시공원','낚시공원','바다 위로 난 낚시 다리','bl:1.5,gs:1.4,nr:1.4,gj:1'),
('uj_gi','uljin','rock','거일리 갯바위','갯바위','해안도로 옆 갯바위 · 볼락 · 노래미','bl:1.6,nr:1.6'),
('uj_my','uljin','rock','망양휴게소 갯바위','갯바위','7번 국도 바다 전망 · 감성돔','gs:1.6,hk:1.4'),
('uj_hj','uljin','rock','후정해변 갯바위','갯바위','백사장 끝 갯바위 · 도다리 · 우럭','dd:1.7,ur:1.4'),
('uj_wd','uljin','sea','왕돌초 원정','먼바다','동해 물속 바위산 · 대구 지깅 · 방어','dg:2.2,by:1.8,bs:1.5'),
# 속초
('sc_yg','sokcho','rock','영금정 갯바위','갯바위','속초등대 아래 · 우럭 · 노래미 · 임연수','ur:1.8,nr:1.8,ims:1.8'),
('sc_bp','sokcho','rock','고성 봉포해변 갯바위','갯바위','섬처럼 늘어선 갯바위 · 볼락','bl:1.7,nr:1.4'),
('sc_cg','sokcho','rock','고성 청간해변 갯바위','갯바위','청간정 아래 바다 · 도다리 · 볼락','dd:1.6,bl:1.5'),
('sc_ns','sokcho','rock','양양 낙산 갯바위','갯바위','낙산사 앞바다 · 감성돔 · 황어 철','gs:1.5,ur:1.4,sn:1.3'),
('sc_dj','sokcho','boat','고성 대진항 출항 선상','선상','최북단 참가자미 배낚시','cgj:2.6,ygj:1.8'),
('sc_gh','sokcho','sea','고성 먼바다 대구 선상','먼바다','겨울 대구 지깅 · 공현진 앞바다','dg:2.4,yg:1.6'),
# 울릉도
('ul_dp','ulleung','rock','대풍감 갯바위','갯바위','태하 절벽 아래 깊은 물 · 벵에돔 · 돌돔','bd:2.4,dl:2.2,bs:1.6'),
('ul_tg','ulleung','rock','통구미 거북바위','갯바위','거북 모양 바위 앞 · 벵에돔 · 우럭','bd:2.2,ur:1.6'),
('ul_ge','ulleung','rock','관음도 · 섬목','섬 갯바위','혹돔이 사는 바다 · 부시리','hd:2.6,bs:2,dl:1.8'),
('ul_hn','ulleung','rock','행남등대 갯바위','갯바위','도동 해안 절벽길 끝 · 돌돔','dl:2.4,bd:2.2,bs:1.6'),
('ul_jd','ulleung','rock','죽도 갯바위','섬 갯바위','대나무섬 · 벵에돔 · 혹돔','bd:2.2,hd:2.2'),
('ul_ss','ulleung','sea','울릉도 부시리 선상','먼바다','동해 한가운데 · 부시리 · 방어','bs:2.6,by:1.8'),
# 기존 지역 추가 (어항 밖)
('gn_hs','gangneung','rock','동해 한섬 갯바위','갯바위','동해시 한섬해변 옆 · 우럭 · 노래미','ur:1.5,nr:1.6'),
('gn_jh','gangneung','rock','삼척 장호 갯바위','갯바위','한국의 나폴리 장호 · 볼락','bl:1.7,ur:1.3'),
('ph_cs','pohang','rock','영덕 축산 죽도산 갯바위','갯바위','등대산 아래 갯바위 · 볼락 · 감성돔','bl:1.6,gs:1.4'),
('ph_sd','pohang','rock','경주 송대말 갯바위','갯바위','감포 등대 앞 솔숲 갯바위 · 벵에돔','bd:1.7,gs:1.4'),
('bs_nj','busan','rock','기장 남사암 갯바위','갯바위','온정마을 앞 갯바위 · 감성돔','gs:1.6,bd:1.3'),
# 민물
('hg_sr','hangang','river','서래섬 낚시시설','한강공원','반포한강공원 · 누치 · 잉어','nuc:2.4,img:2,gjc:1.6'),
('hg_mw','hangang','river','망원 낚시전용공간','한강공원','망원안내센터 앞 · 강준치 · 장어','gjc:2.2,nuc:1.8,bje:1.6'),
('cc_sa','chuncheon','dam','의암호 송암리','댐호','호반의 도시 · 붕어 · 잉어 · 피라미','bng:1.7,img:1.7,prm:1.6'),
('cc_dd','chuncheon','dam','의암호 덕두원','댐호','후미진 골 · 5~9월 붕어','bng:2.2,ddb:1.4'),
('cc_sp','chuncheon','dam','춘천호 신포리','댐호','산란철 붕어로 이름난 물가','bng:2,mgi:1.5,img:1.4'),
('cc_gt','chuncheon','dam','춘천호 고탄리','댐호','맑은 북한강 물 · 쏘가리 · 메기','sgr:1.7,mgi:1.6,kkr:1.4'),
('dc_sg','daecheong','dam','회남 신곡리','댐호','대청호 배스 루어 명소','bas:2.2,kkr:1.4'),
('dc_yh','daecheong','dam','회남 용호리','댐호','골마다 붕어 자리 · 잉어','bng:1.8,img:1.6,ddb:1.4'),
('dc_nd','daecheong','dam','회남 남대문교','댐호','다리 아래 깊은 물 · 쏘가리 · 누치','sgr:1.7,nuc:1.7,dja:1.4')]
ids=set(re.findall(r"\{id:'(\w+)',name:",s))
rows=[]
for a in NEW:
    mul=','.join(m for m in a[6].split(',') if m.split(':')[0] in ids or not print('뺀 어종',a[0],m))
    rows.append(" {id:'%s',r:'%s',type:'%s',name:'%s',tag:'%s',sub:'%s',mul:{%s}}"%(a[:6]+(mul,)))
old=re.findall(r"\{id:'(\w+)',r:'",s);assert not set(old)&{a[0] for a in NEW}
k="name:'모슬포 방어 선상',tag:'선상',sub:'겨울 방어 배낚시',mul:{by:2.2,bs:1.6,jbe:1.5}}];"
rep(k,k[:-2]+",\n /* 12/25 전국 확장 — 실제 포인트, 되도록 어항 밖(갯바위·배·낚시시설) */\n"+',\n'.join(rows)+'''];
/* 국가어항 안의 포인트: 개정 어촌·어항법(2027.4.22 시행)으로 어항구역 낚시가 원칙적으로 금지될 예정 (지정된 구역은 가능) */
const PORT27=new Set(['gn_am','gn_gj','gn_na','ph_yp','bs_dv','ty_sd','ys_kd','jj_gn','br_mc']);
/* 한강: 떡밥·어분 사용 금지(서울시) → 떡밥 버튼과 떡밥 미끼를 막고 지렁이로 낚는다 */
function chumBan(){try{const P=POINT();return !!(P&&P.r==='hangang')}catch(e){return false}}''')
# 3) 바다·수온·어종 지역
rep("const REG_SEA={incheon:'W',","const REG_SEA={boryeong:'W',gunsan:'W',wando:'S',namhae:'S',geoje:'S',ulsan:'ES',uljin:'E',sokcho:'E',ulleung:'E',incheon:'W',")
rep("jeju:['DT_0004']};","jeju:['DT_0004'],boryeong:['DT_0025'],gunsan:['DT_0018'],wando:['DT_0027'],namhae:['DT_0014','DT_0016'],geoje:['DT_0029','DT_0014'],ulsan:['DT_0020'],uljin:['DT_0011'],sokcho:['DT_0012'],ulleung:['DT_0013']};")
i=s.index(" const REG={drm:");j=s.index('\n',i);L=s[i:j]
def add(f,rs):
    global L
    m=re.search(r"\b"+f+r":\[([^\]]*)\]",L);assert m,f;L=L[:m.end()-1]+''.join(",'%s'"%r for r in rs)+L[m.end()-1:]
add('drm',['sokcho','uljin']);add('ims',['sokcho','uljin','ulleung']);add('mt',['sokcho']);add('yeo',['sokcho','uljin'])
add('msg',['wando','namhae','geoje','ulsan']);add('gch',['geoje','namhae']);add('grd',['wando','namhae','geoje']);add('ndb',['wando','namhae','geoje'])
s=s[:i]+L+s[j:]
rep("ex:['gangneung','pohang']","ex:['gangneung','pohang','sokcho','uljin','ulleung']")
rep("seaRegs:['incheon','taean','mokpo','gangneung','pohang','busan','tongyeong','yeosu','jeju']","seaRegs:WX_REGIONS.filter(r=>!r.fresh).map(r=>r.id)")
i=s.index("return({incheon:'인천',taean:'태안'");j=s.index("[r]||r}",i);s=s[:i]+"return regionName(r)}"+s[j+7:]
# 4) 명소 그림
i=s.index("const LM_SRC={")+len("const LM_SRC={");s=s[:i]+''.join("%s:['%s','data:image/png;base64,%s'],"%(k,v[0],v[1]) for k,v in A.items())+s[i:]
i=s.index("const LM_OBJ={")+len("const LM_OBJ={");s=s[:i]+''.join("%s:'data:image/png;base64,%s',"%(k,v[2]) for k,v in A.items())+s[i:]
rep("</style>\n</head>","""/* 12/25 전국 확장 */
#lmDots{gap:5px;flex-wrap:wrap;padding:0 14px}#lmDots i{width:8px;height:8px;border-width:1px}
#lmSub{display:-webkit-box!important;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;padding:0 18px}
.regSea{display:flex;gap:8px;align-items:flex-start;margin:6px 0}.regSea>i{flex:none;width:38px;padding:7px 0;font:normal 13px Jua,sans-serif;text-align:center;color:var(--ink);opacity:.75}.regSea .regChips{margin:0;flex:1}.regSea .regChip{padding:6px 10px}
.p27{color:#a8480f!important;font-size:12px!important}
#chumBtn.ban{opacity:.5}
</style>
</head>""") if s.count("</style>\n</head>")==1 else None
# 5) 낚시터 고르기 화면: 바다는 해역별로 묶기 + 어항 안내
a='''<div class="regChips">${WX_REGIONS.filter(r=>!!r.fresh===fr).map(r=>`<button type="button" class="regChip${r.id===reg?' on':''}" data-region="${r.id}">${r.name}</button>`).join('')}</div>`;'''
rep(a,'''${(()=>{const ch=L=>`<div class="regChips">${L.map(r=>`<button type="button" class="regChip${r.id===reg?' on':''}" data-region="${r.id}">${r.name}</button>`).join('')}</div>`;return fr?ch(WX_REGIONS.filter(r=>r.fresh)):['서해','남해','동해','제주'].map(z=>`<div class="regSea"><i>${z}</i>${ch(WX_REGIONS.filter(r=>r.sea===z))}</div>`).join('')})()}`;''')
rep('''<p>${p.sub}</p><p class="rfish">🐟 ${best}</p></div>''','''<p>${p.sub}</p><p class="rfish">🐟 ${best}</p>${PORT27.has(p.id)?'<p class="p27">⚠️ 실제 어항 구역 · 2027년 4월 22일부터 낚시 제한 예정</p>':p.r==='hangang'?'<p class="p27">🚫 떡밥·어분 금지 구역이라 지렁이와 루어로 낚아요</p>':''}</div>''')
# 6) 한강 떡밥 금지
rep("{id:'glu',name:'글루텐'","{id:'hgw',name:'한강 지렁이',ico:'🪱',price:0,w:'fresh',desc:'한강 기본 미끼. 한강에서는 떡밥·어분을 쓸 수 없어서 지렁이로 낚아요. 무제한.'},\n  {id:'glu',name:'글루텐'")
rep("const baitOk=(b,w)=>!!b.chum||(b.w||'sea')===(w||curWater());","const baitOk=(b,w)=>!!b.chum||((b.w||'sea')===(w||curWater())&&(chumBan()?b.id!=='paste'&&b.id!=='glu':b.id!=='hgw'));")
rep("const baseBait=()=>curWater()==='fresh'?'paste':'krill';","const baseBait=()=>curWater()==='fresh'?(chumBan()?'hgw':'paste'):'krill';")
rep("$('chumBtn').addEventListener('click',()=>{\n","$('chumBtn').addEventListener('click',()=>{\n  if(chumBan()){toast('🚫 한강에서는 떡밥을 쓸 수 없어요 (서울시 규정)',2200);return}\n")
rep("    if(ok&&!save.chumArmed){\n","    if(ok&&!save.chumArmed&&!chumBan()){\n")
rep("const v=save.chumArmed?'준비됨':n+'개';","const ban=chumBan();cb.classList.toggle('ban',ban);const v=ban?'금지':save.chumArmed?'준비됨':n+'개';")
rep("  save.point=p.id;save.region=p.r;\n","  save.point=p.id;save.region=p.r;if(p.r==='hangang'&&save.chumArmed){save.chumArmed=false;save.baits.chum=(save.baits.chum||0)+1}\n")
# 7) 이동
K=dict(json.loads(re.search(r'const TR_CAR=(\{.*?\});',s).group(1)))
P={m[0]:(float(m[1]),float(m[2])) for m in re.findall(r"\{id:'(\w+)',name:'[^']+',(?:sea:'[^']+',|full:'[^']+',fresh:true,)lat:([\d.]+),lon:([\d.]+)",s)}
def km(a,b):
    (x,y),(u,v)=P[a],P[b];d=math.pi/180;h=math.sin((u-x)*d/2)**2+math.cos(x*d)*math.cos(u*d)*math.sin((v-y)*d/2)**2;return 2*6371*math.asin(math.sqrt(h))
links='''sokcho gangneung 60;sokcho hangang 155;sokcho chuncheon 85;sokcho paro 95;uljin pohang 75;uljin gangneung 130;uljin andong 100;ulsan busan 60;ulsan pohang 65;geoje tongyeong 35;geoje busan 65;namhae yeosu 85;namhae gurye 80;namhae tongyeong 95;wando mokpo 80;wando jangseong 130;wando yeosu 140;gunsan boryeong 55;gunsan jangseong 75;gunsan yedang 85;gunsan mokpo 115;boryeong yedang 45;boryeong taean 65;hangang incheon 45;hangang chuncheon 75;hangang chungju 100;hangang yedang 110;hangang paro 120;hangang gangneung 165;hangang taean 125;chuncheon paro 40;chuncheon chungju 120;chuncheon gangneung 115;daecheong chungju 85;daecheong andong 110;daecheong yedang 95;daecheong jangseong 120;daecheong gurye 125;daecheong gunsan 90;daecheong hangang 130;daecheong pohang 160'''
G={}
for k,v in list(K.items())+[(' '.join(x.split()[:2]).replace(' ','|'),int(x.split()[2])) for x in links.split(';')]:
    a,b=k.split('|');G.setdefault(a,{})[b]=v;G.setdefault(b,{})[a]=v
def dj(a):
    D={a:0};q=[(0,a)]
    while q:
        d,x=heapq.heappop(q)
        if d>D[x]:continue
        for y,w in G[x].items():
            if d+w<D.get(y,1e9):D[y]=d+w;heapq.heappush(q,(d+w,y))
    return D
land=[r for r in P if r not in('jeju','ulleung')];new=0
for x in land:
    D=dj(x)
    for y in land:
        if x<y and x+'|'+y not in K and y+'|'+x not in K:
            K[x+'|'+y]=round(min(D[y],1.12*(30.5+.886*km(x,y)) if km(x,y)>70 else 999));new+=1
print('이동시간 추가',new)
s=re.sub(r'const TR_CAR=\{.*?\};',lambda m:'const TR_CAR='+json.dumps(K,separators=(',',':'))+';',s)
rep("jangseong:'장성역'};","jangseong:'장성역',ulsan:'울산역',hangang:'서울역'};")
rep("const KTX_LINE={","const KTX_LINE={ulsan:'gb',hangang:'se',")
rep("const KTX_SEOUL={","const KTX_SEOUL={ulsan:2.2,hangang:0,")
rep("const KTX_OSONG={","const KTX_OSONG={ulsan:1,")
rep("function ktxRoute(a,b){","function ktxRoute(a,b){if(a==='hangang'||b==='hangang')return{h:KTX_SEOUL[a==='hangang'?b:a],note:'서울역 직통'};")
rep("const KTX_DIRECT={","const KTX_DIRECT={'busan|ulsan':[.4,'경부선 직통'],'pohang|ulsan':[.9,'경주 환승 1번'],")
rep("busan:['부산항',50000,12]};","busan:['부산항',50000,12],wando:['완도항',30000,2.7]};")
rep("const BUS_T={","const BUS_T={boryeong:'보령종합터미널',gunsan:'군산고속터미널',wando:'완도공용터미널',namhae:'남해공용터미널',geoje:'거제 고현터미널',ulsan:'울산고속터미널',uljin:'후포터미널',sokcho:'속초고속터미널',hangang:'서울고속버스터미널',chuncheon:'춘천시외버스터미널',daecheong:'보은시외버스터미널',")
rep("  if(a==='jeju'||b==='jeju'){const other=a==='jeju'?b:a;","""  if(a==='ulleung'||b==='ulleung'){const x=a==='ulleung'?b:a,j=x==='jeju',go=b==='ulleung';
    return[{m:'ferry',ico:'🛳️',nm:'울릉도 여객선',sub:go?`${j?'비행기로 포항 → ':x==='pohang'?'':'포항까지 차로 → '}포항 여객선 → 울릉도`:`울릉도 → 포항 여객선${j?' → 비행기로 제주':x==='pohang'?'':` → 차로 ${regNm(x)}`}`,h:(j?2.5:x==='pohang'?0:trCarMin(x,'pohang')/60+.7)+3,won:0}]}
  if(a==='jeju'||b==='jeju'){const other=a==='jeju'?b:a;""")
rep("${opts.length===1?'<p class=\"tpNo\">이 구간은 비행기로만 갈 수 있어요</p>':''}","${opts.length===1?`<p class=\"tpNo\">이 구간은 ${opts[0].m==='ferry'?'배로만':'비행기로만'} 갈 수 있어요</p>`:''}")
# 8) 공지
n=len(re.findall(r"^\s*\{id:'\w+',r:'\w+',type:'",s,re.M));sea=18;print('포인트',n)
rep("전국 9개 지역, 55곳의 실제 낚시 포인트","전국 27개 지역, %d곳의 실제 낚시 포인트"%n)
rep("const NOTICES=[\n","const NOTICES=[\n{id:112,date:'2026-12-25',tag:'업데이트',title:'🗺️ 전국 27개 지역으로 넓어졌어요!',body:'가 볼 수 있는 곳이 15곳에서 27곳으로 늘었어요. 실제 낚시 포인트는 모두 %d곳이에요!\\n\\n🌊 새 바다 지역 9곳\\n• 서해: 보령 · 군산\\n• 남해: 완도 · 남해 · 거제\\n• 동해: 울산 · 울진 · 속초 · 울릉도(포항에서 배로 가요)\\n\\n🏞️ 새 민물 지역 3곳\\n• 한강 · 춘천호 · 대청호\\n• 한강은 실제 규정대로 떡밥을 쓸 수 없어요. 지렁이와 루어로 낚아 보세요.\\n\\n📍 강릉 · 포항 · 부산에도 새 갯바위가 생겼어요.\\n⚠️ 어항 구역 안의 포인트에는 2027년 4월 낚시 제한 예정 안내를 붙였어요. 실제로 낚시하러 갈 때는 현장 안내판을 꼭 확인해 주세요.'},\n"%n)
open('s2.html','w').write(s);print(len(s))
