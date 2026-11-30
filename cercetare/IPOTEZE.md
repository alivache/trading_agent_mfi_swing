# Ipoteze pre-înregistrate — 14 noiembrie 2026

Scrise **înainte** de rularea oricărui test din acest director. Regulile și criteriile de mai jos
nu se modifică după ce văd rezultatele. Orice variantă testată ulterior se raportează separat,
ca explorare, nu ca rezultat principal.

## Cadru comun

- **Date:** bare SIP Alpaca (planul gratuit permite istoricul SIP mai vechi de 15 minute), din
  4 ianuarie 2016 până la 13 noiembrie 2026.
- **Perioade:** *calibrare* 2016–2021 (doar verificare de bun-simț, parametrii vin din literatură,
  nu se optimizează), *verificare* 2022 – 13 nov 2026. **Decide doar perioada de verificare.**
- **Execuție fără privit în viitor:** un semnal calculat la închiderea zilei *t* se execută la
  deschiderea zilei *t+1* (H1, H2) sau la închiderea zilei *t* doar dacă semnalul folosește
  exclusiv date până la *t* inclusiv și ordinul e de tip „market on close” (H3).
- **Costuri:** ETF-uri 0.05% pe sens (0.10% dus-întors); acțiuni cu gap 0.25% pe sens (0.50%
  dus-întors), fără taxa de împrumut pentru short (necunoscută; limitare declarată).
- **Bani neinvestiți:** randament 0 (conservator; în realitate ar câștiga dobânda).
- **Repere:** cumpărare și păstrare SPY, respectiv QQQ, pe aceeași perioadă.

## H1 — Urmărirea trendului pe indice

- **Regula:** dețin SPY când închiderea e peste media simplă pe 200 de zile, altfel stau în cash.
  La fel, separat, pentru QQQ.
- **Ce măsor:** randament anual (CAGR), volatilitate, Sharpe (fără rata fără risc), cădere maximă,
  procentul timpului investit, număr de tranzacții.
- **Trece dacă**, în perioada de verificare, pentru SPY **și** pentru QQQ:
  Sharpe ≥ Sharpe-ul cumpărării și păstrării **și** căderea maximă ≤ 70% din cea a cumpărării
  și păstrării.

## H2 — Rotație pe sectoare după momentum

- **Univers:** cele 9 ETF-uri sectoriale SPDR existente din 2016: XLB, XLE, XLF, XLI, XLK, XLP,
  XLU, XLV, XLY.
- **Regula:** la ultima zi de bursă a fiecărei luni, clasez sectoarele după randamentul pe
  6 luni excluzând ultima lună (de la t−126 la t−21 zile de bursă); dețin primele 3, ponderi
  egale, din deschiderea următoarei zile. Filtru absolut: un sector din top 3 cu randament
  negativ pe 6–1 luni e înlocuit cu cash.
- **Trece dacă**, în perioada de verificare: randament anual peste SPY **și** Sharpe peste SPY.

## H3 — Revenire pe termen scurt la indice

- **Regula (Connors, RSI pe 2 zile):** cumpăr SPY la închidere când RSI(2) < 10 și închiderea e
  peste media pe 200 de zile; vând la închidere când închiderea trece peste media pe 5 zile.
  La fel, separat, pentru QQQ. O singură poziție odată.
- **Ce măsor:** câștigul mediu pe tranzacție după costuri, rata de câștig, timpul investit,
  Sharpe calculat pe toate zilele (inclusiv cele în cash).
- **Trece dacă**, în perioada de verificare, pentru SPY **și** QQQ: câștigul mediu pe tranzacție
  după costuri > 0 cu t > 2 **și** Sharpe-ul strategiei ≥ Sharpe-ul cumpărării și păstrării.

## H4 — Short pe gap-urile în sus (întoarcerea gap-ului)

Motivat de replay-ul aug–nov 2026 (gap-urile în sus au pierdut −2.47% pe candidat față de QQQ,
t = −4.6). Aici se verifică dacă efectul există pe mulți ani și dacă rezistă unui stop realist.

- **Univers:** toate acțiunile americane obișnuite de pe NYSE/NASDAQ/AMEX, **inclusiv cele delistate
  între timp** (dacă Alpaca le are în lista de active inactive), ca să reduc partinirea
  supraviețuitorilor.
- **Candidați într-o zi:** gap la deschidere = deschidere / închiderea anterioară − 1 ≥ 5%;
  închiderea anterioară ≥ 5 USD; media valorii tranzacționate pe ultimele 20 de zile ≥ 5 milioane USD
  (lichiditate și șanse mai bune de împrumut). Maxim 10 pe zi, după valoarea tranzacționată.
  Gap-ul la deschidere e cunoscut la 9:30, momentul intrării, deci nu e privit în viitor.
- **Regula:** short la prețul de deschidere al primei bare de 1 minut; **stop la +10%** față de
  intrare, verificat minut cu minut (dacă o bară deschide deja peste stop, execuția e la
  deschiderea ei, nu la stop); altfel acoperire la închiderea barei de 15:49 (închidere − 10 min;
  12:49 în zilele scurte). Cost 0.50% dus-întors.
- **Ce măsor:** câștigul mediu pe tranzacție, mediana, rata de câștig, media pe zile și t-ul ei,
  procentul de zile pozitive, rezultatul pe fiecare an, cea mai rea zi. Stopurile de 5% și 20% se
  raportează doar ca sensibilitate, nu decid.
- **Trece dacă**, în perioada de verificare: media zilnică > 0 după costuri cu t > 2 **și**
  cel puțin 4 din cei 5 ani (2022–2026) pozitivi.
- **Limitări declarate:** nu știu ce acțiuni erau ușor de împrumutat istoric; taxa de împrumut nu e
  inclusă; opririle de tranzacționare apar doar ca lipsă de bare.

## H5 — Regula H3 pe alți ETF-i (adăugat 18 noiembrie 2026, înainte de rulare)

Motivat de cererea de a extinde robotul RSI2 dincolo de SPY și QQQ. Scris înainte să văd vreun
rezultat pe simbolurile de mai jos; cadrul comun (date, perioade, costuri 0.05% pe sens, cash = 0)
rămâne cel de sus.

- **Univers (11 ETF-uri, fixat acum):** IWM (Russell 2000), DIA (Dow Jones) și cele 9 SPDR
  sectoriale din H2: XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY. Nu adaug alte simboluri după
  ce văd rezultatele.
- **Regula:** exact H3, neschimbată (RSI Wilder pe 2 zile < 10 și închiderea > SMA200 → cumpăr la
  închidere; vând la închidere când închiderea > SMA5). Niciun parametru nu se ajustează pe simbol.
- **Testare multiplă:** 11 teste simultane. Cu pragul t > 2 al lui H3, șansa ca măcar unul să
  treacă din întâmplare e mare. Corecție Bonferroni pentru 11 teste (α = 0.05/11, bilateral):
  **t > 2.85**.
- **Un simbol trece dacă**, în perioada de verificare: câștigul mediu pe tranzacție după costuri
  > 0 cu **t > 2.85** **și** Sharpe-ul strategiei ≥ Sharpe-ul cumpărării și păstrării aceluiași
  simbol. Doar simbolurile care trec se pot adăuga în robot.
- **Raportat, dar nu decide:** simbolurile cu 2 < t ≤ 2.85 („promițătoare”, nu se adaugă);
  rezultatul din calibrare; cât de des un simbol e în poziție în aceleași zile cu SPY (dacă
  intră mereu odată cu SPY, adaugă concentrare, nu diversificare); numărul maxim de poziții
  deschise simultan pe SPY + QQQ + simbolurile care trec (contează pentru capitalul de paper,
  ~97.000 USD la 10.000 pe simbol).

## H6 — Momentum intraday pe SPY („Noise Area”) (adăugat 30 noiembrie 2026, înainte de rulare)

Sursa: Zarattini, Aziz, Barbon, *Beat the Market: An Effective Intraday Momentum Strategy for
S&P500 ETF (SPY)*, prima versiune 10 mai 2024 (date IQFeed mai 2007 – aprilie 2024), versiunea
din 3 februarie 2025. Raportat în articol, după costuri: 19,6%/an, Sharpe 1,33, cădere maximă 25%,
12 bp/zi cu t = 5,34 pe 2.620 de zile. Nu am rulat nimic pe SPY intraday înainte de a scrie asta.
Cadrul comun de sus **nu** se aplică la perioade și costuri; tot ce diferă e scris aici.

### Regula (versiunea finală din articol, „Curr.Band + VWAP, Dyn.”; parametrii lor, neschimbați)

Bare SIP de 1 minut, neajustate, doar sesiunea normală. Bara Alpaca e etichetată cu ora de
început, deci „prețul la ora T” = închiderea barei care începe la T − 1 minut.

1. **Mișcarea de la deschidere:** pentru fiecare zi *d* și oră T,
   `mișcare(d, T) = |preț(d, T) / deschidere(d) − 1|`, unde deschiderea = deschiderea barei de 9:30.
2. **σ(t, T)** = media mișcării la ora T pe ultimele **14** zile de bursă dinaintea zilei *t* care au
   bară la ora T (în zilele scurte lipsesc orele de după 13:00). Fără cel puțin 10 valori → nu se
   tranzacționează la ora aceea.
3. **Benzile:** `sus = max(deschidere_t, închidere_{t−1}) × (1 + σ)`,
   `jos = min(deschidere_t, închidere_{t−1}) × (1 − σ)`; multiplicator de volatilitate = 1.
   Închiderea_{t−1} = închiderea ultimei bare a sesiunii anterioare.
4. **VWAP** al zilei, din barele de la 9:30 până la T (Σ vw·v / Σ v, doar ore normale).
5. **Decizia, doar la HH:00 și HH:30, de la 10:00 până la 15:30** (în zilele scurte, până la
   ultima jumătate de oră dinaintea închiderii). Folosește prețul la ora T:
   - long dacă preț > max(sus, VWAP);
   - short dacă preț < min(jos, VWAP);
   - altfel fără poziție (asta e și stopul: un long ținut dispare când prețul nu mai e peste
     max(sus, VWAP), iar trecerea direct în banda opusă îl inversează).
6. **Execuția** la deschiderea barei de la ora T (un ordin market trimis imediat după T).
   **Tot se închide** la închiderea ultimei bare a sesiunii. Nimic peste noapte.
7. **Mărimea:** acțiuni = ⌊ capital_{t−1} × min(4, 2% / σ_SPY) / deschidere_t ⌋, fixă toată ziua;
   σ_SPY = abaterea standard (n − 1) a ultimelor 14 randamente zilnice închidere-la-închidere.
   Capital inițial 100.000 USD, cu reinvestire.

### Perioade

- **Reproducere** (verifică doar codul, nu decide): 1 februarie 2016 – 30 aprilie 2024, în
  eșantionul articolului. Comparăm randamentele lunare cu tabelul lunar din anexa articolului
  (Q4/Q24). **Codul e considerat corect dacă corelația lunară ≥ 0,8.** Dacă nu e, caut greșeli
  de implementare față de textul articolului: nu schimb parametri, iar fiecare corectură se
  notează aici. **Perioada de verificare nu se rulează până nu trece reproducerea** (scriptul o
  calculează doar cu un flag separat).
- **Verificare (decide):** 1 mai 2024 – 27 noiembrie 2026, adică doar după publicare (~650 de zile).

### Costuri

- **Decisiv:** 0,01 USD pe acțiune pe sens (spread plus taxe la Alpaca; ~2× ce folosește articolul).
- Raportat: costul din articol (0,0035 + 0,001 USD pe acțiune pe sens) și 0,02 USD pe acțiune pe sens.

### Trece dacă, în perioada de verificare, cu costul decisiv:

1. randamentul zilnic mediu al capitalului > 0 cu **t > 2**; **și**
2. alfa din regresia randamentului zilnic pe randamentul zilnic SPY > 0 cu **t > 2**
   (lecția din v3: să nu fie beta deghizat); **și**
3. căderea maximă ≤ 25% (cât raportează articolul pe 17 ani).

**Putere declarată:** cu deviația zilnică din articol (~1,15%), pe ~650 de zile, un avantaj
neschimbat (12 bp/zi) dă t ≈ 2,7, deci ~75% șanse să treacă. Un avantaj înjumătățit după
publicare (tipic, McLean & Pontiff) dă t ≈ 1,3, deci ~25% șanse. Un „nu trece” nu dovedește că
avantajul e zero. Totuși, regula rămâne: nu se construiește.

### Raportat, nu decide

Varianta fără levier (100% din capital); cele două costuri alternative; partea long și partea
short separat; rezultatul pe fiecare an; reproducerea 2016–2024 (randamente, Sharpe, cădere);
aceleași reguli pe QQQ (doar explorare: articolul spune că merge și pe Nasdaq, deci nu e un test
independent); zilele cu date lipsă.

### Limitări declarate

Levierul de 4× pe paper e posibil. Pe bani reali, tranzacționarea intraday cere regula PDT
(istoric 25.000 USD în cont; de verificat regula în vigoare). Execuția presupune ordine market
la fiecare jumătate de oră, fără impact pe preț (corect la sume mici pe SPY).

## H7 — Regula H3 (RSI2) pe cele mai tranzacționate 100 de acțiuni (adăugat 30 noiembrie 2026, înainte de rulare)

Motivat de faptul că H3 e singura ipoteză care a trecut. Pe acțiuni individuale sunt mult mai multe
tranzacții decât pe SPY/QQQ, deci testul are putere mai mare. Nu am rulat regula pe acțiuni înainte.
Cadrul comun de sus se aplică (date SIP ajustate complet, cost 0,05% pe sens, cash = 0%),
cu verificarea extinsă până la 27 noiembrie 2026.

### Universul (fără părtinirea supraviețuitorilor)

Alpaca nu are componența istorică a S&P 100. Lista de azi ar conține doar firmele care au
supraviețuit, așa că folosesc un echivalent reconstruit lună de lună:

- Pornesc de la toate acțiunile obișnuite NYSE/NASDAQ/AMEX, **active și delistate**: lista și
  filtrul din H4 (`cercetare/cache/h4/univers.json`, `e_actiune_obisnuita`).
- În ultima zi de bursă a fiecărei luni, folosind doar date până în acea zi inclusiv, păstrez
  primele **100** după valoarea medie tranzacționată pe 60 de zile (închidere × volum). Condiții:
  închidere ≥ 5 USD și cel puțin 200 de bare fără o pauză mai mare de 10 zile calendaristice
  (pauza poate însemna că simbolul a fost refolosit de altă firmă). Cele 100 pot primi intrări noi
  în luna următoare. O poziție deja deschisă se închide după regulă, chiar dacă acțiunea iese din
  univers.
- Limită declarată: criteriul e lichiditatea, nu capitalizarea. Intră și ADR-uri și acțiuni foarte
  tranzacționate, fără să fie neapărat mari (de ex. „meme”). Nu e S&P 100 exact.

### Regula (H3 neschimbată, pe fiecare acțiune)

- Cumpăr la închidere când RSI Wilder(2) < 10 și închiderea > SMA200. Vând la închidere când
  închiderea > SMA5. Prețuri ajustate complet (split + dividende).
- **Portofoliul:** maxim **10** poziții, fiecare de 10% din capitalul de la închiderea zilei de
  intrare. Dacă într-o zi sunt mai multe semnale decât locuri libere, intră cele cu RSI(2) cel mai
  mic (la egalitate, ordine alfabetică). O acțiune deja deținută nu se mai cumpără o dată.
  Restul banilor stă în cash (0%).
- **Delistare sau pauză în date:** poziția se închide la ultima închidere disponibilă. Limită
  declarată: o prăbușire de după ultima bară nu se vede.

### Perioade

Calibrare 2016–2021 (doar verificare de bun-simț). **Verificare 1 ianuarie 2022 – 27 noiembrie 2026
(decide).**

### Trece dacă, în perioada de verificare, pentru portofoliu:

1. alfa din regresia randamentului zilnic al portofoliului pe randamentul zilnic SPY > 0 cu
   **t > 2**; **și**
2. Sharpe-ul portofoliului ≥ Sharpe-ul cumpărării și păstrării SPY; **și**
3. câștigul mediu pe tranzacție după costuri > 0.

### Raportat, nu decide

Toate semnalele fără limită de locuri (n, medie, t pe tranzacție); variantele cu 5 și 20 de
locuri; intrare și ieșire la deschiderea zilei următoare în loc de închidere (robotul real nu
prinde închiderea exactă); rezultatul pe fiecare an; expunerea medie; câte tranzacții sunt în
acțiuni delistate între timp; corelația cu robotul RSI2 de pe SPY/QQQ.

## Ce urmează după rezultate

- Ce nu trece criteriul **nu** se construiește, oricât de aproape ar fi.
- Ce trece se construiește întâi ca robot pe paper, cu aceleași reguli, și se compară live cu
  testul înainte de orice altceva.
