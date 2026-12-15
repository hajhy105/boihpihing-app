import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
O='/home/claude/store3/'
async def go(pg,reg,pt):
    await pg.evaluate(H+f";openSpots();document.querySelector('[data-water=fresh]')&&document.querySelector('[data-water=fresh]').click()")
    await pg.wait_for_timeout(300)
    await pg.evaluate(f"document.querySelector('[data-region={reg}]').click()"); await pg.wait_for_timeout(500)
    await pg.evaluate(f"document.querySelector('[data-gopoint=\"{pt}\"]').click()"); await pg.wait_for_timeout(6500)
    await pg.evaluate(H); await pg.wait_for_timeout(800)
async def btn(pg):
    return await pg.evaluate("(()=>{const b=document.getElementById('act');const r=b.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 360, 'height': 640}, device_scale_factor=3)
        await pg.add_init_script("(()=>{const D=Date,off=Date.UTC(2026,11,12,5,10)-D.now();class FD extends D{constructor(...a){if(a.length)super(...a);else super(D.now()+off)}static now(){return D.now()+off}};window.Date=FD})()")
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(3500)
        await pg.wait_for_timeout(2500); await pg.evaluate(H)
        await pg.evaluate("document.querySelector('[data-lm=\"4\"]').click()"); await pg.wait_for_timeout(800); await pg.evaluate(H)
        await pg.screenshot(path=O+'s1_title.png'); await b.close(); return
        await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(800)
        # 민물 포인트 목록
        await pg.evaluate(H+";openSpots();document.querySelector('[data-water=fresh]').click()"); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelector('[data-region=yedang]').click()"); await pg.wait_for_timeout(800)
        await pg.screenshot(path=O+'f1_list.png')
        await pg.evaluate("document.querySelector('[data-gopoint=\"yd_jwa\"]').click()"); await pg.wait_for_timeout(6500)
        await pg.evaluate(H); await pg.wait_for_timeout(800)
        bb=await btn(pg)
        # 찌올림: wait for bite and shoot at ~0.5s
        for t in range(6):
            await pg.mouse.click(*bb); await pg.wait_for_timeout(600); await pg.mouse.click(*bb)
            for i in range(250):
                if await pg.evaluate("__st()")=='bite': break
                await pg.wait_for_timeout(100)
            if await pg.evaluate("__st()")=='bite':
                await pg.wait_for_timeout(450); await pg.screenshot(path=O+'f2_jwa.png'); break
        await pg.wait_for_timeout(4000); await pg.evaluate(H)
        if await pg.evaluate("__st()")!='idle':
            await pg.mouse.click(180,200); await pg.wait_for_timeout(800)
        # 섬진강 루어 + 쏘가리
        await pg.evaluate("(()=>{const s=__save();s.baits=s.baits||{};s.baits.spin=99})()")
        await go(pg,'gurye','gr_rapid')
        await pg.evaluate("(()=>{const s=__save();s.bait='spin'})()")
        bb=await btn(pg); got=False
        for rnd_ in range(12):
            await pg.evaluate("(()=>{const s=__save();s.baits.spin=99;s.bait='spin'})()")
            await pg.mouse.click(*bb); await pg.wait_for_timeout(600); await pg.mouse.click(*bb)
            for i in range(30):
                if await pg.evaluate("__st()")=='wait': break
                await pg.wait_for_timeout(100)
            if rnd_==0:
                await pg.wait_for_timeout(1500); await pg.screenshot(path=O+'f3_lure.png')
            for i in range(250):
                if await pg.evaluate("__st()")=='bite': break
                await pg.wait_for_timeout(100)
            await pg.mouse.click(*bb); await pg.wait_for_timeout(100)
            await pg.mouse.move(*bb); await pg.mouse.down()
            for i in range(300):
                if await pg.evaluate("__st()")=='result': break
                await pg.wait_for_timeout(80)
            await pg.mouse.up(); await pg.wait_for_timeout(1500)
            txt=await pg.evaluate("document.getElementById('res').innerText")
            print(rnd_,repr(txt[:60]))
            if '쏘가리' in txt and 'kg' in txt and '놓아' not in txt and '금지' not in txt:
                await pg.wait_for_timeout(1000); await pg.screenshot(path=O+'f4_catch.png'); print('catch',txt[:40].replace('\n',' ')); got=True; break
            await pg.wait_for_timeout(1200); await pg.mouse.click(180,200); await pg.wait_for_timeout(600)
        print('got',got); print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
