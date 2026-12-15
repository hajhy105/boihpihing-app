import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append('PAGE '+str(e)))
        await pg.goto('file:///home/claude/s2/s2.html'); await pg.wait_for_timeout(4000)
        shots=[]
        for reg,pt in [('busan','bs_mr'),('jeju','jj_ih'),('pohang','ph_df'),('incheon','ic_sj')]:
            await pg.evaluate("document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true);document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
            await pg.evaluate(f"document.querySelectorAll('.modal').forEach(e=>e.hidden=true);document.querySelector('[data-region={reg}]').click();document.querySelector('[data-gopoint={pt}]').click()"); await pg.wait_for_timeout(1200)
            await pg.mouse.click(200,400); await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelectorAll('.modal').forEach(e=>e.hidden=true)")
            await pg.screenshot(path=f'p_{reg}.png'); shots.append(f'p_{reg}.png')
            await pg.evaluate("document.getElementById('toMenu').click()"); await pg.wait_for_timeout(500)
        print('\n'.join(errs[:5]) or 'no errors')
        await b.close()
asyncio.run(main())
