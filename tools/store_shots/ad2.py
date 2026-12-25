from shots import *
import json
build('/home/claude/s2/s2.html',False,"window.__E=s=>eval(s);")
AD="""window.AndroidAds={isAvailable:()=>true,bannerH:()=>window.__bh||64,setBanner(v){window.__bon=v;let d=document.getElementById('__bn');if(!d){d=document.createElement('div');d.id='__bn';d.style.cssText='position:fixed;left:0;right:0;bottom:0;background:rgba(230,30,30,.55);z-index:99999;pointer-events:none;color:#fff;text-align:center;font:20px sans-serif';d.textContent='AD';document.body.appendChild(d)}d.style.height=(window.__bh||64)+'px';d.style.display=v?'block':'none'},rewardedReady:()=>true,showRewarded(){}};"""
CHK="""()=>{const vh=innerHeight,lim=vh-(window.__bh||64);
document.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e);if(/auto|scroll/.test(s.overflowY)&&e.scrollHeight>e.clientHeight+1)e.scrollTop=1e6});
const bad=[];document.querySelectorAll('body *').forEach(e=>{if(e.id==='__bn'||e.closest('#__bn')||!e.getClientRects().length)return;const isb=/^(BUTTON|INPUT|SELECT|TEXTAREA|A)$/.test(e.tagName),tx=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!isb&&!tx)return;
if(e.id==='act'&&window.__bon)return;const s=getComputedStyle(e);if(s.visibility==='hidden'||+s.opacity===0)return;let r=e.getBoundingClientRect(),b=r.bottom,t=r.top;for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const q=getComputedStyle(p);if(q.overflowY!=='visible'){const k=p.getBoundingClientRect();b=Math.min(b,k.bottom);t=Math.max(t,k.top)}}
if(b-t<3||b<=lim+1||t>=vh||r.right<0||r.left>innerWidth)return;const x=Math.min(innerWidth-2,Math.max(2,(r.left+r.right)/2)),y=Math.min(vh-1,Math.max(lim+1,t+1,b-3));const h=document.elementFromPoint(x,y);if(!h||!(h===e||e.contains(h)||h.contains(e)))return;
let sc=e.closest('.modal,.sheet,.menu,[id$=Screen],[id$=Modal]');bad.push((sc?sc.id:'')+' > '+(e.id||e.className||e.tagName)+' "'+(e.innerText||'').slice(0,18).replace(/\\n/g,' ')+'" 넘침 '+Math.round(b-lim))});return [bad.length,bad.slice(0,6),window.__bon]}"""
HIDE="for(const i of ['techPage','myCard','tpDet','rkProf','kitGame'])$(i).hidden=true;for(const e of document.querySelectorAll('.sheet,.modal'))e.hidden=true;$('menu').hidden=false;"
L=[('게시판',"openBoard();$('brdRule').hidden=true"),('글쓰기',"openBoard();$('brdRule').hidden=true;bdForm();$('brdRule').hidden=true;$('brdForm').hidden=false"),('스킬','openTech()'),('카드',"openTech('card')"),('카드상세',"openTech();document.querySelector('#techPage [data-tid],#techPage .tpNode,#techPage [data-t]')?.click()"),('내정보','myCard()'),('얼음대',"openShop();[...document.querySelectorAll('#shopScreen button')].find(b=>/낚싯대/.test(b.innerText)).click()"),('회2',"openKitchen();kgStart('sash')"),('튀김',"openKitchen();kgStart('fry')"),('채비',"$('baitModal').hidden=false"),('낚시중',"$('menu').hidden=true;goPoint('bs_mr');$('menu').hidden=true;$('spotScreen').hidden=true;document.body.classList.add('fs')"),('이벤트',"$('evModal').hidden=false")]
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw,vh,bh in((360,640,57),(392,850,61),(412,915,64)):
        pg=b.new_page(viewport={'width':vw,'height':vh});route(pg);pg.add_init_script(AD+f"window.__bh={bh};");er=[];pg.on('pageerror',lambda e:er.append(str(e)[:120]))
        pg.goto('file:///tmp/st/pv.html');pg.wait_for_timeout(3500);E(pg,SV);clr(pg);S=[]
        for n,c in L:
            try:
                E(pg,HIDE+"try{homPaint()}catch(e){};"+(c or '0')+";0")
            except Exception as x:print(vw,n,'ERR',str(x)[:140]);continue
            pg.wait_for_timeout(1300);r=pg.evaluate(CHK);pg.wait_for_timeout(150);f=f'/tmp/st/raw/bd{vw}_{n}.png';pg.screenshot(path=f);S.append((n,f));print(vw,n,'OK' if not r[0] else r[:2],'' if r[2] else '배너 안 뜸')
            if c.find('kgStart')>=0:E(pg,"$('kitGame').hidden=true;0")
        W=Image.new('RGB',(6*250,2*int(245*vh/vw)+10))
        for i,(n,f) in enumerate(S):W.paste(Image.open(f).convert('RGB').resize((245,int(245*vh/vw))),(250*(i%6),(i//6)*(int(245*vh/vw)+10)))
        W.save(f'/tmp/st/bd{vw}.png');print('errors',er[:4]);pg.close()
