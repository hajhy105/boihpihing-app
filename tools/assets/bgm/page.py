songs=open('songs.js').read()
html='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>첫 화면 배경음악 후보</title><style>
body{margin:0;background:#0b1a2c;color:#f4f1e8;font-family:system-ui,-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif}
main{max-width:520px;margin:0 auto;padding:20px 16px 40px}h1{font-size:22px;margin:4px 0 4px}p.lead{color:#a9b8c8;margin:0 0 18px;font-size:14px;line-height:1.5}
.s{display:flex;align-items:center;gap:12px;background:#14283f;border:2px solid #2a4566;border-radius:10px;padding:12px;margin:0 0 10px}
.s.on{border-color:#ffd23f;background:#1c3350}.s b{display:block;font-size:17px}.s small{color:#a9b8c8;font-size:13px}
.s button{flex:none;width:54px;height:54px;border-radius:50%;border:2px solid #f4f1e8;background:#ffd23f;color:#0b1a2c;font-size:22px;cursor:pointer}
.s.cur button{background:#8fa3b8}.row{display:flex;gap:8px;align-items:center;margin:16px 0 0;color:#a9b8c8;font-size:14px}
.row label{display:flex;gap:6px;align-items:center}
</style></head><body><main><h1>🎵 첫 화면 배경음악 후보</h1>
<p class="lead">▶ 를 누르면 게임과 똑같은 방식(직접 합성한 8비트 소리 + 파도 소리)으로 재생돼요. 마음에 드는 곡의 글자(A·B·C·D)를 알려 주세요.</p>
<div id="list"></div>
<div class="row"><label><input type="checkbox" id="night"> 밤 버전(느리고 부드럽게)으로 듣기</label></div>
</main><script>
'''+songs+r'''
let ac,musicG,delay,noiseBuf,timer=null,nextT=0,step=0,cur=null,waveSrc=null;
const midi=n=>440*Math.pow(2,(n-69)/12);
function init(){if(ac)return;ac=new (window.AudioContext||window.webkitAudioContext)();const master=ac.createGain();master.gain.value=.9;master.connect(ac.destination);
 musicG=ac.createGain();musicG.gain.value=1;musicG.connect(master);delay=ac.createDelay(1);delay.delayTime.value=.33;const fb=ac.createGain();fb.gain.value=.28;const dl=ac.createGain();dl.gain.value=.35;
 delay.connect(fb);fb.connect(delay);delay.connect(dl);dl.connect(musicG);noiseBuf=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate);const d=noiseBuf.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}
function tone(dest,{f=440,f2=null,type='square',t=0,dur=.1,vol=.2,a=.005,r=null}){const t0=ac.currentTime+t,o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f,t0);if(f2)o.frequency.exponentialRampToValueAtTime(Math.max(20,f2),t0+dur);
 g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+a);g.gain.exponentialRampToValueAtTime(.0001,t0+(r??dur));o.connect(g);g.connect(dest);o.start(t0);o.stop(t0+(r??dur)+.05);return g}
function noise(dest,{t=0,dur=.2,vol=.2,type='lowpass',f=1200,q=1,a=.005}){const t0=ac.currentTime+t,s=ac.createBufferSource(),fl=ac.createBiquadFilter(),g=ac.createGain();s.buffer=noiseBuf;fl.type=type;fl.frequency.value=f;fl.Q.value=q;
 g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+a);g.gain.exponentialRampToValueAtTime(.0001,t0+dur);s.connect(fl);fl.connect(g);g.connect(dest);s.start(t0,Math.random());s.stop(t0+dur+.05)}
function waves(){if(waveSrc)return;waveSrc=ac.createBufferSource();waveSrc.buffer=noiseBuf;waveSrc.loop=true;const fl=ac.createBiquadFilter();fl.type='lowpass';fl.frequency.value=420;const g=ac.createGain();g.gain.value=.05;
 const lfo=ac.createOscillator(),lg=ac.createGain();lfo.frequency.value=.11;lg.gain.value=.04;lfo.connect(lg);lg.connect(g.gain);waveSrc.connect(fl);fl.connect(g);g.connect(musicG);waveSrc.start();lfo.start()}
const CQ={M:[0,4,7],m:[0,3,7],M7:[0,4,7,11],m7:[0,3,7,10],'7':[0,4,7,10]};
const deg=(sg,d)=>{const n=sg.sc.length,o=Math.floor(d/n),i=((d%n)+n)%n;return sg.root+o*12+sg.sc[i]};
function sched(){const sg=CANDS[cur];if(!sg)return;const N=document.getElementById('night').checked,bpm=sg.bpm*(N?.86:1),sp=60/bpm/4;
 while(nextT<ac.currentTime+.25){const nb=sg.mel.length,bar=Math.floor(step/16)%nb,s=step%16,d=sg.mel[bar][s],sw=(s%2)?(sg.sw||0)*sp:0,t=Math.max(0,nextT-ac.currentTime+sw);
  const C=sg.ch[bar%sg.ch.length],cr=C[0],cq=CQ[C[1]]||CQ.M;
  if(d>-9){const m=deg(sg,d),pl=sg.pl&&!N,g=tone(musicG,{f:midi(m),type:N&&sg.lead==='square'?'triangle':sg.lead,t,dur:pl?sp*.9:sp*1.8,vol:sg.lv*(N?1.15:1),a:.01,r:pl?sp*1.6:sp*(N?3.4:2.4)});if(g)g.connect(delay)}
  const bc=sg.bp[s];if(bc&&bc!=='0'){const b=cr+(bc==='2'?12:bc==='3'?7:0);tone(musicG,{f:midi(b),type:'triangle',t,dur:sp*2.5,vol:N?.06:.075,a:.01,r:sp*3})}
  if(sg.pad&&s===0)for(const iv of cq)tone(musicG,{f:midi(cr+12+iv),type:'triangle',t,dur:sp*16,vol:.014,a:sp*2,r:sp*15});
  if(sg.strum&&sg.strum[s]==='1'&&!N)cq.forEach((iv,k)=>tone(musicG,{f:midi(cr+24+iv),type:'triangle',t:t+k*.018,dur:sp*1.2,vol:.018,a:.004,r:sp*1.8}));
  if(sg.arp&&!N){const iv=cq[s%cq.length]+(Math.floor(s/cq.length)%2?12:0);tone(musicG,{f:midi(cr+24+iv),type:'square',t,dur:sp*.7,vol:.012,a:.003,r:sp*.9})}
  if(!N){if(sg.kick&&sg.kick[s]==='1')tone(musicG,{f:120,f2:45,type:'sine',t,dur:.12,vol:.11});if(sg.sn&&sg.sn[s]==='1')noise(musicG,{t,dur:.09,vol:.045,type:'bandpass',f:1900,q:.8});if(sg.hat&&sg.hat[s]==='1')noise(musicG,{t,dur:.03,vol:.02,type:'highpass',f:7000})}
  else if(s===0&&bar%2===0)noise(musicG,{t,dur:.05,vol:.012,type:'highpass',f:6000});
  nextT+=sp;step++}}
function play(k){init();if(ac.state==='suspended')ac.resume();waves();if(cur===k){stop();return}cur=k;step=0;nextT=ac.currentTime+.1;if(!timer)timer=setInterval(sched,60);draw()}
function stop(){cur=null;if(timer){clearInterval(timer);timer=null}draw()}
function draw(){document.getElementById('list').innerHTML=Object.entries(CANDS).map(([k,s])=>`<div class="s ${k==='cur'?'cur':''} ${cur===k?'on':''}"><button type="button" onclick="play('${k}')" aria-label="${s.name} 재생">${cur===k?'■':'▶'}</button><div><b>${s.name}</b><small>${s.sub} · ${s.bpm} BPM</small></div></div>`).join('')}
draw();
</script></body></html>'''
open('title_preview.html','w').write(html)
