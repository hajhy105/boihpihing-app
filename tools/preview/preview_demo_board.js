/* ===== 미리보기 전용: 게시판 가짜 서버 + 예시 조황 사진 (앱 파일에는 넣지 않음) ===== */
try{(function(){
  FB.bucket='preview-demo';
  const ME={uid:'me-preview',tok:'preview',exp:Date.now()+864e5};
  fbAuth=async()=>{RK.auth=RK.auth&&RK.auth.uid===ME.uid?RK.auth:Object.assign(RK.auth||{},ME);return RK.auth};
  const IMG={},iso=m=>new Date(Date.now()-m*6e4).toISOString();
  function demoPhoto(fid,cm,sky,ground){const c=document.createElement('canvas');c.width=960;c.height=720;const g=c.getContext('2d');
    let gr=g.createLinearGradient(0,0,0,720);gr.addColorStop(0,sky[0]);gr.addColorStop(.45,sky[1]);gr.addColorStop(.46,'#2f6f95');gr.addColorStop(1,'#1d4d6e');g.fillStyle=gr;g.fillRect(0,0,960,720);
    g.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<40;i++)g.fillRect(Math.random()*960,340+Math.random()*380,40+Math.random()*90,3);
    g.fillStyle=ground;g.beginPath();g.moveTo(0,470);g.lineTo(960,420);g.lineTo(960,720);g.lineTo(0,720);g.fill();
    g.fillStyle='rgba(0,0,0,.12)';for(let i=0;i<60;i++)g.fillRect(Math.random()*960,450+Math.random()*270,6+Math.random()*16,4);
    g.fillStyle='#f4e7c4';g.fillRect(120,600,720,34);g.fillStyle='#1b1f2b';g.font='18px sans-serif';
    for(let i=0;i<=72;i++){const x=120+i*10;g.fillRect(x,600,2,i%10?10:20);if(i%10===0&&i)g.fillText(String(i),x-8,630)}
    const f=FISH.find(x=>x.id===fid)||FISH[0];g.save();g.translate(480,540);try{drawFish(g,0,0,Math.min(680,cm*10),f)}catch(e){}g.restore();
    g.fillStyle='rgba(0,0,0,.45)';g.fillRect(0,0,960,44);g.fillStyle='#fff';g.font='22px sans-serif';g.fillText('미리보기 예시 사진',16,30);
    return new Promise(r=>c.toBlob(b=>r(b),'image/jpeg',.85))}
  const POSTS=[
    {id:'dp1',uid:'demo0',nick:'바다사나이',kind:'c',reg:'busan',pt:'이기대 갯바위',fish:'감성돔',cnt:3,cm:42,bait:'크릴 · 반유동 1호',tm:'새벽 · 들물',body:'들물 시작하고 발 앞에서 연속 입질',rep:0,upd:iso(25),img:'demo/dp1.jpg',_ph:['gs',42,['#f6c27a','#9cc9e6'],'#5b5a55']},
    {id:'dp2',uid:'demo3',nick:'커피한잔조사',kind:'c',reg:'taean',pt:'신진도 방파제',fish:'우럭',cnt:7,cm:31,bait:'청갯지렁이 · 원투',tm:'저녁',body:'해 지고 나서 우럭 줄줄이',rep:0,upd:iso(140),img:'demo/dp2.jpg',_ph:['ur',31,['#e8906a','#6a7fb0'],'#7c7a72']},
    {id:'db1',uid:'demo1',nick:'갯바위요정',kind:'b',reg:'tongyeong',pt:'',fish:'참돔',cnt:0,cm:68,bait:'',tm:'',title:'인생 참돔 드디어 만났어요!',body:'손이 덜덜 떨렸어요. 뜰채 대 주신 옆 조사님 감사해요',rep:0,upd:iso(12),img:'demo/db1.jpg',_ph:['cd',68,['#ffd8a8','#8ec5ff'],'#4e4b46']},
    {id:'db2',uid:'demo6',nick:'밤낚시왕',kind:'b',reg:'jeju',pt:'',fish:'방어',cnt:0,cm:82,bait:'',tm:'',title:'겨울 방어 손맛 미쳤다',body:'',rep:0,upd:iso(90),img:'demo/db2.jpg',_ph:['by',82,['#b6d4f2','#5d86c4'],'#6b6a66']},
    {id:'dp3',uid:'demo5',nick:'초보낚시꾼',kind:'q',reg:'yeosu',title:'갑오징어 에기 몇 호 써야 하나요?',body:'국동항에서 처음 해 보려는데 에기 크기를 모르겠어요.',rep:0,upd:iso(300)},
    {id:'dp4',uid:'demo6',nick:'밤낚시왕',kind:'c',reg:'jeju',pt:'신도포구',fish:'무늬오징어',cnt:2,cm:28,bait:'에기 3.5호',tm:'밤',body:'',rep:0,upd:iso(600)}];
  for(const p of POSTS)if(p._ph){const k=p.img;const pr=demoPhoto(...p._ph);IMG[k]=pr;IMG[bdThumbPath(k)]=pr}
  const CM={dp1:[{id:'c1',uid:'demo1',nick:'갯바위요정',body:'와 씨알 좋네요 👍',upd:iso(20)}],dp3:[{id:'c2',uid:'demo0',nick:'바다사나이',body:'처음엔 3.0~3.5호면 무난해요',upd:iso(280)}]};
  bdQuery=async(parent,col)=>{if(!parent&&col==='posts')return POSTS.slice().sort((a,b)=>Date.parse(b.upd)-Date.parse(a.upd));if(col==='c'){const id=parent.split('/')[1];return(CM[id]||[]).slice()}return[]};
  bdCount=async(parent,col)=>col==='lk'?3+(parent.length%7):0;
  bdQuota=async()=>({});
  const g0=fsGetDoc;fsGetDoc=async p=>/^posts\//.test(p)?null:g0(p).catch(()=>null);
  fsCommitW=async writes=>{for(const w of writes){if(!w||!w.update)continue;const nm=w.update.name,m=nm.match(/\/posts\/([^/]+)$/),mc=nm.match(/\/posts\/([^/]+)\/c\/([^/]+)$/);
      if(m){const o=fsObj({name:nm,fields:w.update.fields});o.upd=new Date().toISOString();const ex=POSTS.find(x=>x.id===o.id);if(ex)Object.assign(ex,o);else POSTS.push(o)}
      else if(mc){const o=fsObj({name:nm,fields:w.update.fields});o.upd=new Date().toISOString();(CM[mc[1]]=CM[mc[1]]||[]).push(o)}}return true};
  bdDel=async p=>{const m=p.match(/^posts\/([^/]+)$/);if(m){const i=POSTS.findIndex(x=>x.id===m[1]);if(i>=0)POSTS.splice(i,1)}const mc=p.match(/^posts\/([^/]+)\/c\/([^/]+)$/);if(mc&&CM[mc[1]])CM[mc[1]]=CM[mc[1]].filter(c=>c.id!==mc[2])};
  bdImgUp=async(blob,path)=>{await new Promise(r=>setTimeout(r,500));IMG[path]=Promise.resolve(blob);return path};
  bdImgUrl=async path=>{if(BD_IMG.cache[path])return BD_IMG.cache[path];const b=await IMG[path];if(!b)throw new Error('none');const u=URL.createObjectURL(b);BD_IMG.cache[path]=u;return u};
  bdImgDel=async path=>{delete IMG[path]};
  save.brdOk=save.brdOk||false;
})()}catch(e){console.warn('demo board',e)}
