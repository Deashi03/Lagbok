# Föreskrifter (PMFS/RPSFS, FAP och ÅFS)

Polismyndighetens och Åklagarmyndighetens föreskrifter och allmänna råd ligger i lagboken som text.

- `texter/*.txt` är den granskade källan, en fil per föreskrift. Formatet beskrivs i `markup.py`.
  Rätta fel här, inte i `data/laws`.
- `register.json` har uppgifterna om varje föreskrift (beteckning, FAP-nummer, myndighet, länk till originalet).
  `extra.json` har enstaka tillägg, till exempel `repealAt` när en föreskrift är på väg att upphävas.
- `python3 scripts/foreskrifter/to_lagbok.py` skriver `data/laws/<id>.json` och posterna i `data/catalog.json`.
  Kör sedan `node scripts/build_indexes.js` och `node scripts/bundle.js`.
- `python3 scripts/foreskrifter/lint.py [regex] [-v]` letar efter typiska omvandlingsfel i texterna.

Övriga skript användes för den första omvandlingen från myndigheternas PDF-filer (`dl.py`, `pdfparse.py`,
`structure.py`, `build.py`, `batch.py`, `tables.py`, `tabtxt.py`, `bilagor.py`, `autojoin.py`, `labfix.py`).
De skriver över filer i `texter/` och ska bara köras medvetet för en ny eller ändrad föreskrift;
handgjorda rättelser i den filen måste då göras om.

## Tabeller och bilder

Tabeller och bilder återges som i originalet.

- En tabell är ett stycke där varje rad börjar med `|`. `|! rubrik | rubrik {2} |` är en rubrikrad
  (`{n}` låter cellen spänna över n kolumner) och `| cell | cell |` en vanlig rad. I en cell ger ` ¶ `
  nytt stycke och ` ¦ ` radbrytning, och ett stycke som börjar med `▫ ` blir en underrubrik.
- `[bild:<mapp>/<fil>.webp@<bredd>]` visar en bild ur `data/foreskrifter/`, antingen i en tabellcell eller
  som ett eget stycke. Bredden anges i CSS-pixlar. Bilderna är beskurna ur PDF-sidan (200 dpi, WebP).
- `tab2.py` läser linjerade tabeller med bilder ur en PDF, `apply_tab.py` lägger in dem efter rätt paragraf,
  `flow.py` läser hela bilagesidor med rubriker, tabeller och figurer i läsordning, `figs.py` listar och
  beskär figurer och `pagefig.py` gör en bild av en hel blankettsida. `tabeller_pmfs_2026_18.py`,
  `tabeller_pmfs_2026_23.py` och `bilaga_pmfs_2025_09.py` visar hur de användes. PDF-filerna hämtas med
  `dl.py`; mappen anges med miljövariabeln `FORESKRIFTER_SRC`. Skripten kräver `pdfplumber`, Pillow och
  `pdftoppm`.

Föreskrifterna uppdateras inte automatiskt. När en myndighet ändrar eller upphäver en föreskrift
hämtas den nya PDF-filen, texten i `texter/` rättas och `to_lagbok.py` körs om.
