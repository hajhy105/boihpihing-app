import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        await pg.goto('file:///home/claude/s2/s2_dbg.html'); await pg.wait_for_timeout(2500)
        print(await pg.evaluate("""(()=>{__S().chair=true;__S().chairOn=true;const c=document.createElement('canvas');c.width=300;c.height=563;const x=c.getContext('2d');
          drawChair(x,42,519,1);const d=x.getImageData(55,545,1,1).data;
          const c2=document.createElement('canvas');c2.width=300;c2.height=563;const x2=c2.getContext('2d');drawAnglerBody(x2,300,563,[70,540]);const d2=x2.getImageData(55,545,1,1).data;
          return [Array.from(d),Array.from(d2),drawChair.toString().slice(0,80)]})()"""))
        await b.close()
asyncio.run(main())
