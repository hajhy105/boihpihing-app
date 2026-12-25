from shots import *
s=open('/home/claude/s2/preview_card.html').read()
a="try{drawFish(g,0,0,Math.min(680,cm*10),f)}catch(e){}";assert a in s
s=s.replace(a,"try{const t=document.createElement('canvas');fishCanvas(t,f,false,120,60);g.imageSmoothingEnabled=false;const w=Math.min(640,330+cm*4),h=w*t.height/t.width;g.drawImage(t,-w/2,-h/2-150,w,h)}catch(e){console.warn(e)}")
s=s.replace("g.fillText('미리보기 예시 사진',16,30);","").replace("g.fillStyle='rgba(0,0,0,.45)';g.fillRect(0,0,960,44);","").replace("g.fillRect(120,600,720,34)","g.fillRect(120,500,720,34)").replace("g.fillRect(x,600,2","g.fillRect(x,500,2").replace("x-8,630","x-8,530")
s=s.replace("window.SMELT_FORCE=1;window.EVT_FORCE='ice';","")
open('/tmp/st/src2.html','w').write(s);build('/tmp/st/src2.html',False,"window.__E=s=>eval(s);")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=page(b,14);E(pg,"save.brdOk=2;0");pg.evaluate("[...document.querySelectorAll('#s2Bar button')].find(b=>/게시판/.test(b.innerText)).click()");pg.wait_for_timeout(2500)
    print(pg.evaluate("(()=>{const e=document.getElementById('brdScreen');e.scrollTop=120;return e.scrollTop})()"));pg.wait_for_timeout(1200);shot(pg,'board')
    pg.close();pg=page(b,14);go(pg,'bs_mr');cast(pg);E(pg,'waitT=999;0');pg.wait_for_timeout(5500)
    E(pg,"(()=>{const m=CH.tree.m;for(const k in m){m[k].stT=Date.now()+9e5;if(m[k].st==='idle'||m[k].st==='cast'||m[k].st==='result')m[k].st='wait'}m.demo2.st='fight';m.demo4.st='bite';return 0})()")
    pg.wait_for_timeout(2500)
    for n in(0,1):
        E(pg,"(()=>{const m=CH.tree.m,t=Date.now(),s=(k,i)=>{m[k].qc=i;m[k].qt=t+i};for(const k in m){m[k].qc=0;m[k].qt=t}s('demo3',0);s('demo5',9);s('demo6',12);if(%d)for(const k of['demo0','demo1','demo2','demo4'])m[k].qt=window.__qt0;else window.__qt0=t;return 0})()"%n);pg.wait_for_timeout(1500)
    pg.wait_for_timeout(200);shot(pg,'together');pg.close()
    build('/home/claude/s2/s2.html',False,"window.__E=s=>eval(s);")
    pg=page(b,14,11,29);E(pg,"$('menu').hidden=true;openSpots();0");pg.wait_for_timeout(900);pg.evaluate("document.getElementById('hotBar').style.display='none'");E(pg,"krFit();0");pg.wait_for_timeout(300);shot(pg,1)
