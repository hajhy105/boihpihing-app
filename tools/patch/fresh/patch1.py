import re
p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)

# ---------- A. regions ----------
rep("  {id:'jeju',name:'제주',lat:33.5,lon:126.53,slat:33.55,slon:126.5}];",
"""  {id:'jeju',name:'제주',lat:33.5,lon:126.53,slat:33.55,slon:126.5},
  /* v11.0 민물낚시 지역 (fresh:true) — 실제 낚시 명소, 날씨는 그 지역 좌표 */
  {id:'yedang',name:'예당지',full:'예산 · 예당저수지',fresh:true,lat:36.65,lon:126.82},
  {id:'paro',name:'파로호',full:'화천 · 파로호',fresh:true,lat:38.11,lon:127.78},
  {id:'chungju',name:'충주호',full:'충주 · 충주호',fresh:true,lat:36.98,lon:128.0},
  {id:'andong',name:'안동호',full:'안동 · 안동호',fresh:true,lat:36.62,lon:128.8},
  {id:'jangseong',name:'장성호',full:'장성 · 장성호',fresh:true,lat:35.37,lon:126.8},
  {id:'gurye',name:'섬진강',full:'구례 · 섬진강',fresh:true,lat:35.2,lon:127.46}];
const isFreshReg=id=>!!(WX_REGIONS.find(r=>r.id===id)||{}).fresh;
const waterOf=id=>isFreshReg(id)?'fresh':'sea';""")

# ---------- B. spot templates ----------
rep("""  {id:'lake',name:'얼음 호수',ico:'❄️',isle:'lake',""","""  /* v11.0 민물 장면 틀: 저수지 노지 · 수상좌대 · 댐호 연안 · 강 여울 */
  {id:'res',name:'저수지',ico:'🌾',fresh:true,mul:{},land:'mount',fore:'bank',calm:1,amp:.3,sea:['#7fa898','#6a9a88','#5a8a78','#4c7c6a','#406e5e','#356050']},
  {id:'jwa',name:'수상좌대',ico:'🛖',fresh:true,mul:{},land:'mount',fore:'jwa',calm:1,amp:.28,sea:['#7aa6a0','#64968e','#54867e','#46786e','#3a6a60','#305c52']},
  {id:'dam',name:'댐호',ico:'⛰️',fresh:true,mul:{},land:'mount',fore:'rock',calm:1,amp:.4,skew:1.6,sea:['#6f9eb0','#5a8ea0','#4a7e90','#3e7082','#336274','#2a5466']},
  {id:'river',name:'강',ico:'🏞️',fresh:true,mul:{},land:'mount',fore:'gravel',flow:1,amp:.45,sea:['#86b4b8','#70a4a8','#5e9498','#4f868a','#42787c','#376a6e']},
  {id:'lake',name:'얼음 호수',ico:'❄️',isle:'lake',""")
rep("const spotOpen=s=>['pier','rock','boat','sea','ika'].includes(s.id)||","const spotOpen=s=>['pier','rock','boat','sea','ika','res','jwa','dam','river'].includes(s.id)||")
rep("function spotMul(f){const s=SPOT();if(s.lake)return f.isle==='lake'?1:0;if(f.isle==='lake')return 0;",
    "function spotMul(f){const s=SPOT();if(s.lake)return f.isle==='lake'?1:0;if(f.isle==='lake')return 0;if(!!s.fresh!==(f.water==='fresh'))return 0;")
rep("const TYPE_NAME={pier:'방파제',rock:'갯바위',boat:'배낚시',sea:'먼바다',ika:'집어등 배'};",
    "const TYPE_NAME={pier:'방파제',rock:'갯바위',boat:'배낚시',sea:'먼바다',ika:'집어등 배',res:'저수지',jwa:'수상좌대',dam:'댐호',river:'강',lake:'얼음낚시'};")
rep("const ROOM_ICO={pier:'🏗️',rock:'🪨',boat:'🚤',sea:'🌊',ika:'💡',lake:'❄️'};",
    "const ROOM_ICO={pier:'🏗️',rock:'🪨',boat:'🚤',sea:'🌊',ika:'💡',lake:'❄️',res:'🌾',jwa:'🛖',dam:'⛰️',river:'🏞️'};")

# ---------- C. points ----------
rep("{id:'gn_ice',r:'gangneung',type:'lake',name:'강원 내륙 얼음낚시터',",
"""{id:'yd_jwa',r:'yedang',type:'jwa',name:'예당지 수상좌대',tag:'좌대',sub:'물 위 좌대에서 밤새 붕어 찌올림',mul:{bng:2,ddb:1.8,img:1.3}},
 {id:'yd_reed',r:'yedang',type:'res',name:'예당지 상류 수초대',tag:'노지',sub:'부들·갈대 사이 대물 붕어 자리',mul:{bng:2.2,gmc:1.6,blg:.6}},
 {id:'yd_dam',r:'yedang',type:'res',name:'예당지 제방권',tag:'노지',sub:'수심 깊은 제방 · 잉어·향어',mul:{img:1.8,hye:1.6}},
 {id:'pr_up',r:'paro',type:'dam',name:'파로호 상류 (양구 방면)',tag:'댐호',sub:'맑고 찬 물 · 쏘가리·끄리',mul:{sgr:1.8,kkr:1.7,kkj:1.3}},
 {id:'pr_jwa',r:'paro',type:'jwa',name:'파로호 좌대',tag:'좌대',sub:'잉어·붕어·메기 밤낚시',mul:{img:1.8,bng:1.5,mgi:1.5}},
 {id:'cj_bank',r:'chungju',type:'dam',name:'충주호 연안',tag:'댐호',sub:'넓은 호수 · 쏘가리·붕어',mul:{sgr:1.6,bng:1.4,bas:1.2}},
 {id:'cj_jwa',r:'chungju',type:'jwa',name:'충주호 좌대',tag:'좌대',sub:'잉어·붕어 좌대 밤낚시',mul:{bng:1.6,img:1.6,mgi:1.3}},
 {id:'cj_river',r:'chungju',type:'river',name:'남한강 여울',tag:'강',sub:'흐르는 물 · 쏘가리·꺽지·누치',mul:{sgr:2,kkj:1.8,nuc:1.7}},
 {id:'ad_jj',r:'andong',type:'dam',name:'주진교 선착장',tag:'댐호',sub:'국제 배스대회가 열리는 배스 명소',mul:{bas:2.4,blg:1.2}},
 {id:'ad_sd',r:'andong',type:'dam',name:'감성골 · 석동',tag:'댐호',sub:'안동호의 이름난 잉어 포인트',mul:{img:2.2,hye:1.3}},
 {id:'ad_md',r:'andong',type:'dam',name:'마동 가두리 골',tag:'댐호',sub:'향어가 잘 낚이고 가끔 가물치',mul:{hye:2.4,gmc:1.5}},
 {id:'js_lure',r:'jangseong',type:'dam',name:'장성호 연안 루어',tag:'댐호',sub:'활발한 배스 루어 명소',mul:{bas:2.2,blg:1.5,gmc:1.2}},
 {id:'js_reed',r:'jangseong',type:'res',name:'장성호 붕어 수초대',tag:'노지',sub:'붕어 대낚시 · 향어',mul:{bng:1.8,ddb:1.6,hye:1.4}},
 {id:'gr_rapid',r:'gurye',type:'river',name:'섬진강 여울',tag:'강',sub:'쏘가리 루어의 성지',mul:{sgr:2.4,kkj:1.8,kkr:1.6}},
 {id:'gr_pool',r:'gurye',type:'river',name:'섬진강 깊은 소',tag:'강',sub:'메기·빠가사리·장어 밤낚시',mul:{mgi:2,dja:2.2,bje:1.8}},
 {id:'gn_ice',r:'paro',type:'lake',name:'화천 얼음낚시터',""")
# ice event moves to 화천(파로호)
rep("{id:'ice',name:'강원 얼음 빙어 마당',ico:'❄️',reg:'gangneung',","{id:'ice',name:'강원 얼음 빙어 마당',ico:'❄️',reg:'paro',")
s=s.replace("❄️ 강원 얼음 빙어 마당 (강릉 · 12/21~2/28)\\n• 강릉 「강원 내륙 얼음낚시터」에서","❄️ 강원 얼음 빙어 마당 (민물 · 화천 · 12/21~2/28)\\n• 🏞️ 민물낚시 → 파로호 「화천 얼음낚시터」에서")

# ---------- D. fish ----------
rep("{id:'bng',name:'붕어',isle:'lake',min:.1,max:.8,rar:8,h:.36,col:'#8a7a3a',belly:'#e8d8a0',fin:'#6a5a2a',pat:'none',c:28}",
    "{id:'bng',name:'붕어',water:'fresh',min:.1,max:1.2,rar:13,h:.38,col:'#8a7a3a',belly:'#e8d8a0',fin:'#6a5a2a',pat:'none',c:31,night:1.3}")
for fid in ['smelt','sng','scs']:
    s=re.sub(r"(\{id:'%s',name:'[^']+',isle:'lake')"%fid,r"\1,water:'fresh'",s)
FRESH="""
/* ---------- v11.0 민물 어종 (water:'fresh') ---------- */
FISH.push(
 {id:'ddb',name:'떡붕어',water:'fresh',min:.2,max:1.4,rar:11,h:.42,col:'#9a9c8a',belly:'#eeeee2',fin:'#7a7c6a',pat:'none',c:31},
 {id:'img',name:'잉어',water:'fresh',min:1,max:12,rar:5,h:.33,col:'#9a7430',belly:'#f0d090',fin:'#8a5a2a',pat:'freck',c:36,night:1.3},
 {id:'hye',name:'향어',water:'fresh',min:1,max:8,rar:6,h:.37,col:'#5c5c4c',belly:'#d8d0b0',fin:'#4a4a3a',pat:'dots',c:33},
 {id:'bas',name:'배스',water:'fresh',invasive:true,min:.3,max:3.2,rar:9,h:.32,col:'#5f7a3c',belly:'#eef0d0',fin:'#4a6030',pat:'line2',c:34,day:1.3},
 {id:'blg',name:'블루길',water:'fresh',invasive:true,min:.05,max:.4,rar:12,h:.56,col:'#4f6a72',belly:'#e8b860',fin:'#3a4a52',pat:'bands',c:30},
 {id:'sgr',name:'쏘가리',water:'fresh',min:.2,max:2.5,rar:3.5,h:.3,col:'#b09a4a',belly:'#f0e4b0',fin:'#8a7a3a',pat:'grouper',c:35},
 {id:'kkj',name:'꺽지',water:'fresh',min:.05,max:.35,rar:9,h:.36,col:'#6a5a38',belly:'#c8b890',fin:'#5a4a2a',pat:'sbands',c:30},
 {id:'kkr',name:'끄리',water:'fresh',min:.2,max:1.5,rar:9,h:.24,col:'#7a8fa0',belly:'#f4f6f8',fin:'#c07050',pat:'none',c:38,day:1.2},
 {id:'nuc',name:'누치',water:'fresh',min:.3,max:2,rar:8,h:.24,col:'#a0a28a',belly:'#f0f0e0',fin:'#8a8a72',pat:'sdots',c:40},
 {id:'mgi',name:'메기',water:'fresh',min:.5,max:6,rar:5,h:.24,col:'#4a4a38',belly:'#d8d4bc',fin:'#3a3a2a',pat:'cod',c:38,night:2.5},
 {id:'dja',name:'동자개(빠가사리)',water:'fresh',min:.05,max:.4,rar:9,h:.26,col:'#b8902a',belly:'#f0d890',fin:'#8a6a1a',pat:'sbands',c:34,night:2},
 {id:'gmc',name:'가물치',water:'fresh',min:1,max:7,rar:2.5,h:.22,col:'#4a5040',belly:'#d8d8c0',fin:'#3a3e30',pat:'grouper',c:38},
 {id:'bje',name:'뱀장어',shape:'eel',water:'fresh',min:.2,max:1.5,rar:3,h:.12,col:'#3a4a3a',belly:'#d8d8c0',fin:'#2a3a2a',pat:'none',c:70,night:3});
"""
i=s.index("const LAW={")
s=s[:i]+FRESH.lstrip('\n')+s[i:]
open(p,'w').write(s)
print('ok1')
