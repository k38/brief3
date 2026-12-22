# 場面の写真：python3 shots.py 場面,変化,ミリ秒 ...   → /tmp/a_場面_変化.png
import asyncio,sys
from playwright.async_api import async_playwright
ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=ARGS)
    pg=await b.new_page(viewport={'width':390,'height':760})
    pg.on('pageerror',lambda e:print('ERR',e,flush=True))
    pg.on('console',lambda m:print('LOG',m.text) if m.type=='error' and 'ERR_' not in m.text and '404' not in m.text else None)
    await pg.goto('http://localhost:8765/test.html');await pg.wait_for_timeout(4000)
    await pg.screenshot(path='/tmp/a_title.png')
    await pg.evaluate("()=>document.querySelector('#title').classList.remove('on')")
    for a in sys.argv[1:]:
      nm,v,w=a.split(',')
      await pg.evaluate(f"()=>{{window.__show('{nm}'{(',\''+v+'\'') if v else ''});window.__fin();}}")
      await pg.wait_for_timeout(int(w))
      await pg.screenshot(path=f'/tmp/a_{nm}_{v}.png')
    await b.close()
asyncio.run(main())
