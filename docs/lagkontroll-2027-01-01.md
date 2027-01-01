# Lagkontroll 2027-01-01 – pågående, ej godkänd

## Återställningspunkter
Alla tre backup-grenar `backup/lagkontroll-2027-01-01` är skapade före skrivning.
- Lagbok: 4935457161c7993548638f897475ffbacbab141c
- Brottskatalog: 391372eea24cf5e46aabbca51aeeca623f2cc745
- Lagbok-desktop: a7e6f91d6f0bd27ec6dec601588c11e5b357fcf3

## Avstämt i denna etapp
- SFS 2026:1911 och 2026:1912, ikraft 22 december 2026: normaliserad historik från befintlig PR #22; dubblerade nyhetsrader konsoliderade.
- SFS 2026:1976, BrB 4:1 c och 4:10, ikraft 1 januari 2027: korrigerad attribution i ändringsloggen. SFS 2026:1654 (framtida ikraftträdande enligt regeringsbeslut) hålls separat. BrB 25:9 var en tidigare importändring utan belagd ny ändringsförfattning; attribution borttagen.
- SFS 2026:1604, 1605, 1611: BrB 7:4, 32:1 och 1 a samt PL 29 a. Befintliga daterade paragrafversioner bibehålls, nyhetsloggen kompletteras. SFS 2026:1640 har senare ikraftträdande 2 januari 2027 och tidigare inlagd version ska bevaras.
- SFS 2026:1600 och 1601: nya lagar i kraft 1 januari; tidigare inlagda lagtexter bibehålls, ändringsloggen kompletteras.

Originalförfattningar: https://svenskforfattningssamling.se/ (sök respektive SFS-nr). Konsoliderade lagtexter: https://www.riksdagen.se/sv/dokument-och-lagar/.

## Kvar
Detta är en partiell avstämning, inte ett intyg för alla författningar från 2026-08-01. Inventering av tidigare importerad framtidslista, samtliga beslut, övergångsregler och korslänkar återstår. Verifiera särskilt framtida odaterade ikraftträdanden, beroenden i Brottskatalogen och fullständig Desktop-synk. Kör repoernas fullständiga verifiering och dokumentera resultat/commit innan publicering. Nästa körning ska återuppta detta arbete (inte flytta kontrollstarten). Inget kontroll-/uppdateringsdatum ska flyttas och ingen backup tas bort förrän användaren godkänt fullständigt resultat.

Den importerade PR #22 ändrade även catalog.generated; återställt i käll- och indexkatalog, eftersom fältet faktiskt visas som Senaste kontroll. Förändrade enskilda lagtexter och sökindex bibehålls. Full CI med den nya committen måste verifieras.
