/* 12/23 이름표·이모티콘 말풍선을 화면 글씨(DOM)로: 도트 캔버스를 키울 때 생기는 흐림 없이 선명하게 */
const TAGL={el:null,pool:[],used:0,frame:0,drawn:-1};
function tagLayer(){if(TAGL.el)return TAGL.el;const d=document.createElement('div');d.id='chTagLayer';d.style.cssText='position:fixed;left:0;top:0;width:0;height:0;pointer-events:none;z-index:3';document.body.appendChild(d);TAGL.el=d;return d}
function tagEl(i){const L=tagLayer();while(TAGL.pool.length<=i){const e=document.createElement('div');e.className='chTag';e.innerHTML='<b></b><i></i>';L.appendChild(e);TAGL.pool.push(e)}return TAGL.pool[i]}
drawChTags=function(c){if(!CH_TAGS)return;const{tags,k}=CH_TAGS;CH_TAGS=null;const cv=c.canvas,r=cv.getBoundingClientRect();
  /* 캔버스에 걸린 변환(배율·배 흔들림) 반영 */
  let ox=0,oy=0,sc=1;try{const tf=c.getTransform();sc=tf.a||1;ox=tf.e/sc;oy=tf.f/sc}catch(e){}const S=r.width/cv.width*sc;
  const fs=Math.max(11,Math.round(5.5*k*S*.82)),lh=fs+8,placed=[];
  tags.sort((a,b)=>b.y-a.y||a.cx-b.cx);let n=0;
  for(const t of tags){const cx=r.left+(t.cx+ox)*S,y0=r.top+(t.y+oy)*S;const tw=t.nm.length*fs*.92+14;let y=y0-lh;
    for(let g=0;g<6;g++){if(!placed.some(p=>Math.abs(p.cx-cx)<(p.w+tw)/2+2&&Math.abs(p.y-y)<lh))break;y-=lh}placed.push({cx,y,w:tw});
    const e=tagEl(n++),b=e.firstChild,q=e.lastChild;b.textContent=t.nm;b.style.cssText=`font-size:${fs}px;line-height:${lh-4}px;background:${t.bg||'rgba(10,14,28,.72)'};color:${t.col||'#fff'}`;
    if(t.qc){q.textContent=t.qc;q.style.display='block';q.style.fontSize=Math.round(fs*1.6)+'px'}else q.style.display='none';
    e.style.transform=`translate(${Math.round(cx)}px,${Math.round(y)}px) translate(-50%,-50%)`;e.style.display='flex'}
  for(let i=n;i<TAGL.pool.length;i++)TAGL.pool[i].style.display='none';TAGL.drawn=TAGL.frame};
{const R1=render;render=function(){TAGL.frame++;R1.apply(this,arguments);if(TAGL.drawn!==TAGL.frame)for(const e of TAGL.pool)e.style.display='none'}}
