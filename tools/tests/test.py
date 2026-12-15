import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        pg.on('console', lambda m: errs.append('CON '+m.text) if m.type=='error' and 'net::' not in m.text and 'CORS' not in m.text else None)
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(2500)
        await pg.screenshot(path='t1_menu.png')
        # 닉네임 창 등 열려 있으면 닫기
        await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>{if(e.id!=='spotScreen')e.hidden=true})")
        await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(800)
        await pg.evaluate("document.querySelectorAll('.modal').forEach(e=>e.hidden=true)")
        await pg.screenshot(path='t2_spots.png')
        await pg.evaluate("document.querySelectorAll('.modal').forEach(e=>e.hidden=true);document.querySelector('[data-region=jeju]').click();document.querySelector('[data-gopoint=jj_ih]').click()"); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='t3_travel.png')
        await pg.wait_for_timeout(3000)
        await pg.evaluate("document.querySelectorAll('.modal').forEach(e=>e.hidden=true)")
        await pg.screenshot(path='t4_fish.png')
        print(await pg.evaluate("document.getElementById('spotChip').textContent"))
        print('\n'.join(errs[:10]) or 'no errors')
        await b.close()
asyncio.run(main())
