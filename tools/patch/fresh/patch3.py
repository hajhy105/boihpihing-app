p='/home/claude/s2/s2.html';s=open(p).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)
rep("el.innerHTML=BAITS.filter(b=>!b.chum).map(b=>{const n=b.id==='krill'?'무제한':`${save.baits[b.id]}개`,on=save.bait===b.id,can=b.id==='krill'||save.baits[b.id]>0;",
    "el.innerHTML=BAITS.filter(b=>!b.chum&&baitOk(b)).map(b=>{const n=b.price===0?'무제한':`${save.baits[b.id]}개`,on=bait().id===b.id,can=b.price===0||save.baits[b.id]>0;")
rep("v=`${B.ico} ${B.name}${B.id==='krill'?'':' '+save.baits[B.id]}`;","v=`${B.ico} ${B.name}${B.price===0?'':' '+save.baits[B.id]}`;")
rep("if(save.bait==='krill'&&!b.chum)save.bait=b.id;","if(bait().price===0&&!b.chum&&baitOk(b))save.bait=b.id;")
rep("function baitMul(f){const b=bait();if(b.id==='krill')return 1;","function baitMul(f){const b=bait();if(b.price===0)return 1;")
rep("if(save.baits[B.id]<=0)save.bait='krill';renderWX()}}","if(save.baits[B.id]<=0)save.bait=baseBait();renderWX()}}")

# ---------- G. 민물 낚시대 ----------
rep("const RODG={pole:['jg','gd','hk','md','bl'],","const RODG={fpole:['bng','ddb','img','hye'],bass:['bas','sgr','kkj','kkr','gmc','blg'],carp:['img','hye','mgi','dja','bje','gmc','nuc'],pole:['jg','gd','hk','md','bl'],")
RODS_ADD=r"""
/* v11.0 민물 낚시대: 붕어 민장대 · 배스 루어대 · 잉어·메기 대물대 (각 입문·중급·고급) */
RODS.push(
 {id:'f_bung1',name:'금향 붕어 민장대 3.2칸',type:'붕어대',fx:'fpole',tier:1,need:150,max:8.5,up:1.03,tr:.98,col:'#3a2a1a',lw:4.4,guides:0,reel:'#ccc',grip:'#5a3a1a',desc:'릴 없이 찌를 세우는 입문 붕어 민장대 · 입문',fxd:'붕어·떡붕어·잉어·향어 1.3배'},
 {id:'f_bung2',name:'아피수 대물 붕어대 3.6칸',type:'붕어대',fx:'fpole',tier:2,need:3000,max:14.5,up:1.4,tr:.8,col:'#2a1a10',lw:4.8,guides:0,reel:'#ccc',grip:'#4a2a10',desc:'찌올림이 또렷한 중급 붕어대 · 중급',fxd:'붕어·떡붕어·잉어·향어 1.6배'},
 {id:'f_bung3',name:'은성산 명품 수향 붕어대',type:'붕어대',fx:'fpole',tier:3,need:14000,max:22.5,up:1.85,tr:.55,col:'#1a0e08',lw:5.3,guides:0,reel:'#ccc',grip:'#3a1a08',desc:'장인이 만든 대물 붕어대 · 고급',fxd:'붕어·떡붕어·잉어·향어 2배'},
 {id:'f_bass1',name:'메이저크라프 배스 스피닝',type:'배스대',fx:'bass',tier:1,need:600,max:10.5,up:1.15,tr:.92,col:'#2a2a2a',lw:4.6,guides:2,reel:'#ccc',grip:'#222',desc:'가볍게 던지는 입문 배스 루어대 · 입문',fxd:'배스·쏘가리·꺽지·끄리·가물치 1.3배'},
 {id:'f_bass2',name:'아부가르샤 배스 베이트',type:'배스대',fx:'bass',tier:2,need:5000,max:16.5,up:1.5,tr:.74,col:'#1e1e2a',lw:5.0,guides:3,reel:'#ccc',grip:'#222',desc:'정확하게 꽂히는 중급 베이트 로드 · 중급',fxd:'배스·쏘가리·꺽지·끄리·가물치 1.6배'},
 {id:'f_bass3',name:'시마나 존디온 배스',type:'배스대',fx:'bass',tier:3,need:16000,max:24.5,up:1.95,tr:.5,col:'#141420',lw:5.5,guides:5,reel:'#ccc',grip:'#222',desc:'토너먼트용 고급 배스 로드 · 고급',fxd:'배스·쏘가리·꺽지·끄리·가물치 2배'},
 {id:'f_carp1',name:'해돌 잉어 릴대',type:'대물 릴대',fx:'carp',tier:1,need:1200,max:13,up:1.25,tr:.86,col:'#333',lw:4.8,guides:2,reel:'#ccc',grip:'#222',desc:'방울 달고 기다리는 입문 잉어 릴대 · 입문',fxd:'잉어·향어·메기·빠가사리·장어·가물치 1.3배'},
 {id:'f_carp2',name:'다이화 대물 민물 원투',type:'대물 릴대',fx:'carp',tier:2,need:7000,max:19.5,up:1.65,tr:.66,col:'#2a2a2a',lw:5.3,guides:3,reel:'#ccc',grip:'#222',desc:'대물 잉어를 버티는 중급 릴대 · 중급',fxd:'잉어·향어·메기·빠가사리·장어·가물치 1.6배'},
 {id:'f_carp3',name:'은성산 대물 장군 릴대',type:'대물 릴대',fx:'carp',tier:3,need:20000,max:28,up:2.1,tr:.4,col:'#1a1a1a',lw:5.9,guides:5,reel:'#ccc',grip:'#222',desc:'1m 잉어와 겨루는 고급 대물대 · 고급',fxd:'잉어·향어·메기·빠가사리·장어·가물치 2배'});
"""
rep("const rodFx=k=>{const R=RODS.find(r=>r.id===save.rod);",RODS_ADD.lstrip('\n')+"const rodFx=k=>{const R=RODS.find(r=>r.id===save.rod);")
rep("const RODM={1:1.3,2:1.6,3:2};","const RODM={1:1.3,2:1.6,3:2};\nObject.assign(UPG.cost,{f_bung1:15,f_bung2:80,f_bung3:150,f_bass1:30,f_bass2:95,f_bass3:165,f_carp1:45,f_carp2:120,f_carp3:180});Object.assign(ROD_REACH,{f_bung1:22,f_bung2:28,f_bung3:34,f_bass1:40,f_bass2:52,f_bass3:66,f_carp1:45,f_carp2:58,f_carp3:72});\nROD_SKIN.f_bung1={...ROD_SKIN.basic,name:'카본 붕어대',blank:['#6a4a22','#b08a54','#3a2610'],node:'#d8b04a',tip:'#ff5a3a'};ROD_SKIN.f_bung2={...ROD_SKIN.f_bung1,name:'대물 붕어대',blank:['#3a2a14','#8a6a3a','#1a1208'],tip:'#ffd23f'};ROD_SKIN.f_bung3={...ROD_SKIN.f_bung1,name:'명품 수향',blank:['#2a1208','#7a3a1a','#100604'],node:'#ffd23f',tip:'#ffd23f'};ROD_SKIN.f_bass1={...ROD_SKIN.pro,name:'그린 배스',blank:['#1e3a24','#5a9a64','#0a1a0e'],stripe:'#e8e0a0',wrap:'#e8e0a0',tip:'#e8e0a0'};ROD_SKIN.f_bass2={...ROD_SKIN.f_bass1,name:'블루 베이트',blank:['#1a2a4a','#5a7ab0','#0a1228']};ROD_SKIN.f_bass3={...ROD_SKIN.f_bass1,name:'카본 블랙',blank:['#101014','#4a4a52','#000'],stripe:'#c03a2a',wrap:'#c03a2a',tip:'#c03a2a'};ROD_SKIN.f_carp1={...ROD_SKIN.beg,name:'잉어 원투',blank:['#c8c0a8','#f0ead8','#8a8270'],stripe:'#6a3a1a',wrap:'#6a3a1a'};ROD_SKIN.f_carp2={...ROD_SKIN.f_carp1,name:'대물 원투',blank:['#3a3a3a','#8a8a8a','#141414'],stripe:'#d8b04a',wrap:'#d8b04a'};ROD_SKIN.f_carp3={...ROD_SKIN.f_carp1,name:'대물 장군',blank:['#2a0e0e','#7a2a2a','#100404'],stripe:'#d8b04a',wrap:'#d8b04a',tip:'#ffd23f'};")
open(p,'w').write(s)
print('ok3')
