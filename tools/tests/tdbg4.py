import asyncio
from playwright.async_api import async_playwright
H="document.querySelectorAll('.modal,.sheet').forEach(e=>e.hidden=true)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(2500)
        await pg.evaluate("__S().chair=true;__S().chairOn=true;__S().ramenFx=3")
        await pg.evaluate(H); await pg.evaluate("document.getElementById('mPlay').click()"); await pg.wait_for_timeout(500)
        await pg.evaluate(H+";document.querySelector('[data-region=busan]').click();document.querySelector('[data-gopoint=bs_jd]').click()"); await pg.wait_for_timeout(4500)
        await pg.evaluate(H); await pg.wait_for_timeout(300)
        print(await pg.evaluate("""(()=>{const cs=[...document.querySelectorAll('canvas')].filter(c=>c.offsetParent&&c.width>200).map(c=>c.id+':'+c.width+'x'+c.height+' css '+c.style.width+'/'+c.style.height);const G=__G();const cv=document.getElementById('cv');const x=cv.getContext('2d');const d=x.getImageData(G.x0+12,G.y0+26,1,1).data;return [cs,Array.from(d),G]})()"""))
        await b.close()
asyncio.run(main())
