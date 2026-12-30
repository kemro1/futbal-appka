# Prvý dotyk

Klikateľný prototyp appky pre mládežnícku futbalovú akadémiu. Roly: rodič, tréner, admin.

## Spustenie

Otvor `index.html` v prehliadači. Nič sa neinštaluje ani nezostavuje.

## Čo je kde

- `index.html`: celá appka (HTML, CSS aj JavaScript)
- `tests/smoke.py`: prejde všetky roly a stránky na mobile aj desktope

Test: `pip install playwright && playwright install chromium && python tests/smoke.py`.
Do aktuálneho priečinka uloží snímky obrazovky, git ich ignoruje.

## Obmedzenia

- Ľudia, tímy aj výsledky sú vymyslené.
- Prihlásenie je len ukážka, nič nechráni.
- Zmeny sa ukladajú iba do `localStorage` v danom prehliadači.
- Maďarčina a angličtina pokrývajú prihlásenie, menu a časť tlačidiel.

Nevkladaj sem skutočné údaje detí, kým appka nemá ozajstné účty a databázu.
