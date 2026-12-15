import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2_test.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("""()=>{document.getElementById('mPlay').click();document.querySelectorAll('.modal').forEach(e=>e.hidden=true);
          document.querySelector('[data-gopoint=bs_mr]').click()}""")
        await pg.wait_for_timeout(4500)
        await pg.evaluate("""()=>{const H=window.__CH;document.querySelectorAll('.modal').forEach(e=>e.hidden=true);
          H.RK.auth=H.RK.auth||{};H.RK.auth.uid='me';H.CH.key='busan/bs_mr';H.CH.r='busan';H.CH.p='bs_mr';H.CH.n=1;H.CH.seat=0;H.CH.es={close(){}};H.CH.esT=Date.now();H.CH.beatT=Date.now()+9e9;
          const now=Date.now(),L=['vet','captain','knit','vacation','camper','dino','pirate'],N=['갯바위왕','오징어부자','바다곰','초보낚시','민락토박이','고래사냥','물때장인'],S=['wait','bite','wait','fight','idle','wait','wait'];
          const m={};L.forEach((l,i)=>m['u'+i]={nick:N[i],look:l,pk:i==2?'cat':(i==5?'penguin':''),seat:i+1,st:S[i],t:now});
          H.CH.tree={m};H.chChanged()}""")
        await pg.wait_for_timeout(1500)
        print(await pg.evaluate("[window.__dc,window.__de,window.__d1,window.__d2]"))
        print(await pg.evaluate("()=>{const c=document.createElement('canvas');c.width=200;c.height=400;try{window.__CH.dcp(c.getContext('2d'),200,400);return 'ok'}catch(e){return String(e)}}"))
        await pg.screenshot(path='ch_test.png')
        print(await pg.evaluate("document.getElementById('spotChip').textContent"))
        print(errs[:5] or 'no errors'); await b.close()
asyncio.run(main())
