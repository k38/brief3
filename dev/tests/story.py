# 物語を通して遊ぶ：python3 story.py 章番号 [pre|post]   1画面ごとの写真 /tmp/st_章_番号.png と、文の一覧
#  作業は、まちがいを1つ選んでから正解を選び、ゲージは緑で押す。post は戦いに勝ったことにして、そのあとの物語を見る
import asyncio,sys
from playwright.async_api import async_playwright
CI=sys.argv[1];PH=sys.argv[2] if len(sys.argv)>2 else 'pre'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':390,'height':760})
    pg.on('pageerror',lambda e:print('ERR',e,flush=True));pg.on('console',lambda m:print('LOG',m.text) if m.type=='error' and 'ERR_' not in m.text and '404' not in m.text else None)
    await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(1500)
    await pg.evaluate("()=>localStorage.removeItem('genpei_v1')");await pg.reload();await pg.wait_for_timeout(2500)
    await pg.click('#bB');await pg.wait_for_timeout(500)
    await pg.click(f"button[data-v={'b' if PH=='post' else 'c'}{CI}]");await pg.wait_for_timeout(3800)
    if PH=='post':
      await pg.evaluate("()=>document.querySelector('#dskip').click()");await pg.wait_for_timeout(500);await pg.evaluate("()=>document.querySelector('#dlg').click()");await pg.wait_for_timeout(300);await pg.evaluate("()=>document.querySelector('#dlg').click()");await pg.wait_for_timeout(800)
      await pg.click('#card button');await pg.wait_for_timeout(2500);await pg.evaluate("()=>{window.__win('ok')}");await pg.wait_for_timeout(5500);await pg.click('#rgo');await pg.wait_for_timeout(1500)
    n=0;J=lambda s:pg.evaluate("(s)=>{const e=document.querySelector(s);e&&e.click()}",s)
    for i in range(90):
      if await pg.locator('#wk.on').count():
        print(i,'-- 作業',flush=True);await pg.wait_for_timeout(1500);tried=False
        for k in range(60):
          if not await pg.locator('#wk.on').count():break
          if await pg.locator('#wk .opt').count():
            if not tried:
              tried=True;await pg.screenshot(path=f'/tmp/st_{CI}_w{k}.png')
              for q in range(await pg.locator('#wk .opt:not([data-v=ok])').count()):
                await pg.locator('#wk .opt:not([data-v=ok])').nth(q).click();await pg.wait_for_timeout(1500);await pg.screenshot(path=f'/tmp/st_{CI}_wn{q}.png');await J('#wk .wkgo');await pg.wait_for_timeout(500)
            await J('#wk .opt[data-v=ok]');await pg.wait_for_timeout(1200);await pg.screenshot(path=f'/tmp/st_{CI}_wok.png');continue
          if await pg.locator('#wk .gauge').count() and not await pg.locator('#wk .wkgo[disabled]').count():
            await pg.screenshot(path=f'/tmp/st_{CI}_g{k}.png')
            await pg.evaluate("()=>new Promise(r=>{const f=()=>{const u=document.querySelector('#wk u');if(!u){r();return;}if(parseFloat(u.style.left)>84){document.querySelector('#wk .wkgo').click();r();}else setTimeout(f,4);};f();})")
            await pg.wait_for_timeout(350);await pg.screenshot(path=f'/tmp/st_{CI}_h{k}.png');continue
          if await pg.locator('#wk .wkgo:not([disabled])').count(): await pg.screenshot(path=f'/tmp/st_{CI}_e.png');await J('#wk .wkgo');await pg.wait_for_timeout(900);continue
          await pg.wait_for_timeout(400)
        continue
      if await pg.locator('#card.on').count():
        print(i,'-- card',(await pg.inner_text('#card')).replace('\n',' | ')[:300]);await pg.screenshot(path=f'/tmp/st_{CI}_{PH}_card.png');break
      if await pg.locator('#battle.on').count():print(i,'-- battle');break
      if await pg.locator('#chap.on').count():print(i,'-- つぎの章');break
      await pg.wait_for_timeout(1700);await J('#dlg');await pg.wait_for_timeout(150)
      r=await pg.evaluate("()=>[document.querySelector('#dnm').hidden?'':document.querySelector('#dnm').textContent,document.querySelector('#dtx').textContent]")
      if await pg.locator('#wk.on').count():continue
      print(n,r[0],r[1][:36],flush=True);await pg.wait_for_timeout(500);await pg.screenshot(path=f'/tmp/st_{CI}_{PH}{n:02d}.png');n+=1
      await J('#dlg');await pg.wait_for_timeout(1500)
    await b.close()
asyncio.run(main())
