from h import *
import os
os.makedirs('/tmp/st/raw',exist_ok=True)
SV="""save.nick='바다친구';save.pts=5230;save.owned&&0;save.coins=48200;save.lv&&0;save.kitNews=1;save.kitTut={grill:1,fry:1,sash:1};howtoShown=true;save.dex=save.dex||{};FISH.filter(f=>!f.boss).slice(0,46).forEach(f=>{save.dex[f.id]=save.dex[f.id]||{n:3,max:f.max*.7,best:f.max*.7}});save.ice=[{id:'cd',w:3.2},{id:'gd',w:.6},{id:'ur',w:1.1},{id:'gw',w:2.1}].filter(o=>FISH.find(f=>f.id===o.id));save.look='vacation';save.pet='cat';save.petOn=1;save.pets=save.pets||{};save.pets.cat=save.pets.cat||1;WX_OVERRIDE='clear';WX=weather();try{renderSide()}catch(e){};0"""
build('/home/claude/s2/s2.html',False,"window.__E=s=>eval(s);")
def page(b,hh,mo=11,d=27):
    pg=b.new_page(viewport={'width':392,'height':640},device_scale_factor=2.5);route(pg)
    pg.add_init_script("(()=>{const D=Date,off=Date.UTC(2026,%d,%d,%d,20)-D.now();class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=FD})()"%(mo,d,hh-9))
    pg.on('pageerror',lambda e:print('E',e));pg.goto('file:///tmp/st/pv.html');pg.wait_for_timeout(3500);E(pg,SV);clr(pg);return pg
def E(pg,s):return pg.evaluate("s=>window.__E(s)",s)
def clr(pg):pg.evaluate(H+";for(const i of ['toast','attPop','evtModal'])document.getElementById(i)&&(document.getElementById(i).hidden=true)")
def go(pg,pt):
    E(pg,f"goPoint('{pt}');$('menu').hidden=true;$('spotScreen').hidden=true;document.body.classList.add('fs');WX_OVERRIDE='clear';WX=weather();renderSpot();0");pg.wait_for_timeout(2500);clr(pg)
def cast(pg,till='wait'):
    r=pg.evaluate("(()=>{const r=document.getElementById('act').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()")
    pg.mouse.click(*r);pg.wait_for_timeout(700);pg.mouse.click(*r)
    for i in range(400):
        if E(pg,'st')==till:break
        pg.wait_for_timeout(80)
    print(till,E(pg,'st'));return r
def shot(pg,n):clr(pg);pg.wait_for_timeout(150);pg.screenshot(path=f'/tmp/st/raw/{n}.png')
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=page(b,14);E(pg,"$('menu').hidden=true;openSpots();0");pg.wait_for_timeout(900);pg.evaluate("document.getElementById('hotBar').style.display='none'");shot(pg,1)
    E(pg,"$('spotScreen').hidden=true;0")
    go(pg,'jj_ih');cast(pg);pg.wait_for_timeout(1500);shot(pg,'jeju')
    pg.close();pg=page(b,14)
    go(pg,'jj_ms');r=cast(pg,'bite');shot(pg,'boatbite');E(pg,"fish=FISH.find(f=>f.id==='by');fw=9.4;0");pg.mouse.click(*r);pg.wait_for_timeout(100)
    pg.mouse.move(*r);pg.mouse.down();pg.wait_for_timeout(900);shot(pg,'boatfight');print(E(pg,'st'))
    E(pg,"fish=FISH.find(f=>f.id==='by');fw=7.4;finish(true);0")
    pg.mouse.up();pg.wait_for_timeout(2600);pg.mouse.click(196,200);pg.wait_for_timeout(1500);shot(pg,'catch');print(pg.evaluate("document.getElementById('res').innerText")[:120])
    pg.close();pg=page(b,20)
    go(pg,'hg_sr');cast(pg);pg.wait_for_timeout(1500);shot(pg,'hangang')
    pg.close();pg=page(b,16)
    go(pg,'yd_jwa');cast(pg,'bite');pg.wait_for_timeout(450);shot(pg,'yedang')
    E(pg,"openKitchen();KIT_SEL=0;kitDraw();0");pg.wait_for_timeout(700);shot(pg,'kit');E(pg,"kgStart('grill');0");pg.wait_for_timeout(5200);shot(pg,'grill')
    E(pg,"$('kitGame').hidden=true;$('kitScreen').hidden=true;save.region='busan';goPoint('bs_mr');openInv();0");pg.wait_for_timeout(700);shot(pg,'inv')
  import glob
  L=sorted(glob.glob('/tmp/st/raw/*.png'));print(L);S=[Image.open(f).convert('RGB').resize((368,600)) for f in L];W=Image.new('RGB',(376*5,1216));
  for i,x in enumerate(S):W.paste(x,(376*(i%5),608*(i//5)))
  W.save('/tmp/st/raw.jpg')
