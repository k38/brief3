# 記録の写真：関係図（各章）、人物・関係・出来事のシート → /tmp/r_*.png
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':390,'height':760})
    pg.on('pageerror',lambda e:print('ERR',e,flush=True))
    await pg.goto('http://localhost:8765/test.html');await pg.wait_for_timeout(800)
    await pg.evaluate("()=>localStorage.setItem('genpei_v1',JSON.stringify({clear:{hogen:true,sanjo:true,roku:true,uji:true,isibasi:true,hatida:true,kurikara:true,mizusima:true,ujigawa:true,mikusa:true,itinotani:true,yasima:true,dannoura:true,horikawa:true,koromo:true},best:{},seen:{ev:{},pp:{},intro:1,story4:1,story5:1,story6:1,story18:1,story20:1}}))")
    await pg.reload();await pg.wait_for_timeout(2500)
    S=lambda f:pg.screenshot(path=f'/tmp/r_{f}.png');J=lambda q:pg.evaluate("q=>document.querySelector(q).dispatchEvent(new MouseEvent('click',{bubbles:true}))",q)
    await pg.click('#bR');await pg.wait_for_timeout(800);await S('rel1')
    await pg.evaluate("()=>{document.querySelector('#rbody').scrollTop=9999}");await pg.wait_for_timeout(300);await S('rel1b')
    # 名前・ふりがな・線の名前の重なりを調べる
    print(await pg.evaluate("()=>{const o=[];document.querySelectorAll('.chips button').forEach((_,i)=>{document.querySelectorAll('.chips button')[i].click();const T=[...document.querySelectorAll('.chart .nn,.chart .ny,.chart .lb rect')].map(e=>[e.textContent||e.parentNode.textContent,e.getBoundingClientRect(),e.parentNode]);for(let a=0;a<T.length;a++)for(let c=a+1;c<T.length;c++){if(T[a][2]===T[c][2])continue;const p=T[a][1],q=T[c][1];if(p.left<q.right-1&&q.left<p.right-1&&p.top<q.bottom-2&&q.top<p.bottom-2)o.push(i+':'+T[a][0]+'×'+T[c][0]);}T.forEach(t=>{if(t[1].left<0||t[1].right>390)o.push(i+':はみ出し '+t[0]);});});return o}"))
    await S('rel2');await pg.click('.chips button[data-c="1"]');await pg.wait_for_timeout(300)
    await J('.nd[data-p=tametomo]');await pg.wait_for_timeout(500);await S('per');await J('.rsx')
    await J('.lb[data-r="0"]');await pg.wait_for_timeout(500);await S('lab');await J('.rsx')
    await pg.click('.chips button[data-c="0"]');await pg.wait_for_timeout(500);await S('rel0')
    await pg.click('#rec .tabs button[data-t=ev]');await pg.wait_for_timeout(5000);await S('ev')
    await pg.locator('.evr').nth(9).click();await pg.wait_for_timeout(1500);await S('ev1')
    await b.close()
asyncio.run(main())
