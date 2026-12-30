from playwright.sync_api import sync_playwright as sp
import glob, pathlib
with sp() as p:
  try: b=p.chromium.launch()
  except Exception: b=p.chromium.launch(executable_path=(glob.glob('/opt/pw-browsers/chromium*/chrome-linux/chrome')+['/usr/bin/chromium'])[0])
  for w,h in((390,800),(1200,800)):
    c=b.new_context(viewport={'width':w,'height':h});g=c.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.goto((pathlib.Path(__file__).parent.parent/'index.html').as_uri());g.screenshot(path=f'l{w}.png')
    for i,r in enumerate(['rodic','trener','admin']):
      g.click(f'[data-a=pick][data-v={r}]');g.click('#lf .go');
      ids=g.evaluate("[...document.querySelectorAll('#nav a')].map(a=>a.hash.slice(1))")
      m=None
      for x in ids+['hrac-1','M']:
        if x=='M':
          g.evaluate("location.hash='zapasy'");g.wait_for_timeout(60);x=g.evaluate("[...document.querySelectorAll('#m .list a')].map(a=>a.hash.slice(1)).pop()")
        g.evaluate("x=>location.hash=x",x);g.wait_for_timeout(60)
        o=g.evaluate("document.documentElement.scrollWidth");
        if o>w or len(g.inner_text('#m'))<40: print('BAD',w,r,x,o)
        if x in('domov','kalendar','tim') or x.startswith(('hrac','u')): g.screenshot(path=f'{r}-{x.split("-")[0]}-{w}.png')
        if x.startswith('hrac'):
          for k in range(7):
            g.click(f'#m [data-a=tab][data-v="{k}"]')
          g.click('#m [data-a=tab][data-v="0"]')
        if x.startswith('akcia'):
          g.screenshot(path=f'{r}-akcia-{w}.png')
          if r!='rodic': g.click('[data-a=goal]');g.click('[data-a=att]')
      if r=='trener':
        g.evaluate("location.hash='kalendar'");g.wait_for_timeout(60);g.click('[data-a=newev]');g.click('#dlg .go')
        g.evaluate("location.hash='nastenka'");g.wait_for_timeout(60);g.fill('#pt','<b>x');g.click('#m .go');print('esc' ,'<b>x' in g.inner_text('#m'))
      g.evaluate("document.querySelector('[data-a=out]').click()")
    print(w,er)
