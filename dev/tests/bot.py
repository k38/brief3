# 戦闘を最後まで自動で遊ぶ単純なbot。python3 bot.py 章番号 [attack|fire]
#  attack＝オレンジの輪の敵をめざす  fire＝火のゆるしが出たら、1部隊が屋敷へ行って火をつける（第1章）
import asyncio,sys
from playwright.async_api import async_playwright
CI=sys.argv[1] if len(sys.argv)>1 else '1';MODE=sys.argv[2] if len(sys.argv)>2 else 'attack';T=f'/tmp/b{CI}{MODE[0]}'
PICK="()=>{const {U}=window.__gal();const r=U.filter(u=>u.side==='r'&&!u.gone&&!u.done).sort((a,b)=>(a.vip?1:0)-(b.vip?1:0)||(a.ld?1:0)-(b.ld?1:0)||a.y-b.y)[0];return r?[r.x,r.y]:null}"
DEST="""(fire)=>{const {U,S,F,MAP}=window.__gal();if(!S.R)return null;const u=S.sel;const es=U.filter(e=>!e.gone&&e.side==='e');let best=null;
 const rd=es.filter(e=>e.ridge);const weak=u.hp<=u.mhp*(u.ld?.5:.35);let hs=null;MAP.forEach((r,y)=>{const x=r.indexOf('Y');if(x>=0)hs=[x,y];});
 const BF=(ok)=>{const d={},q=[];MAP.forEach((r,y)=>[...r].forEach((c,x)=>{if(ok(c)){d[x+','+y]=0;q.push([x,y]);}}));while(q.length){const [x,y]=q.shift();for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const X=x+a,Y=y+b,k=X+','+Y;if(!MAP[Y]||!MAP[Y][X]||'QGK'.includes(MAP[Y][X])||k in d)continue;d[k]=d[x+','+y]+1;q.push([X,Y]);}}return d;};
 /*GATEHOLD*/if(MAP.some(r=>r.includes('k'))&&(u.id==='g1'||u.id==='g2')){const gx=u.id==='g1'?4:3;let b=null;for(const kk of S.R.keys()){const [x,y]=kk.split(',').map(Number);const q=Math.abs(x-gx)+Math.abs(y-7);if(!b||q<b[2])b=[x,y,q];}return [b[0],b[1]];}
 const V=MAP.some(r=>r.includes('u')),vip=U.find(o=>o.vip&&!o.gone);if(V&&(u.vip||(!F.cart&&MAP.some(r=>r.includes('z'))))){const d=BF(c=>c===(F.cart||u.vip?'u':'z'));const pick=u.vip||(MAP[2].includes('G')&&u.id==='hero'&&F.turn>2)?1:.45;for(const k of S.R.keys()){const [x,y]=k.split(',').map(Number);const D=Math.min(9,...es.map(e=>Math.abs(e.x-x)+Math.abs(e.y-y)));const s=(d[k]??50)*pick+(u.vip?0:D*.8);if(!best||s<best.s)best={s,x,y};}return [best.x,best.y];}
 const near=U.filter(o=>o.side==='r'&&!o.gone&&!o.ld).sort((a,b)=>hs?Math.abs(a.x-hs[0])+Math.abs(a.y-hs[1])-Math.abs(b.x-hs[0])-Math.abs(b.y-hs[1]):0).slice(0,2);
 for(const k of S.R.keys()){const [x,y]=k.split(',').map(Number);const D=l=>l.length?Math.min(...l.map(e=>Math.abs(e.x-x)+Math.abs(e.y-y))):9;let s=D(es)*1.0+(u.ld?.0:.3)*D(rd);if(u.pila>0&&u.hp<u.mhp*.8)s=Math.abs(D(es)-2)*2;
  if(D(es)===1)s-=es.filter(e=>Math.abs(e.x-x)+Math.abs(e.y-y)===1).some(e=>e.ridge||U.some(o=>o.side==='r'&&!o.gone&&o!==u&&Math.abs(o.x-e.x)+Math.abs(o.y-e.y)===1))?1.5:.4;
  if(fire&&hs&&F.turn>=2&&!F.burn&&near.includes(u))s=Math.abs(x-hs[0])+Math.abs(y-hs[1]);
  if(vip)s+=.35*(Math.abs(vip.x-x)+Math.abs(vip.y-y));if(MAP.some(r=>r.includes('k'))&&y<(u.id==='hero'?7:4))s+=20;if(F.cart&&F.fr!==undefined&&y<=F.fr+1&&V)s+=6;if(weak)s=-D(es);if(MAP[y][x]==='r')s+=.4;if(!best||s<best.s)best={s,x,y};}return [best.x,best.y]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':390,'height':760},reduced_motion='reduce')
    errs=[];pg.on('pageerror',lambda e:(errs.append(str(e)),print('ERR',e,flush=True)));pg.on('console',lambda m:(errs.append(m.text),print('LOG',m.text)) if m.type=='error' and 'ERR_' not in m.text and '404' not in m.text else None)
    await pg.goto('http://localhost:8765/test.html?debug=1');await pg.wait_for_timeout(500)
    await pg.evaluate("localStorage.setItem('genpei_v1',JSON.stringify({clear:{},best:{},seen:{ev:{},pp:{},intro:1}}))")
    await pg.reload();await pg.wait_for_timeout(2500);await pg.add_style_tag(content='#dbgB{display:none!important}')
    await pg.click('#bB');await pg.wait_for_timeout(300);await pg.click(f'#card button[data-v=b{CI}]')
    lt=None;btn=lambda a:pg.evaluate(f"()=>document.querySelector('#panel button[data-a={a}]').click()")
    async def shot(f): await pg.evaluate('()=>{window.__nodraw=0}');await pg.wait_for_timeout(700);await pg.screenshot(path=f);await pg.evaluate('()=>{window.__nodraw=1}')
    for step in range(900):
      if await pg.is_visible('#dlg.on'):
        t=await pg.inner_text('#dtx')
        await pg.evaluate("()=>document.querySelector('#dlg').click()");await pg.wait_for_timeout(80);continue
      if await pg.is_visible('#res.on'):
        await pg.wait_for_timeout(5000);await pg.screenshot(path=T+'_res.png');print('RES',(await pg.inner_text('#rb')).replace('\n',' '),flush=True);await pg.click('#rgo');continue
      if await pg.is_visible('#chap.on'):
        await pg.click('#chap');await pg.wait_for_timeout(300);continue
      if await pg.is_visible('#card.on'):
        t=await pg.inner_text('#card')
        if 'はじめる' in t: await pg.click('#card button');await pg.wait_for_timeout(1500);continue
        print('END',t.replace('\n',' ')[:160]);await pg.screenshot(path=T+'_end.png');break
      st=await pg.evaluate("()=>{const g=window.__gal();return [g.S.phase,g.S.mode,g.S.busy,g.F.turn]}")
      if st[3]!=lt:
        lt=st[3];print('T',st[3],await pg.evaluate("()=>window.__gal().U.filter(u=>!u.gone).map(u=>u.id+'@'+u.x+','+u.y+':'+u.hp).join(' ')"),flush=True);await shot(f'{T}_t{st[3]}.png')
      if st[0]!='p' or st[2]: await pg.wait_for_timeout(300);continue
      if st[1]=='idle':
        r=await pg.evaluate(PICK)
        if not r: await pg.wait_for_timeout(300);continue
        await pg.evaluate(f"()=>window.__gal().onTile({r[0]},{r[1]})");await pg.wait_for_timeout(150);d=await pg.evaluate(DEST,MODE=='fire')
        if d: await pg.evaluate(f"()=>window.__gal().onTile({d[0]},{d[1]})")
        await pg.wait_for_timeout(500);continue
      if st[1]=='act':
        bt=await pg.eval_on_selector_all('#panel button','b=>b.map(x=>x.dataset.a)')
        try:
          if 'stake' in bt and MODE=='fire': await btn('stake');print('  火をつけた');await pg.wait_for_timeout(4500);await shot(T+'_burn.png');continue
          a='atk' if 'atk' in bt else 'pila' if 'pila' in bt else None
          if a:
            await btn(a);await pg.wait_for_timeout(150)
            if not await pg.query_selector('#panel button[data-a=ok]'):
              tg=await pg.evaluate("()=>{const T=window.__gal().S.targets;const t=T.find(e=>e.ridge)||T.sort((a,b)=>a.hp-b.hp)[0];return [t.x,t.y]}");await pg.evaluate(f"()=>window.__gal().onTile({tg[0]},{tg[1]})");await pg.wait_for_timeout(100)
            await btn('ok');await pg.wait_for_timeout(900);continue
          await btn('wait')
        except Exception as e: print('miss',str(e)[-120:].replace('\n',' '),await pg.evaluate("()=>{const S=window.__gal().S;return [S.mode,S.act,S.targets&&S.targets.map(t=>t.id),S.tgt&&S.tgt.id,document.querySelector('#panel').innerText]}"),flush=True);await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(200);continue
      if st[1]=='tgt':
        try: await btn('back')
        except Exception: pass
      if st[1]=='sel':
        try: await btn('cancel')
        except Exception: pass
      await pg.wait_for_timeout(200)
    print('errs',errs[:3]);await b.close()
asyncio.run(main())
