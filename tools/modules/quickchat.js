/* 12/18 💬 빠른 말: 정해진 문구만 보내는 채팅. 같은 낚시터 채널 m/{uid}에 qc(번호)·qt(보낸 시각)를 넣고, 다른 사람 머리 위 말풍선으로 4초 */
const QC=[
 ['인사','안녕하세요! 👋'],['인사','반가워요 😊'],['인사','수고하셨어요 🙇'],['인사','먼저 갈게요~ 👋'],
 ['낚시','입질 왔다! ❗'],['낚시','대물이다!! 🐟'],['낚시','아깝다… 😭'],['낚시','오늘 잘 나오네요 🎣'],['낚시','여기 입질 없어요 😅'],['낚시','떡밥 뿌릴게요 🟤'],
 ['반응','대박! 🎉'],['반응','축하해요 👏'],['반응','와~ 😲'],['반응','ㅋㅋㅋ 😂'],['반응','화이팅! 💪'],['반응','부러워요 🥺'],
 ['감사','고마워요 🙏'],['감사','떡밥 고마워요 🟤'],['감사','좋아요 👍'],['감사','같이 해요! 🤝']];
let QC_ME=null,QC_LAST=0;
function qcSend(i){const now=Date.now();if(now-QC_LAST<2500){try{toast('잠깐만요, 조금 있다 보내요 ⏳',1200)}catch(_){}return}if(!QC[i])return;QC_LAST=now;QC_ME={i,at:performance.now()/1000};
  $('qcPop').hidden=true;try{sfx.click()}catch(_){}try{buzz(10)}catch(_){}
  try{if(chOn()&&RK.auth)rt(`ch/${chPath()}/m/${RK.auth.uid}`,'PATCH',{qc:i,qt:now}).catch(()=>{})}catch(_){}
  try{if(window.__qcDemoEcho)window.__qcDemoEcho(i)}catch(_){}}
function qcOpen(){const p=$('qcPop');if(!p)return;let h='',cat='';QC.forEach(([c,t],i)=>{if(c!==cat){cat=c;h+=`<div class="qcCat">${c}</div>`}h+=`<button type="button" data-qc="${i}">${t}</button>`});
  $('qcList').innerHTML=h;$('qcNote').textContent=chOn()?'같은 낚시터 사람들 머리 위에 말풍선으로 보여요':'지금은 같은 낚시터에 아무도 없어요 · 내 머리 위에만 떠요';p.hidden=false;try{sfx.click()}catch(_){}}
/* 다른 사람 말풍선: 새 qt가 오면 4초간 */
function qcSeen(m,A,now){if(m.qt==null)return null;if(A.qt===undefined){A.qt=m.qt;return null}if(A.qt!==m.qt){A.qt=m.qt;A.qcAt=now;A.qc=m.qc}return A.qcAt&&now-A.qcAt<4.2&&QC[A.qc]?QC[A.qc][1]:null}
{const W0=drawChannelPeople;drawChannelPeople=function(c,w,h){W0.apply(this,arguments);try{if(!CH_TAGS)return;const now=performance.now()/1000,ms=chMembers().slice(0,7);
  for(const t of CH_TAGS.tags){if(t.nm==='나'&&t.bg){if(QC_ME&&now-QC_ME.at<4.2)t.qc=QC[QC_ME.i][1];continue}
    const m=ms.find(x=>String(x.nick||'').slice(0,8)===t.nm);if(!m)continue;const A=CH_ANIM[m.uid];if(!A)continue;const say=qcSeen(m,A,now);if(say)t.qc=say}}catch(e){}}}
/* 혼자일 때도 내 말풍선 */
{const D0=drawChannelPeople;drawChannelPeople=function(c,w,h){if(!chOn()||!chMembers().length){const now=performance.now()/1000;if(QC_ME&&now-QC_ME.at<4.2){try{const G=angGeo(w,h);CH_TAGS={tags:[{cx:G.x0+15*G.k,y:G.y0+Math.round(2*G.k),nm:'나',col:'#1b2230',bg:'#ffd36b',qc:QC[QC_ME.i][1]}],k:G.k}}catch(_){}}return}return D0.apply(this,arguments)}}
{const T0=drawChTags;drawChTags=function(c){const C=CH_TAGS;const bubbles=C?C.tags.filter(t=>t.qc).map(t=>({cx:t.cx,y:t.y,qc:t.qc})):[],k=C?C.k:1;T0.apply(this,arguments);if(!bubbles.length)return;
  c.save();const fs=Math.max(10,Math.round(6.5*k));c.font=`${fs}px Jua,sans-serif`;c.textAlign='center';c.textBaseline='middle';const lh=fs+10;
  const PL=[];bubbles.sort((a,b)=>b.y-a.y);for(const b of bubbles){const tw=Math.ceil(c.measureText(b.qc).width)+14;let cx=Math.max(tw/2+4,Math.min(c.canvas.width-tw/2-4,b.cx));let y=b.y-Math.round(8*k)-lh-fs;for(let g=0;g<8;g++){if(!PL.some(r=>Math.abs(r.cx-cx)<(r.w+tw)/2+3&&Math.abs(r.y-y)<lh+3))break;y-=lh+4}PL.push({cx,y,w:tw});
    c.fillStyle='rgba(0,0,0,.25)';c.fillRect(Math.round(cx-tw/2)+2,Math.round(y)+2,tw,lh);c.fillStyle='#fff';if(c.roundRect){c.beginPath();c.roundRect(Math.round(cx-tw/2),Math.round(y),tw,lh,6);c.fill()}else c.fillRect(Math.round(cx-tw/2),Math.round(y),tw,lh);
    c.beginPath();c.moveTo(b.cx-4,y+lh-1);c.lineTo(b.cx+4,y+lh-1);c.lineTo(b.cx,y+lh+5);c.closePath();c.fill();c.fillStyle='#1b1f2b';c.fillText(b.qc,Math.round(cx),Math.round(y+lh/2+1))}
  c.restore()}}
$('qcBtn').addEventListener('click',qcOpen);
$('qcPop').addEventListener('click',e=>{const b=e.target.closest('[data-qc]');if(b){qcSend(+b.dataset.qc);return}if(e.target.id==='qcPop'||e.target.closest('#qcX'))$('qcPop').hidden=true});
