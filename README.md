# Lagboken

En mobilanpassad lagbok för iPhone, hostad med GitHub Pages utan externa JavaScript-ramverk.

Appen öppnas på https://deashi03.github.io/Lagbok/ **efter att Pages aktiverats och en lyckad deploy verifierats**. Installera från Safari via Dela → Lägg till på hemskärmen.

Huvudflikar: Lagbok & sök, Sparat. Version 0.2 har smarta sökförslag och snabbkoder (BrB 1, BrB 24:1, FuK 12). Från lagläsningen finns snabb sökning i hela den öppnade författningen. Polisens FAP finns från lagboksvyn och öppnas via en inbyggd visare av Polismyndighetens original-PDF (med extern reservlänk och krav på internet). Lagboksvyn har kapitel, ämnesindelning, innehållsförteckning och sammanhängande scroll. Favoriter, personliga anteckningar, senast öppnade, direkta lagrumshänvisningar, kopiering och textinställningar sparas lokalt i webbläsaren.

## Källor och juridisk varning

Lagtexten hämtas från riksdagen.se (data.riksdagen.se) och sparas separat i data/laws. Den officiella källan är Svensk författningssamling (svenskforfattningssamling.se). Importerade dokument kan innehålla äldre eller framtida lydelser och övergångsbestämmelser. Den här appen fastställer inte vilken lydelse som gäller vid ett angivet datum och är inte en auktoritativ lagtextkälla. Kontrollera alltid originalet innan text används rättsligt.

## Import och publicering

python scripts/import_laws.py
python -m unittest discover -s tests -v

GitHub Actions "Kontrollera lagändringar" hämtar de första författningarna vid ändring av importskriptet och gör därefter schemalagda granskningsförslag. För publicering behöver repositoryägaren aktivera **Settings → Pages → Build and deployment → Deploy from a branch → main / (root)**. I offline-läge fungerar enbart dokument som webbläsaren redan hunnit cachelagra.

Källor: riksdagen.se (data.riksdagen.se) och Polismyndighetens författningssamling. Kontrollera mot Svensk författningssamling. Fristående privat projekt utan koppling till riksdagen.se, Regeringskansliet eller någon myndighet.

## Version 0.3
Lugn läsdesign i mjukvitt, djupgrönt och diskret vinrött; kompakt läsläge, förbättrad sökrankning och förhandsvisning av interna lagrumshänvisningar. Referenser måste verifieras innan ett annat lagrum visas.

## Version 0.4
Läsaren har en enda innehållsknapp, utan föregående/nästa länkar eller verktygsrader mellan kapitelrubrik och lagtext. Paragrafnumret öppnar åtgärder. Innehållsförteckningen skrollar vertikalt, grupperar flera paragrafer under relevanta rubriker och visar särskilda ämnesetiketter i prioriterade kapitel. Övriga paragrafer får korta textutdrag när granskad redaktionell rubrik saknas. RB 28:1: **Reell husrannsakan**; RB 28:2: **Personell husrannsakan**.

## Version 0.5
- **Rätt lydelse.** Paragrafer med flera lydelser delas upp i separata versioner med datum för ikraftträdande och upphörande. Appen visar den lydelse som gäller i dag. Kommande lydelser ligger hopfällda under paragrafen och byts automatiskt in när datumet passeras. Ett obestämt datum ("den dag som regeringen bestämmer") räknas aldrig som inträffat.
- **Ren lagtext.** Ändringshänvisningen ("Lag (2026:253).") visas som en egen rad och upphävda paragrafer visas kompakt.
- **Direkta hänvisningar.** Ett tryck på en hänvisning öppnar lagrummet direkt, även i en annan författning (t.ex. *10 § polislagen (1984:387)*). Knappen *Tillbaka till …* tar dig tillbaka till samma ställe.
- **Kapitel och avsnitt.** I kapitellistan visar kapitel med rubriker sina avsnitt, så att du kan välja direkt t.ex. *28 kap. RB → Kroppsvisitation och kroppsbesiktning*. Samma rubriker visas i innehållsförteckningen och i lagtexten. Paragrafer i prioriterade kapitel (BrB 3, 4, 8, 9, 12, 17, 23, 24 och RB 24, 28) har en kort rubrik bredvid paragrafnumret.
- **Offline och säkerhetskopia.** Under *Inställningar* kan du ladda ner alla lagar för offlineläsning och exportera eller importera favoriter och anteckningar.
- iPhone-ikon för hemskärmen.

### Så uppdateras lagtexten
1. GitHub Actions kör `scripts/import_laws.py` den 1 varje månad (och vid behov manuellt) och öppnar en pull request när något har ändrats. Beskrivningen listar nya, ändrade, borttagna och kommande paragrafer per författning.
2. `tests/test_editorial.js` kontrollerar att alla redaktionella rubriker i `assets/editorial.js` fortfarande pekar på befintliga paragrafer som inte är upphävda. En lagändring som flyttar en paragraf syns därför direkt som ett fel.
3. Redaktionella rubriker ligger bara i `assets/editorial.js` och påverkar aldrig själva lagtexten. Fler författningar läggs till i `data/catalog.json`.

## Version 0.6
- **55 författningar** (tidigare 14): alla balkar utom Handelsbalken samt lagar och förordningar för polis, domstol, åklagare, frihetsberövande, tvångsvård och specialstraffrätt. Katalogen är indelad i områden.
- **Hänvisningar** länkas i alla vanliga former: "21 kap. 3 a eller 3 b §", "1, 2, 5 eller 6 §", "1–4 §§", "6 kap. brottsbalken", "8 § första stycket 2 polislagen" och "samma balk". `tests/test_reference_coverage.js` mäter täckningen över all lagtext (98 %).
- **Menyknappen** ⋯ ligger längst till höger på paragrafraden.
- **Sökindex**: fritextsökningen går mot ett färdigbyggt index (`data/index`) och laddar bara de lagar som syns i träfflistan. Sökorden markeras i lagtexten.
- **Överstrykningar och samlingar**: markera text för att stryka under den i gult, grönt eller rosa, med valfri anteckning. Samla paragrafer i egna samlingar.
- **Hänvisat från**: varje paragraf visar vilka andra paragrafer som hänvisar till den.
- **Ändringsbevakning**: bevaka lagar (lagar med favoriter bevakas automatiskt). Under *Sparat* syns *Nytt sedan sist* och en tidslinje över kommande ändringar.
- Dela länk och kopiera kort hänvisning (t.ex. "RB 23:8 b") från paragrafmenyn. Svep åt sidan för att byta kapitel. Offline per område.
- Importen rättar kapitel med bokstav (t.ex. vapenlagen 1 a kap.) och kontrollerar att Riksdagens titel stämmer med katalogen innan en lag läggs in.

### Lägga till en lag
1. Lägg till en post i `data/catalog.json` med `sfs`, `name`, `type`, `aliases`, `area` och `check` (ett ord som måste finnas i Riksdagens titel).
2. Kör arbetsflödet *Kontrollera lagändringar*. Det hämtar lagen, bygger om `data/index` och öppnar en pull request med en ändringsrapport när lagtexten har ändrats.

## Version 0.7
- **Lagbokens ordning:** katalogen följer Sveriges Rikes Lag. Först grundlagarna, sedan balkarna, var och en med sina anslutande lagar och förordningar (t.ex. BrB → NSL, TBL, knivlagen; RB → FuK, delgivningslagen, häkteslagen), därefter polis, trafik, förvaltning och socialrätt. Ordningen styrs av `data/catalog.json` (`section` och `parent`).
- **91 författningar** (tidigare 58), bl.a. riksdagsordningen, vapen-, fängelse-, häktes-, körkorts-, utlännings-, alkohol- och sekretessförordningarna, polisens instruktion, LKN, LSO, LBE, fordonslagen, passlagen, socialtjänstlagen och HSL. Handelsbalken och kamerabevakningsförordningen finns inte i Riksdagens öppna data och saknas därför.
- **Kopplingar lag ↔ förordning:** under paragrafen visas *Kompletteras av …* (t.ex. RB 23:1 → FuK 1, 1 a §) och i förordningen *Kompletterar …*. Kopplingarna kommer dels från förordningarnas egna hänvisningar, dels från `data/relations.json` (kontrolleras av `tests/test_relations.js`). Lagens startsida visar anslutande förordningar.
- **Övergångsbestämmelser** ligger i en egen hopfälld del sist i lagen i stället för i sista paragrafens text.
- **Markeringar:** *Penna* i läsvyn – tryck på första och sista ordet. Tryck på en markering för färg, anteckning och borttagning direkt på plats. *Ångra* efter varje ändring. Senaste färgen kommer ihåg.
- **Anteckningar** skrivs direkt under paragrafen och sparas automatiskt. Under *Sparat* samlas markeringar och anteckningar per författning med sökning och färgfilter.
- **Jämför lydelser:** kommande lydelse visas med struken och ny text.
- **Fortsätt läsa**, **snabbhopp** (⌕ överallt, t.ex. ”rb 23 8b”), **sökfilter** (BrB m.fl., RB m.fl., Polis, Mina samlingar), synonymer (”LOB”, ”rattfylla”) och samlingar som text eller PDF.
- Texten ”Redaktionell rubrik” är borttagen. Kvalitetskontroller vid import: minskat antal paragrafer, tappade kapitel och ovanligt långa paragrafer flaggas i rapporten; `tests/test_data_quality.js` körs i CI.

## Version 0.8
- **130 författningar** (tidigare 91): bl.a. utlämningslagen, lagen om europeisk arresteringsorder, lagen om internationell rättslig hjälp i brottmål, lagen om alkoholutandningsprov, djurskydds-, jakt- och säkerhetsskyddslagen, delgivnings-, rättshjälps-, belastningsregister-, narkotikakontroll-, fordons- och passförordningen samt en ny avdelning för civilrätt, arbete och näringsliv (avtalslagen, köplagen, konsumentköplagen, preskriptionslagen, aktiebolagslagen, LAS, arbetsmiljölagen m.fl.).
- **Kopplingar på lagnivå:** en förordning kopplas till den lag den själv nämner i sina första paragrafer (t.ex. belastningsregisterförordningen → lagen om belastningsregister).
- **Ny appikon** (präglat ”LAG” i guld på grön pärm med stort § i präglingen). Ta bort appen från hemskärmen och lägg till den igen för att se den.
- **Uppdateringar direkt:** appen hämtar alltid senaste versionen när det finns internet och visar ”Ny version – tryck för att uppdatera”. Version och datum för lagdata står under *Inställningar*.
- **Animationer:** ingen grön blinkning längre. Korta övergångar mellan vyer, menyer som glider upp och kan dras ned, utfällning, märkpennedrag vid markering, platshållare vid laddning. Allt stängs av med iPhones *Reducera rörelse*.
- **Svep från vänsterkanten** för att gå tillbaka, **textstorlek med reglage**, val av **typsnitt** (rakt eller bok), **Mina genvägar** på startsidan, påminnelse om **säkerhetskopia**, förhandsvisning vid delning av länk och bättre stöd för VoiceOver.

## Version 0.9
- **154 författningar** (tidigare 130): bl.a. promulgationslagarna till BrB och RB, lagen om beräkning av strafftid, lagen om visst stöldgods, näringsförbud, medling med anledning av brott, lagen om internationellt polisiärt samarbete, betalningsföreläggande, skuldebrevslagen, konsumenttjänstlagen, produktansvarslagen, försäkringsavtalslagen, marknadsföringslagen, MBL, semester-, arbetstids- och föräldraledighetslagen, LOU, LSS, patientlagen, patientsäkerhetslagen och smittskyddslagen. Titelkontrollen stoppade tre felaktiga SFS-nummer som rättades före import.
- **Sök i författningen:** knappen *⌕ Sök* i läsvyn öppnar ett sökfält som fungerar som ”Sök på sidan”: antal träffar, pilar för föregående/nästa (även över kapitelgränser) och markerade sökord.
- **Rättad menyanimation:** menyerna glider nu upp jämnt. Tidigare skrev animationen över centreringen så att menyn låg fel en kort stund och sedan hoppade på plats.

## Version 0.9 – färdigställd
- **306 författningar** (154 i första utgåvan av 0.9), med tyngdpunkt på polis, domstol, process och rättigheter, och i övrigt i samma ordning som Sveriges Rikes Lag. Bland annat ingår den nya **vapenlagen och vapenförordningen (2026)**. Lagar som redan är upphävda tas bort automatiskt, och ett kommande upphävande visas överst i lagen. Långa bilagor, till exempel barnkonventionens text, ligger i en egen del som öppnas vid behov.
- **Balkarna och deras anslutande författningar:** alla balkar visas som vanliga rader i katalogen. De anslutande lagarna hänger under sin balk som grenar i ett träd, utan att man behöver trycka fram dem.
- **Lag och förordning hänger ihop på paragrafnivå.** Uttryckliga hänvisningar kopplas som tidigare. Nu kopplas också förordningsparagrafer under samma rubrik som ett avsnitt i lagen, till exempel *Vanlig delgivning* i delgivningsförordningen och delgivningslagen. Förordningar med samma namnstam som en lag kopplas också, som brottsskadeförordningen och brottsskadelagen.
- **Startar direkt:** appen och katalogen visas från sparade kopior, och nya versioner hämtas i bakgrunden. Är något nytt visas *Ny version – tryck för att uppdatera*. Appen startar även utan nät.
- **Statusfältet** överst på iPhone har samma färg som appens toppfält, så det blir ingen skarv.
- **Byggt för hela lagboken:** sökindexet är uppdelat i små delar som hämtas vid behov: paragrafregistret i block om 2 000 paragrafer och orden i delar om högst cirka 60 kB. Därför klarar appen hela Sveriges Rikes Lag utan att starten eller sökningen blir långsammare.
- **Animationer:** jämna övergångar, menyer som glider upp och kan dras ned, och tryckrespons på rader och knappar.
- **Sparat** visar markeringar och anteckningar först, sedan favoriter, samlingar och bevakning.
- **Annat:** kapitelöversikt för stora lagar, sökfilter på typ (lag, förordning) och balk, hantering av offlineutrymme, och ett webbläsartest i CI som kör de viktigaste flödena i iPhone-storlek.

## Version 1.0
- **Hela svensk lag i appen: 1 853 författningar.** Det är 1 766 av 1 770 gällande lagar i SFS, alltså 99,8 %. Förordningarna, 87 av omkring 3 200, byggs ut i kommande versioner. Riksdagens förteckning över hela SFS har gåtts igenom, och varje gällande lag har lagts in med sin lagtext. Fyra lagar saknar text hos Riksdagen.
- **Placerade som i Sveriges Rikes Lag:** först grundlagarna, sedan balkarna i lagbokens ordning med sina anslutande författningar, nu även Byggningabalken och Handelsbalken med avtalslagen, köplagen, skuldebrevslagen m.fl. Därefter kommer 14 rättsområden. Placeringarna föreslogs automatiskt utifrån titel och departement och granskades sedan; 342 rättades för hand (`data/placement.json`).
- **Förkortningar** för alla författningar som har en vedertagen förkortning: SkolL, DelgF, IL, ML, ÅRL, HB med flera, totalt 327 unika. De syns i katalogen och i lagens rubrik och fungerar som snabbkoder, till exempel *SkolL 7:2*. Ett test stoppar dubbletter.
- **Katalogen:** avdelningar som kan fällas ihop och bara ritas när de öppnas, så att starten är lika snabb med 1 853 författningar. Överst finns snabbval för avdelningarna och ett **register A–Ö**.
- **Täckningsmätare** under Inställningar: hur stor del av gällande lagar och författningar som finns i appen, räknat mot Riksdagens förteckning.
- **Lagar utan paragrafer**, till exempel skatteavtal som gäller som lag, visas som lagtext med avtalet som bilaga.
- **Hänvisningar:** långa uppräkningar som avslutas med lagens namn ("… 12 kap. 64 §, allt jordabalken") och "balken" i promulgationslagar länkas rätt.
- **Månatlig kontroll** hittar även nya lagar i SFS och föreslår dem för granskning. Offlinenedladdningen hämtar sex filer åt gången.
- Genvägsrutorna har samma bredd oavsett namnets längd.

## Version 1.1
- **Förordningarna är med:** 3 252 av 3 423 gällande förordningar (95 %). Totalt finns nu 5 018 författningar i appen, alltså 91 % av alla gällande författningar i SFS och 99,9 % av lagarna. Resten är tillkännagivanden, myndighetsföreskrifter i SFS och förordningar som saknar text hos Riksdagen eller i praktiken är upphävda (`data/excluded.json`).
- **Förordningen hänger under sin lag:** 1 863 förordningar är kopplade till den lag de kompletterar, till exempel delgivningsförordningen under delgivningslagen och förordningar till anslutande lagar under sin balk. Kopplingen utgår från förordningens första paragrafer ("kompletterar lagen …", "med stöd av …"), namnstammen och hänvisningarna. Allmänna lagar som förvaltningslagen och offentlighets- och sekretesslagen räknas bara när förordningen uttryckligen kompletterar dem. Svaga kopplingar och förordningar utan lag har granskats för hand; 492 placeringar rättades (`data/placement.json`). Myndigheternas instruktioner har en egen avdelning.
- Långa förordningslistor, som årliga beloppsförordningar, visar de första åtta och resten under *Visa fler*.
- **Versionsnumret** syns uppe till höger.
- **Sökfältet följer med** när man scrollar i katalogen och lägger sig under toppfältet.
- Appen läser en kompakt katalog (`data/index/catalog.json`, cirka 110 kB över nätet), så starten förblir snabb med 5 000 författningar.
- Hänvisningar utan lagnamn i en förordning ("enligt 2 kap. 1 §") länkas till lagen förordningen kompletterar, om paragrafen inte finns i förordningen själv.

## Version 1.2
- **Granskning av all lagtext** (`scripts/audit.py`, körs i CI och efter varje månadsimport; rapport i `data/audit-report.md`):
  - *Gällande lydelse:* Riksdagen har ibland kvar både gammal och ny lydelse utan datummarkering. Tidigare visade appen då den äldre. Nu gäller lydelsen med den senaste ändringen, och den äldre visas hopfälld som "Tidigare lydelse (SFS …) · kan gälla enligt övergångsbestämmelser". Saknar en ny lydelse sitt ikraftträdandedatum hämtas det från lydelsen den ersätter. Ingen paragraf har längre två gällande lydelser.
  - *Ännu inte i kraft:* 442 paragrafer som träder i kraft senare visas avskilda, med streckad kant och datum, och räknas inte som gällande. 225 träder i kraft "när regeringen bestämmer".
  - *Riksdagens text släpar:* för 264 författningar anger Riksdagen en ändring (t.ex. BrB t.o.m. SFS 2026:1656) som ännu inte finns i den text Riksdagen publicerar. Lagen visar då en varning.
  - *Hänvisningar:* punktlistor efter en namngiven lag ("Följande bestämmelser i förvaltningslagen gäller inte: – 32 § …") och avstavade lagnamn länkas nu. Andelen länkade hänvisningar ökade från 95,9 % till 96,5 %.
  - Inga upphävda författningar, tomma eller sammanslagna paragrafer, felaktiga balk- eller lagkopplingar eller titelfel.
- **Favoriter:** en ☆ vid lagens rubrik och vid varje kapitel. Favoriterna ersätter avdelningsknapparna överst i katalogen (till exempel BrB, RB 24 kap., SkolL). De mest använda kommer först, och under *Ordna* går de att flytta och ta bort. Avdelningarna finns under *Avdelningar ▾*.
- **Lydelse vid datum:** i paragrafmenyn kan man välja ett datum och se lagen som den löd då, med markering av vad som skiljer sig från i dag. Från och med nu sparar varje månadsimport de lydelser som ersätts (`data/history/`).
- **Förarbeten:** "Ändrad genom SFS …" länkar till propositionen och betänkandet, hämtade från Riksdagens betänkanden (`scripts/forarbeten.py`). Riksdagens data kopplar betänkanden till ändringsförfattningar bara för ungefär 2001–2014, så länkar finns i dag för 1 987 ändringar från de åren.
- **Nytt i lagen:** en sida med det som ändrats vid varje import, där dina favoriter och bevakningar kommer först, och det som träder i kraft det närmaste året. En prick på fliken visar när det finns något nytt.
- **Källdatum** ("Kontrollerad mot Riksdagen …") i varje lags rubrik, och **Rapportera fel i texten** i paragrafmenyn, som öppnar ett färdigt ärende i projektets GitHub.
- Stora avdelningar ritas i omgångar och öppnas direkt.

## Version 1.3
- **Introduktion vid första starten:** ett bildspel i elva steg visar appens funktioner. Det tar upp hemskärmen, sök och snabbkoder, katalogens ordning, länkar och kopplingar, markeringar och anteckningar, favoriter, lydelse vid datum, Nytt i lagen, användning utan nät och integritet. Sist kommer ansvarsfriskrivningen, signerad Jonathan. Bildspelet visas aldrig igen när man har tryckt *Jag förstår*. Under *Inställningar → Visa introduktionen igen* går det att se det på nytt. Det går att svepa mellan bilderna, och *Hoppa över* leder direkt till det sista steget.

## Version 1.4
- **Introduktionen omskriven** med enklare och mer personligt språk. Den anger att texten hämtas från riksdagen.se och att Svensk författningssamling är den officiella källan.
- **Renare startsida:** överst finns bara *Register A–Ö*, *Nytt i lagen* (när det finns ändringar) och dina favoriter. Avdelningsknapparna är borttagna.
- **Anslutande författningar på en rad:** i stället för en lång lista visas "N anslutande förordningar ›", som öppnar en lista där myndigheternas instruktioner ligger för sig. En förordning visar "Kompletterar X ›". Paragrafkopplingarna är oförändrade.
- **Putsning:** en paragrafrubrik som upprepar rubriken ovanför visas inte, lagens namn står i sökvägen, förarbetslänkarna är diskreta ("prop." och "bet."), startbild i stället för vit skärm, vänligt meddelande när appen saknar nät vid första starten, och versionsmärket "Beta 1.4".
- **Om Lagboken** under Inställningar beskriver källa, kopplingar, integritet och kontakt. Där finns också Polisens FAP, som har flyttats från startsidan.
- **Rapportera fel** öppnar ett färdigt e-postmeddelande till jonathanlindblom@rocketmail.com med lagrum, länk, källa och version.
- **Bättre sökning:** balkar och lagar rankas före förordningar, och sökord i lagens namn väger tyngre. Vanliga ord som misshandel, beslag, rattfylleri, uppsägning och bodelning leder direkt till rätt lagrum.

## Version 1.5
- **Ny rubrikrad i lagarna:** lagens namn står överst med förkortning och kapitel under. Till höger sitter fyra lika stora knappar: ⌕ sök i lagen, ✎ penna, ☷ innehåll och ⋯ mer. Den gamla extraraden med Sök, Penna och Innehåll är borta, så lagtexten får mer plats.
- **En sökning i lagen:** ⌕ öppnar sökraden. Orden markeras i texten, räknaren visar "3 av 29", och ↑ ↓ hoppar mellan träffarna. Lagrum som "2:1" eller "rb 23 8b" öppnas direkt med Enter. Växeln *I hela lagboken* tar med sökordet till den stora sökningen. Ett nytt tryck på ⌕ stänger raden.
- **Pennan kan dra:** dra fingret över texten för att markera direkt. Tryck på första och sista ordet fungerar som förut, och lodräta drag rullar sidan.
- **Tydligare mörkt läge:** mörkare bakgrund, ljusare text och rubriker.
- Versionen står i ⋯-menyn när du läser en lag.

## Version 1.5.1
- **I hela lagboken stannar i lagen:** växeln i sökraden visar träffarna från hela lagboken i en lista direkt under sökfältet, utan att lämna lagen du läser. Tryck på *I Polislagen* för att gå tillbaka till sökningen i lagen.
- **Lugnare lagtext:** "Kompletteras av" och "Kompletterar" har samma gröna färg som övriga knappar i stället för vinrött, och "hänvisningar hit" har ingen ikon längre.

## Version 1.5.2
- **Nytt i lagen syns alltid** överst bredvid *Register A–Ö*, även innan första månadsimporten har gett några ändringar. Sidan visar då vad som träder i kraft det närmaste året.
- **Tydligare favoriter:** favoriterna är fyllda gröna knappar med en liten stjärna, lika låga som övriga knappar, så de syns tydligt även när man har många.

## Version 1.6
- **Alla paragrafer i ett intervall länkas:** "7–9 §§" och "24–28 kap." länkas som en helhet. Ett tryck öppnar en meny där man väljer paragraf eller kapitel, och 8 § i "7–9 §§" räknas nu också som hänvisad (syns under "hänvisningar hit"). Kapitel med bokstav ("3 a kap."), uppräknade kapitel ("3 och 4 kap. brottsbalken"), "samma balk", "nämnda lag" och listor som "Följande bestämmelser i myndighetsförordningen (2007:515): 2 §, 4 §, 9–18 §§ …" tolkas nu rätt. Granskningen av alla författningar visar att 96 % av paragrafintervallen och kapitelintervallen länkas. Resten avser oftast författningar som inte finns i lagboken. Omkring 180 hänvisningar som tidigare pekade på fel författning går nu till rätt lag.
- **Snabbkod för hela lagen:** *PL*, *BrB*, *polislagen* eller *1984:387* + Enter öppnar författningens början. Ämnesord som *husrannsakan* fortsätter att söka.
- **Stjärna överallt:** lagar och förordningar utan kapitel kan nu sparas som favorit med stjärnan vid rubriken.
- **Sök på lagens startsida:** ⌕ öppnar sökraden även på en lags översikt. ↑ ↓ öppnar kapitlet där träffen finns.
- **Internationella konventioner och avtal:** konventioner som gäller som svensk lag har tagits ut ur lagarnas bilagor och visas artikel för artikel, med rubriker, avdelningar och protokoll (`scripts/conventions.py`). Det gäller 119 konventioner och avtal med totalt 2 775 artiklar, bland annat Europakonventionen med protokoll 1, 4, 6, 7, 13 och 16, barnkonventionen och CISG. De ligger i en egen avdelning direkt efter grundlagarna. Sök, markeringar, anteckningar, favoriter och snabbkoder fungerar som för lagar (*EKMR 8*, *EKMR art. 6*, *Barnkonventionen 12*). "artikel 8 i Europakonventionen" i svensk lagtext och "artikel 5" inne i en konvention blir länkar. Lagen och konventionen länkar till varandra. Konventionerna uppdateras vid varje månadsimport.
- **Schengen och andra EU-förordningar** (Schengengränskoden, Schengenkonventionen, SIS-förordningarna, EU:s rättighetsstadga) finns inte i Svensk författningssamling utan på EUR-Lex. De kan läggas in på samma sätt när utvecklingsmiljön får nå eur-lex.europa.eu.

## Version 1.6.1
- **Inga gula notiser – texten är gällande lydelse.** riksdagen.se anger i varje författnings huvud hur långt texten är uppdaterad ("Ändrad: t.o.m. SFS …"). Den tidigare varningen byggde på att ändringsnumret skulle stå i någon paragraf, vilket det inte gör för ändringar av bilagor, övergångsbestämmelser och upphävanden. Varningen är borttagen, och lagens huvud visar "Ändrad t.o.m. SFS …".
- **Fullständighetskontroll vid varje import:** varje rad i riksdagen.se:s text jämförs med den tolkade texten (`data/completeness.json`, granskas i `scripts/audit.py`). Genomgången hittade och rättade tolkningsfel i omkring 2 100 författningar. Nu saknas ingen text i någon av de 5 018 författningarna. Exempel:
  - Brottsbalken 27 och 28 kap.: den kommande lydelsen ("träder i kraft den dag regeringen bestämmer") visades som gällande. Nu visas gällande lydelse, och den nya som kommande.
  - Bilagor efter övergångsbestämmelserna föll bort, till exempel högskoleförordningens examensordning och avfallsförordningens bilagor. Övergångsbestämmelser efter ett upphävt sista kapitel saknades, till exempel i avfallsförordningen och fastighetstaxeringslagen.
  - Paragrafer som avbröts mitt i en mening av en felmärkt rubrik i källan, till exempel RB 50:13. Avdelningsrubriker ("ANDRA AVDELNINGEN") som låg inklistrade i föregående paragraf.
  - Kapitel och paragrafer utan ankare i källan, till exempel privatuthyrningslagen 2 kap., 17 kap. försäkringsrörelselagen och 4–5 kap. lagen om internationellt polisiärt samarbete. Paragrafer med fel kapitelankare, till exempel växtskyddsförordningen och 4 a kap. i förordning 2014:854.
  - Riksdagsordningens 121 tilläggsbestämmelser visas nu som bestämmelser ("Tilläggsbestämmelse 4.3.1").
  - 638 lydelser där ändringsmarkeringen ("Lag (2010:1408).") stod kvar i texten.
- **Författningar som ännu inte gäller** (till exempel elmarknadslagen, som träder i kraft 1 januari 2027) märks som kommande, med datum på varje paragraf. Ingressen ("Regeringen föreskriver följande.") och avdelningarna (till exempel "Andra avdelningen – Om brotten") visas.
- **Sökpilarna går ord för ord:** varje förekomst är ett steg ("3 av 48"). Pilen scrollar så att ordet hamnar mitt på skärmen, och ordet i fokus har en egen, kraftigare markering.
- **Konventioner som lagtext:** Europakonventionen, barnkonventionen, CISG och andra konventioner och avtal på svenska ligger nu i själva lagen, efter lagens paragrafer, med protokoll som egna delar. Det gäller 139 lagar och 3 580 artiklar. Snabbkoderna fungerar fortfarande (*EKMR 8*, *Barnkonventionen*).


## Version 1.6.2
- **Kortare koppling till förordningar:** under en lagparagraf står nu bara antalet, till exempel "§ Kompletteras av 2 förordningar", på samma sätt som "2 hänvisningar hit". Ett tryck visar vilka förordningar och paragrafer det gäller.
- **Hänvisningar hit syns direkt efter en uppdatering:** lagtext och hänvisningsindex hämtas nu först från nätet, och den sparade kopian används bara utan nät. Tidigare visades den gamla sparade kopian vid första öppningen efter en uppdatering. Därför stod det till exempel inte under BrB 3:8 att 3:10 hänvisar dit ("7–9 §§"), trots att kopplingen redan fanns.
- **Fler hänvisningar tolkas rätt** (omkring 800 länkar nya eller rättade, täckning 97,8 %):
  - Listor under "följande bestämmelser i 23 kap. rättegångsbalken: – 4 § …, – 6 § …" och "bestämmelserna i 1 kap. om 1. … i 6–10 §§" avser det kapitlet och den lagen. Tidigare pekade de på samma nummer i den egna lagen.
  - Lagar med löpande paragrafnumrering över kapitlen, till exempel upphovsrättslagen och växellagen: "enligt 8 §" leder till rätt kapitel.
  - "10 kap. 18 respektive 19 §", "24 kap. 3 § respektive 5 § i skollagen" och bokstavsintervall som "8 b–d §§".

## Version 1.6.3
- **Snabbare start:** katalogen syns direkt när appen öppnas.
  - Katalogsidan sparas i telefonen och visas innan skripten har lästs in. Appen tar sedan över utan att rita om den.
  - Appen väntar inte längre på nätet. I 1.6.2 hämtades katalogen först från nätet, vilket kunde ge upp till 4 sekunders väntan på ett svagt nät. Nu visas den sparade kopian direkt, och en ny hämtas i bakgrunden.
  - Katalogen börjar hämtas redan i `index.html`, samtidigt som skripten läses in.
  - Appens tio skript är sammanslagna till en fil, `assets/lagboken.js`, som byggs med `node scripts/bundle.js`. Testerna kontrollerar att filen är aktuell.
  - Mörkt läge sätts innan sidan ritas, så att det inte blinkar vitt.
  - Lagtexten och hänvisningarna hit hämtas samtidigt. Hänvisningstolken och de övriga hämtningarna (status, Nytt i lagen, kopplingar) väntar tills första bilden är ritad.
  - I en simulerad långsam telefon syns katalogen efter omkring 100 ms i stället för omkring 230 ms.
- **Uppdateringar når fram:** när en ny kopia av en lag eller av dess hänvisningar har hämtats ritas den öppna lagen om på plats. Ett fel gjorde tidigare att den sparade kopian aldrig jämfördes med den nya. Raden "Ny version" och den uppdaterade katalogen kunde därför utebli, och en ändrad lag syntes först vid nästa öppning.

## Version 1.6.4
- **Ännu kortare start:** appens skript körs först när katalogen redan syns, och skriptfilen hämtas samtidigt som sidan ritas (`preload`).
  - Katalogfilen är en tredjedel mindre (548 kB i stället för 761 kB). Lagarna lagras i kolumner, och appen packar upp dem.
  - Status, kopplingar, Nytt i lagen och sökindexet hämtas först efter starten, så att de inte konkurrerar med de första trycken.
- **Starttid i appen:** under Inställningar → Om appen står hur lång tid den senaste starten tog i telefonen, dels tills katalogen syntes, dels tills appen var klar. Tiden räknas från att sidan börjar laddas. Tiden innan dess, när iOS startar själva appen, kan inte mätas inifrån appen.
- Prövat och förkastat: att lägga in stilarna direkt i `index.html` gjorde starten omkring 40 ms långsammare i mätningarna.

## Version 1.7
- Smeknamn och alternativa lagnamn i `data/law-aliases.json`, även för snabbkoder (t.ex. skjutlagen).
- Länkar till namngivna lagar och SFS-nummer utan paragrafnummer, bl.a. BrB 24:2.
- iPhone får en separat sifferpanel med kolon, bokstavstillägg och Gå efter exakt lagförkortning. Desktop visar inte panelen.
- Avstängd autokorrigering för globala sökfältet; ny serviceworker-version för uppdateringen.

## Version 1.7.1
- Den stora egna sifferpanelen på iPhone är ersatt av Apples inbyggda siffertangentbord. En kompakt rad vid sökfältet innehåller kolon, a/b/c för bokstavsparagrafer, ABC/123 och Gå.
- Sökfältets fokus behålls när en lagförkortning känns igen och vid kolontryck. Efter förkortningen sätts ett mellanslag automatiskt.
- Lagbok Desktop påverkas inte av de mobila tangentbordsfunktionerna.

## Version 1.7.2
- iOS använder enbart Apples inbyggda tangentbord med automatisk växling från bokstäver till siffror när en lagförkortning känns igen. Ingen specialbyggd tangentbordspanel finns kvar.
- Endast ett diskret kolon-/ABC-val och Gå inuti sökfältet, för kapitel-, paragraf- och bokstavsbeteckningar.
- Cacheversion och resurser uppdaterade för att undvika att nya skript blandas med gammal CSS i installerade webbappen. Desktop har oförändrad tangentbordshantering.

## Version 1.7.3
- På iPhone används fortfarande **Apples egna siffertangentbord**, utan HTML-sifferknappar.
- Kolon och Gå/Enter har flyttats till en smal, skärmfast tillbehörsrad **direkt ovanför** iOS-tangentbordet. `ABC` visas endast när bokstavsparagrafer är aktuella.
- Positioneringen följer `visualViewport` när iOS öppnar, flyttar eller stänger tangentbordet. Raden döljs när sökfältet inte längre är aktivt.
- Desktop får inte tillbehörsraden. Ny serviceworker-cache och versionsstyrda resurser för att förhindra blandade versioner i installerad iPhone-app.

## Version 1.7.4
- Återställer helt den vanliga sökrutan från före 1.7, med iPhones ordinarie tangentbord och manuell inmatning av t.ex. `BrB 24:1`.
- Tar bort specialbyggd sifferpanel, extra `:`/`Gå`-rader, inbyggda sökknappar, fokusbryggor och automatisk växling till numeriskt tangentbord. Sök med iOS ordinarie Retur/Sök.
- Behåller övriga nyheter från 1.7: registrerade lagsmeknamn och förbättrade juridiska hänvisningar. Ingen särskild Desktop-ändring behövs.
- Ny version och serviceworker-cache för att befintliga iPhone-installationer ska få uppdateringen.

## Version 1.7.5
- Toppraden (version, sök och meny) är skarp igen i appen på iPhones hemskärm. iOS 26 och senare lägger en egen oskärpa under statusfältet om inte ett fast fält med täckande bakgrund ligger överst; toppfältet är nu ett sådant (`position:sticky`).
- Ny version och serviceworker-cache så att befintliga installationer får uppdateringen. Appen behöver inte läggas till på nytt.

## Version 1.7.6
- **Rätt lydelse från första dagen:** när en ny lydelse träder i kraft visas den direkt, även när Riksdagens text inte anger att den gamla upphör. Den gamla ligger hopfälld som "Tidigare lydelse". Tidigare låg den gamla kvar som gällande, t.ex. i 4 kap. lagen om verksamhet med bostadskrediter efter den 20 november 2026.
- **Ny lagdata från riksdagen.se:** 49 nya författningar, och tre upphävda är borttagna (de antecknas i `data/excluded.json`).
- **Rättad tolkning av källan:** korta författningar delas inte längre vid en rad som råkar börja med ett paragrafnummer, paragrafer och rubriker som saknar ankare i källan (t.ex. 1 kap. 4 § vapenlagen) visas för sig, och författningar som ännu inte trätt i kraft visas som kommande. "Ny beteckning" räknas som att den gamla paragrafen upphör.
- **Lydelse vid datum** använder datumen i källan när en ersatt lydelse sparas, inte importdagen. Ändringar som bara beror på tolkningen loggas inte som lagändringar.
- **Granskningen** godtar det som har löpt ut sedan senaste importen, så att den inte blir röd bara för att ett datum passerar.

## Version 1.8.0
- **Polisens och åklagarnas föreskrifter som text:** alla gällande föreskrifter och allmänna råd från Polismyndigheten (PMFS, RPSFS, FAP) och Åklagarmyndigheten (ÅFS) finns nu i lagboken som vanlig text, 100 stycken, med kapitel, paragrafer, sökning, sparade markeringar och länkade hänvisningar som för övriga författningar. De ligger i två nya avdelningar och nås också från Polisens FAP under Om Lagboken. Snabbkoder som `FAP 104-4`, `PMFS 2016:6` och `ÅFS 2005:9` öppnar texten direkt.
- **Allmänna råd** visas i en egen ruta under den paragraf de hör till.
- **Tidigare PDF-visning av FAP är borttagen.** Gamla länkar till `#/fap/…` leder till texten. Varje föreskrift har en länk till originalet hos myndigheten.
- Texterna är omvandlade från myndigheternas PDF-filer och granskade. Tabeller är omskrivna till löpande text, och bilder och blanketter återges inte. Källtexterna ligger i `scripts/foreskrifter/texter/` och beskrivs i `scripts/foreskrifter/README.md`. Föreskrifterna uppdateras inte automatiskt.
- Ny version och serviceworker-cache så att befintliga installationer får uppdateringen.

## Version 1.8.1
- **Tydligare tabeller i föreskrifterna:** tabeller som är omskrivna till text visar nu varje rads namn i fetstil med en avdelare, och underposter (t.ex. Byxa m/07, SPT) och stycken i cellerna står för sig i stället för att flyta ihop. Gäller bl.a. polisens uniformer, ordningsvakter, skyddsvakter och bevakningsföretag. I källtexterna märks radnamn med `▪` och underposter med `▫`.
- Ny version och serviceworker-cache.

## Version 1.9.0
- **Tabeller och bilder som i originalet:** föreskrifternas tabeller visas nu som riktiga tabeller med samma kolumner och rubriker som i myndighetens PDF, och bilderna står på sin plats i tabellen eller texten. Gäller bl.a. polisens uniformer och gradbeteckningar, ordningsvakter, skyddsvakter, väktare, gränsövergångsställen, skjutbanor, motorsport på bana och sjöfartsskydd. Breda tabeller rullas i sidled, och en bild kan öppnas i full storlek.
- **Blanketter och bildbilagor** som tidigare bara hade en hänvisning till originalet visas nu som bild (RPSFS 1999:4 och RPSFS 2000:59).
- **Rättat innehåll:** bilagan till PMFS 2025:9 (säkerhetsbestämmelser för skjutbanor) och bilagan till RPSFS 2009:9 (uppbromsningssträckor) saknades som läsbar text och är nu inlagda. Begreppstabellen i 6 § PMFS 2016:10 hade tappat sin första kolumn.
- Bilderna ligger i `data/foreskrifter/` (cirka 2 MB) och sparas för offlineläsning när de har visats. Formatet beskrivs i `scripts/foreskrifter/README.md`.
- Ny version och serviceworker-cache.
