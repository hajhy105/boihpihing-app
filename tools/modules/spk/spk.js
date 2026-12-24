/*SPK-JS*/
/* 게임 선택창 (12/25): 휴대폰 기본 목록은 항목이 많으면 화면을 다 덮고 닫기 버튼이 없어서, 가운데 창으로 바꿈 */
const SPK={sel:null};
function spkGroups(sel){const O=[...sel.options].map(o=>({v:o.value,t:o.textContent,g:o.parentElement.tagName==='OPTGROUP'?o.parentElement.label:''}));
 if(sel.id==='wxRegion'){const by=v=>WX_REGIONS.find(r=>r.id===v)||{};return['서해','남해','동해','제주','민물'].map(z=>[z,O.filter(o=>(by(o.v).fresh?'민물':by(o.v).sea)===z)])}
 const m=new Map();for(const o of O){if(!m.has(o.g))m.set(o.g,[]);m.get(o.g).push(o)}return[...m]}
function spkClose(){const w=$('spkBox');if(w)w.hidden=true;SPK.sel=null}
function spkOpen(sel,title){let w=$('spkBox');if(!w){w=document.createElement('div');w.id='spkBox';w.hidden=true;w.innerHTML='<div class="spkIn" role="dialog" aria-modal="true"><div class="spkH"><b></b><button type="button" class="spkX" aria-label="닫기">✕</button></div><div class="spkL"></div><button type="button" class="spkC">닫기</button></div>';document.body.appendChild(w);
  w.addEventListener('click',e=>{const b=e.target.closest('[data-spk]');if(b&&SPK.sel){const s=SPK.sel;try{sfx.click()}catch(x){}s.value=b.dataset.spk;spkClose();s.dispatchEvent(new Event('change',{bubbles:true}));spkSync();return}
   if(e.target===w||e.target.closest('.spkX,.spkC')){try{sfx.click()}catch(x){}spkClose()}})}
 SPK.sel=sel;w.querySelector('.spkH b').textContent=title;w.querySelector('.spkL').innerHTML=spkGroups(sel).filter(g=>g[1].length).map(([g,L])=>`<div class="spkG">${g?`<i>${esc(g)}</i>`:''}<div>${L.map(o=>`<button type="button" data-spk="${esc(o.v)}" class="${o.v===sel.value?'on':''}">${esc(o.t)}</button>`).join('')}</div></div>`).join('');
 w.hidden=false;const on=w.querySelector('.on'),L=w.querySelector('.spkL');L.scrollTop=0;if(on)L.scrollTop=Math.max(0,on.offsetTop-L.offsetTop-L.clientHeight/2)}
const SPK_T={wxRegion:'📍 날씨 지역 고르기',rankFish:'🐟 어종 고르기',rankEvt:'🏆 이벤트 고르기'};
function spkSync(){for(const id in SPK_T){const s=$(id);if(!s)continue;let b=s.nextElementSibling;if(!b||!b.classList.contains('spkB')){b=document.createElement('button');b.type='button';b.className='spkB';b.addEventListener('click',()=>{if(s.disabled||!s.options.length)return;try{sfx.click()}catch(x){}spkOpen(s,SPK_T[id])});s.after(b);s.classList.add('spkHid');s.tabIndex=-1}
  const o=s.options[s.selectedIndex],t=(o?o.textContent:'고르기')+' ▾';if(b.textContent!==t)b.textContent=t;if(b.disabled!==s.disabled)b.disabled=s.disabled}}
spkSync();setInterval(()=>{if(!document.hidden&&(!$('setModal').hidden||!$('rankScreen').hidden))spkSync()},300);
{const o=window.appBack;window.appBack=()=>{const w=$('spkBox');if(w&&!w.hidden){spkClose();return true}return o?o():false}}
document.addEventListener('keydown',e=>{if(e.key==='Escape')spkClose()});
/*/SPK-JS*/
