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
      go=lambda x:(g.evaluate("x=>location.hash=x",x),g.wait_for_timeout(60),g.inner_text('#m'))[2]
      if r=='rodic':
        others=['Farkas','Sýkora','Lakatoš','Bieliková','Tichý','Szabó','Jurčo','Vlček','Danková','Greguš']
        for x in ids+['hrac-2','hrac-15','hrac-9']:
          tx=go(x);assert not [o for o in others if o in tx],(x,tx)
        assert 'Marek Dudáš' not in go('nastenka') and 'U11' not in go('zapasy')
        for x in g.evaluate("[...document.querySelectorAll('#m .list a')].map(a=>a.hash.slice(1))"):
          tx=go(x);assert not [o for o in others if o in tx],(x,tx)
        go('tim');g.screenshot(path=f'rodic-tim-{w}.png');go('nastenka');g.screenshot(path=f'rodic-nastenka-{w}.png')
      if r=='trener':
        assert 'Samuel' in go('hrac-15') and 'Marek Dudáš' in go('nastenka') and 'U11' in go('tim')
      if r=='admin':
        go('domov');g.screenshot(path=f'admin-nove-{w}.png')
        go('ludia');g.click('[data-a=ukids][data-v="1"]');g.screenshot(path=f'admin-deti-{w}.png')
        g.uncheck('#kd1');g.uncheck('#kd9');g.check('#kd15');g.click('#dlg .go');assert 'Samuel Greguš' in go('ludia')
        g.evaluate("location.hash='kalendar'");g.wait_for_timeout(60);g.click('[data-a=newev]');g.click('#dlg .go')
        g.evaluate("location.hash='nastenka'");g.wait_for_timeout(60);g.fill('#pt','<b>x');g.click('#m .go');print('esc' ,'<b>x' in g.inner_text('#m'))
      g.evaluate("document.querySelector('[data-a=out]').click()")
      if r=='admin':
        g.click('[data-a=pick][data-v=rodic]');g.click('#lf .go')
        assert 'Samuel' in go('hrac-1') and 'U11' in go('tim') and 'U9' not in go('zapasy')
    print(w,er)
