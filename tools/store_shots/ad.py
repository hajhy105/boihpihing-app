from shots import *
import json
build('/home/claude/s2/s2.html',False,"window.__E=s=>eval(s);")
AD="""window.AndroidAds={isAvailable:()=>true,bannerH:()=>window.__bh||64,setBanner(v){window.__bon=v;let d=document.getElementById('__bn');if(!d){d=document.createElement('div');d.id='__bn';d.style.cssText='position:fixed;left:0;right:0;bottom:0;background:rgba(230,30,30,.55);z-index:99999;pointer-events:none;color:#fff;text-align:center;font:20px sans-serif';d.textContent='AD';document.body.appendChild(d)}d.style.height=(window.__bh||64)+'px';d.style.display=v?'block':'none'},rewardedReady:()=>true,showRewarded(){}};"""
CHK="""()=>{const vh=innerHeight,lim=vh-(window.__bh||64);
document.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e);if(/auto|scroll/.test(s.overflowY)&&e.scrollHeight>e.clientHeight+1)e.scrollTop=1e6});
const bad=[];document.querySelectorAll('body *').forEach(e=>{if(e.id==='__bn'||e.closest('#__bn')||!e.getClientRects().length)return;const isb=/^(BUTTON|INPUT|SELECT|TEXTAREA|A)$/.test(e.tagName),tx=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!isb&&!tx)return;
const s=getComputedStyle(e);if(s.visibility==='hidden'||+s.opacity===0)return;let r=e.getBoundingClientRect(),b=r.bottom,t=r.top;for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement){const q=getComputedStyle(p);if(q.overflowY!=='visible'){const k=p.getBoundingClientRect();b=Math.min(b,k.bottom);t=Math.max(t,k.top)}}
if(b-t<3||b<=lim+1||t>=vh||r.right<0||r.left>innerWidth)return;const x=Math.min(innerWidth-2,Math.max(2,(r.left+r.right)/2)),y=Math.min(vh-1,Math.max(lim+1,t+1,b-3));const h=document.elementFromPoint(x,y);if(!h||!(h===e||e.contains(h)||h.contains(e)))return;
let sc=e.closest('.modal,.sheet,.menu,[id$=Screen],[id$=Modal]');bad.push((sc?sc.id:'')+' > '+(e.id||e.className||e.tagName)+' "'+(e.innerText||'').slice(0,18).replace(/\\n/g,' ')+'" 넘침 '+Math.round(b-lim))});return [bad.length,bad.slice(0,6),window.__bon]}"""
HIDE="for(const e of document.querySelectorAll('.sheet,.modal'))e.hidden=true;$('menu').hidden=false;"
L=[('첫화면',''),('지도','openSpots()'),('민물지도',"openSpots();[...document.querySelectorAll('#spotScreen button')].find(b=>/민물/.test(b.innerText)).click()"),('지역','openSpots();save.region="jeju";KRM.reg="jeju";KRM.view="spots";openSpots()'),('상점','openShop()'),('장비','openInv()'),('도감','openDex()'),('주방','openKitchen()'),('굽기',"openKitchen();kgStart('grill')"),('회',"openKitchen();kgStart('sash')"),('게시판','openBoard()'),('글쓰기',"openBoard();$('brdForm').hidden=false"),('게시판규칙',"openBoard();$('brdRule').hidden=false"),('랭킹','openRank()'),('친구','openFriends()'),('공지','openNotices()'),('우편','openMail()'),('설정','openSet()'),('게임방법','openHow()'),('닉네임','openNick()'),('스킬',"openInv();openTech()"),('퀘스트',"$('questModal').hidden=false"),('어장',"$('aqScreen').hidden=false")]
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
            pg.wait_for_timeout(1300);r=pg.evaluate(CHK);pg.wait_for_timeout(150);f=f'/tmp/st/raw/ad{vw}_{n}.png';pg.screenshot(path=f);S.append((n,f));print(vw,n,'OK' if not r[0] else r[:2],'' if r[2] else '배너 안 뜸')
            if c.find('kgStart')>=0:E(pg,"$('kitGame').hidden=true;0")
        W=Image.new('RGB',(12*250,2*int(245*vh/vw)+10))
        for i,(n,f) in enumerate(S):W.paste(Image.open(f).convert('RGB').resize((245,int(245*vh/vw))),(250*(i%12),(i//12)*(int(245*vh/vw)+10)))
        W.save(f'/tmp/st/ad{vw}.png');print('errors',er[:4]);pg.close()
