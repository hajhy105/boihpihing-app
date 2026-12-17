/* ===== 미리보기 전용: 가상 낚시꾼 7명 (앱 파일에는 넣지 않음) ===== */
try{(function(){
  const NAMES=[['바다사나이','vet','h_straw','',0],['갯바위요정','camper','h_bucket','cat',1],['감성돔헌터','captain','','dog',0],['커피한잔조사','knit','h_cap','',1],['부산갈매기','pirate','','otter',0],['초보낚시꾼','basic','h_flap','',0],['밤낚시왕','night','','penguin',1]];
    const D={m:{},next:0,said:false};
  NAMES.forEach(([nick,look,hat,pk,chair,eat],i)=>{D.m['demo'+i]={nick,look,hat,pk,chair,eat:eat||0,seat:i+1,rod:'basic',lv:0,glass:'',st:'wait',stT:Date.now()+2000+Math.random()*9000,t:Date.now()}});
  const pickFish=()=>{try{const P=POINT(),fr=P&&isFreshReg(P.r);const L=FISH.filter(f=>!f.boss&&!f.kind&&(f.water==='fresh')===!!fr&&!f.invasive);return L[Math.floor(Math.random()*L.length)]}catch(e){return null}};
  setInterval(()=>{try{
    const inGame=$('menu')&&$('menu').hidden,P=POINT();if(!inGame||!P||ROOM.code)return;
    const now=Date.now();CH.key=P.r+'/'+P.id;if(CH.seat<0)CH.seat=0;CH.n=CH.n||1;CH.beatT=now;CH.esT=now;if(!CH.joinT||now-CH.joinT>36e5)CH.joinT=now-1000;
    CH.tree=CH.tree||{};CH.tree.ev=CH.tree.ev||{};
    for(const[key,v]of Object.entries(D.m)){v.t=now;if(now>v.stT){
      const nx={wait:Math.random()<.4?'bite':'wait',bite:Math.random()<.75?'fight':'wait',fight:Math.random()<.8?'result':'wait',result:'cast',cast:'wait',idle:'cast'}[v.st]||'wait';v.st=nx;if(nx==='cast')v.cm=0;if(nx==='result'&&Math.random()<.45)setTimeout(()=>{v.cm=1},1200);
      v.stT=now+({fight:3500+Math.random()*3500,bite:1600,result:2600,cast:1200}[nx]||5000+Math.random()*9000);
      if(nx==='result'){const f=pickFish();if(f){const kg=+(f.min+(f.max-f.min)*Math.pow(Math.random(),2)).toFixed(2);const id='dev'+now+Math.floor(Math.random()*999);
        CH.tree.ev[id]={uid:key,nick:v.nick,f:f.name,fid:f.id,kg,t:now};if(tierIx(f)>=1||Math.random()<.35){try{chChanged()}catch(e){}}else{try{CH.seen[id]=1}catch(e){}}}}}}
    CH.tree=CH.tree||{};CH.tree.m=D.m;
    if(!D.said){D.said=true;setTimeout(()=>{try{toast('👥 미리보기 전용: 가상 낚시꾼 7명이 같은 포인트에 있어요',2600)}catch(e){}},1500)}
  }catch(e){}},1000);

  /* 빠른 말 데모: 가끔 한마디, 내가 보내면 누군가 대답 */
  setInterval(()=>{try{if(!$('menu').hidden)return;const ks=Object.keys(D.m);const v=D.m[ks[Math.floor(Math.random()*ks.length)]];if(Math.random()<.5){v.qc=Math.floor(Math.random()*20);v.qt=Date.now()}}catch(e){}},7000);
  window.__qcDemoEcho=i=>{setTimeout(()=>{try{const ks=Object.keys(D.m);const v=D.m[ks[Math.floor(Math.random()*ks.length)]];v.qc=i<4?[0,1,2,3][i]:[10,11,12,14,16,18][Math.floor(Math.random()*6)];v.qt=Date.now()}catch(e){}},1500)};
})()}catch(e){console.warn('demo users',e)}
