/* 게시판 글쓰기 콤보박스 통일 (12/17): 기기 기본 목록(select·datalist)은 폴더블·기종마다 모양이 다르고 잔상이 남아서,
   지역·어종·시간·물때·실제 포인트를 모두 같은 모양의 직접 그린 목록으로 */
const CBX_SEL='#brdForm select';
function cbxText(sel){const o=sel.options[sel.selectedIndex];return o?o.textContent:''}
function cbxSync(root){(root||document).querySelectorAll(CBX_SEL).forEach(sel=>{let b=sel.nextElementSibling;
  if(!b||!b.classList.contains('cbxBtn')){b=document.createElement('button');b.type='button';b.className='cbxBtn';sel.after(b);sel.classList.add('cbxHid')}
  const t=cbxText(sel);b.textContent=t||'-';b.classList.toggle('ph',!sel.value||/고르기|모름|^-$/.test(t))})}
function cbxClose(){document.querySelectorAll('.cbxPanel.open').forEach(p=>{p.classList.remove('open');p.hidden=true});document.querySelectorAll('.cbxBtn.on,.bfL input.on').forEach(b=>b.classList.remove('on'))}
function cbxHost(el){const L=el.closest('.bfL');const row=L&&L.parentElement.classList.contains('bfRow')?L.parentElement:L;return row}
function cbxPanelFor(host){let p=host.nextElementSibling;if(!p||!p.classList.contains('cbxPanel')||p.id==='bfPts'){p=document.createElement('div');p.className='cbxPanel';p.hidden=true;host.after(p)}return p}
function cbxOpen(sel){const b=sel.nextElementSibling,host=cbxHost(sel),p=cbxPanelFor(host);const was=p.classList.contains('open')&&p.__sel===sel;cbxClose();if(was)return;
  p.__sel=sel;p.innerHTML=[...sel.options].map((o,i)=>`<button type="button" class="cbxOpt${i===sel.selectedIndex?' sel':''}" data-cbxi="${i}">${esc(o.textContent)}</button>`).join('');
  p.hidden=false;p.classList.add('open');b.classList.add('on');const s=p.querySelector('.sel');if(s)p.scrollTop=Math.max(0,s.offsetTop-p.clientHeight/2+s.offsetHeight/2);
  const r=p.getBoundingClientRect();if(r.bottom>innerHeight-8)p.scrollIntoView({block:'nearest',behavior:'smooth'})}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.cbxBtn');if(b){e.preventDefault();cbxOpen(b.previousElementSibling);return}
  const o=e.target.closest&&e.target.closest('.cbxOpt');if(o){const p=o.closest('.cbxPanel'),sel=p.__sel;sel.selectedIndex=+o.dataset.cbxi;sel.dispatchEvent(new Event('change',{bubbles:true}));cbxClose();cbxSync();return}});
document.addEventListener('pointerdown',e=>{if(!e.target.closest)return;if(e.target.closest('.cbxPanel,.cbxBtn,#brdForm [name=pt]'))return;cbxClose()},true);
document.addEventListener('change',e=>{if(e.target.matches&&e.target.matches(CBX_SEL))requestAnimationFrame(()=>cbxSync())});
document.addEventListener('reset',e=>{if(e.target.id==='brdForm')requestAnimationFrame(()=>cbxSync())},true);
{const o=bdForm;bdForm=function(){const r=o.apply(this,arguments);try{cbxClose();cbxSync()}catch(e){}return r}}
{const o=bdPtList;bdPtList=function(){const r=o.apply(this,arguments);try{cbxSync()}catch(e){}return r}}
try{new MutationObserver(()=>cbxSync()).observe($('brdForm'),{childList:true,subtree:true,attributes:false})}catch(e){}
/* 실제 포인트 칸도 같은 목록 모양으로: 누르면 목록, 글자를 치면 맞는 것만 */
{const o=bdPtSug;bdPtSug=function(){o.apply(this,arguments);const el=$('bfPts'),inp=$('brdForm').querySelector('[name=pt]');if(!el)return;
  el.classList.add('cbxPanel');el.querySelectorAll('[data-bfpt]').forEach(b=>{b.classList.add('cbxOpt');b.classList.toggle('sel',b.dataset.bfpt===inp.value)});
  if(!el.hidden){document.querySelectorAll('.cbxPanel.open').forEach(p=>{if(p!==el){p.classList.remove('open');p.hidden=true}});document.querySelectorAll('.cbxBtn.on').forEach(b=>b.classList.remove('on'));el.classList.add('open')}
  inp.classList.toggle('on',!el.hidden)}}
