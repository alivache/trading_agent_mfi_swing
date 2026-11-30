"""H7 din IPOTEZE.md: regula H3 (RSI2) pe cele mai tranzactionate 100 de actiuni.

Universul se reconstruieste lunar din toate actiunile obisnuite, active SI delistate (lista din H4),
deci fara partinirea supravietuitorilor. Portofoliu de 10 locuri x 10%, cash 0%.

Etape (cache in cercetare/cache/h7/, reluabil):
  1. bare zilnice ajustate complet pentru ~6.900 de simboluri, pe loturi; se pastreaza doar simbolurile
     care au avut vreodata valoare medie pe 60 de zile >= PRAG_PREFILTRU (scurtatura de calcul,
     verificata in raport: a 100-a actiune a fiecarei luni trebuie sa fie peste prag);
  2. indicatori pe segmente continue (o pauza > 10 zile calendaristice incepe un segment nou);
  3. universul lunar, simularea portofoliului si raportul cu criteriul pre-inregistrat.

Rulare (in WSL, din radacina proiectului; ~30 min prima data, apoi din cache):
    ./venv/bin/python cercetare/h7_rsi2_actiuni.py
"""
import json
import math
import os
import pickle
import sys
from datetime import date, datetime

import numpy as np
import pandas as pd

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AICI)
sys.path.insert(0, os.path.dirname(AICI))

import gap_scanner                                         # noqa: E402
from analyst import NY                                     # noqa: E402
from backtest_zilnic import h3_rsi2, rsi_wilder            # noqa: E402

DIR = os.path.join(AICI, "cache", "h7")
UNIVERS_H4 = os.path.join(AICI, "cache", "h4", "univers.json")
START = datetime(2016, 1, 1, tzinfo=NY)
END = date(2026, 11, 27)
CALIBRARE = (date(2016, 1, 1), date(2021, 12, 31))
VERIFICARE = (date(2022, 1, 1), END)

TOP = 100
FEREASTRA_VALOARE = 60
PRET_MIN = 5.0
BARE_MIN = 200
PAUZA_MAX_ZILE = 10
PRAG_PREFILTRU = 50e6
RSI_PRAG = 10
LOCURI = 10
COST = 0.0005                     # pe sens
ZILE_AN = 252
LOT = 400


def _log(msg):
    print(f"[{datetime.now():%H:%M:%S}] {msg}", flush=True)


# ---------------------------------------------------------------- 1. date

def _df_bare(lista: list[dict]) -> pd.DataFrame:
    d = pd.DataFrame(lista)
    idx = pd.to_datetime(d["t"]).dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()
    return pd.DataFrame({"o": d["o"].to_numpy(float), "c": d["c"].to_numpy(float),
                         "v": d["v"].to_numpy(float)}, index=pd.DatetimeIndex(idx)).sort_index()


def descarca(client, simboluri: list[str]) -> dict[str, pd.DataFrame]:
    os.makedirs(os.path.join(DIR, "loturi"), exist_ok=True)
    capat = datetime(END.year, END.month, END.day, 20, tzinfo=NY)
    rezultat = {}
    for i in range(0, len(simboluri), LOT):
        cale = os.path.join(DIR, "loturi", f"lot_{i // LOT:03d}.pkl")
        if os.path.exists(cale):
            rezultat.update(pickle.load(open(cale, "rb")))
            continue
        grup = simboluri[i:i + LOT]
        brute = gap_scanner.bare(client, grup, "1Day", START, capat, ajustare="all")
        pastrate = {}
        for s, lista in brute.items():
            if len(lista) < FEREASTRA_VALOARE:
                continue
            df = _df_bare(lista)
            if (df["c"] * df["v"]).rolling(FEREASTRA_VALOARE).mean().max() >= PRAG_PREFILTRU:
                pastrate[s] = df
        pickle.dump(pastrate, open(cale, "wb"))
        rezultat.update(pastrate)
        _log(f"lot {i // LOT + 1}/{math.ceil(len(simboluri) / LOT)}: {len(pastrate)} simboluri pastrate")
    return rezultat


# ---------------------------------------------------------------- 2. indicatori (functii pure)

def prepara_simbol(df: pd.DataFrame, ultima_zi: pd.Timestamp) -> pd.DataFrame:
    """Indicatori calculati separat pe fiecare segment continuu de bare. `sfarsit` = ultima bara a unui
    segment care se termina inainte de ultima zi a datelor (delistare, simbol refolosit, oprire lunga)."""
    out = df.copy()
    pauza = out.index.to_series().diff().dt.days.fillna(0).to_numpy() > PAUZA_MAX_ZILE
    out["seg"] = np.cumsum(pauza)
    g = out.groupby("seg")["c"]
    out["run"] = out.groupby("seg").cumcount() + 1
    out["valoare"] = (out["c"] * out["v"]).groupby(out["seg"]).transform(
        lambda x: x.rolling(FEREASTRA_VALOARE, min_periods=FEREASTRA_VALOARE).mean())
    out["rsi"] = g.transform(lambda x: rsi_wilder(x, 2))
    out["s200"] = g.transform(lambda x: x.rolling(200, min_periods=200).mean())
    out["s5"] = g.transform(lambda x: x.rolling(5, min_periods=5).mean())
    ultima_din_seg = out["seg"].to_numpy() != np.append(out["seg"].to_numpy()[1:], -1)
    out["sfarsit"] = ultima_din_seg & (out.index < ultima_zi)
    return out


def matrice(prep: dict[str, pd.DataFrame], cal: pd.DatetimeIndex) -> tuple[list[str], dict]:
    simboluri = sorted(prep)
    A = {}
    for col in ("o", "c", "valoare", "rsi", "s200", "s5", "run"):
        A[col] = np.column_stack([prep[s][col].reindex(cal).to_numpy(float) for s in simboluri])
    A["sfarsit"] = np.column_stack([prep[s]["sfarsit"].reindex(cal).fillna(False).to_numpy(bool)
                                    for s in simboluri])
    A["are"] = ~np.isnan(A["c"])
    return simboluri, A


def univers_lunar(cal: pd.DatetimeIndex, A: dict, top: int = TOP) -> tuple[list, list]:
    """membri[t] = indicii celor `top` actiuni alese in ultima zi de bursa a lunii anterioare
    (None in prima luna). Intoarce si valoarea celei de-a `top`-a actiuni la fiecare alegere."""
    membri, a_top = [None] * len(cal), []
    curent = None
    for t in range(len(cal)):
        if t > 0 and cal[t].month != cal[t - 1].month:
            d = t - 1                                       # ultima zi a lunii anterioare
            ok = (A["are"][d] & (A["c"][d] >= PRET_MIN) & (A["run"][d] >= BARE_MIN)
                  & ~np.isnan(A["valoare"][d]))
            idx = np.flatnonzero(ok)
            alesi = idx[np.argsort(-A["valoare"][d][idx], kind="stable")][:top]
            curent = set(alesi.tolist())
            a_top.append((cal[d].date(), float(A["valoare"][d][alesi[-1]]) if len(alesi) else np.nan, len(alesi)))
        membri[t] = curent
    return membri, a_top


# ---------------------------------------------------------------- 3. simularea

def simuleaza(cal, A, membri, simboluri, locuri=LOCURI, executie="inchidere", cost=COST):
    """Portofoliu RSI2. executie="inchidere": semnal si executie la inchiderea zilei (ca H3);
    "deschidere": semnal la inchidere, executie la deschiderea urmatoarei bare.
    Intoarce (capitalul zilnic, tranzactiile, partea investita din capital)."""
    T = len(cal)
    o, c, rsi, s200, s5 = A["o"], A["c"], A["rsi"], A["s200"], A["s5"]
    are, sfarsit = A["are"], A["sfarsit"]
    cash, poz, tranz = 1.0, {}, []
    iesiri_asteptate, intrari_asteptate = set(), {}
    capital, expunere = np.empty(T), np.empty(T)

    def inchide(j, pret_iesire, zi, motiv):
        nonlocal cash
        p = poz.pop(j)
        cash += p["val"] * (1 - cost)
        tranz.append({"simbol": simboluri[j], "intrare": p["zi"], "iesire": zi, "motiv": motiv,
                      "randament": pret_iesire / p["pret_intrare"] - 1 - 2 * cost})

    for t in range(T):
        zi = cal[t].date()
        if executie == "deschidere":
            for j in sorted(iesiri_asteptate):
                if j in poz:
                    p = poz[j]
                    if are[t, j] and not np.isnan(o[t, j]):
                        p["val"] *= o[t, j] / p["pret"]
                        inchide(j, o[t, j], zi, "semnal")
                    else:
                        inchide(j, p["pret"], zi, "fara bara")
            iesiri_asteptate = set()
            for j, suma in sorted(intrari_asteptate.items()):
                if are[t, j] and not np.isnan(o[t, j]):
                    suma = min(suma, cash / (1 + cost))
                    if suma > 0:
                        cash -= suma * (1 + cost)
                        poz[j] = {"val": suma, "pret": o[t, j], "pret_intrare": o[t, j], "zi": zi}
            intrari_asteptate = {}
        for j, p in poz.items():                            # evaluare la inchidere
            if are[t, j]:
                p["val"] *= c[t, j] / p["pret"]
                p["pret"] = c[t, j]
        iesite_azi = set()
        for j in sorted(poz):
            if not are[t, j]:
                continue
            if sfarsit[t, j]:
                inchide(j, c[t, j], zi, "delistare")
                iesite_azi.add(j)
            elif c[t, j] > s5[t, j]:
                if executie == "inchidere":
                    inchide(j, c[t, j], zi, "semnal")
                else:
                    iesiri_asteptate.add(j)
                iesite_azi.add(j)
        valoare = cash + sum(p["val"] for p in poz.values())
        libere = locuri - (len(poz) - len(iesiri_asteptate))
        if libere > 0 and membri[t]:
            cand = [j for j in membri[t]
                    if are[t, j] and not sfarsit[t, j] and j not in poz and j not in iesite_azi
                    and rsi[t, j] < RSI_PRAG and c[t, j] > s200[t, j]]
            cand.sort(key=lambda j: (rsi[t, j], simboluri[j]))
            for j in cand[:libere]:
                suma = valoare / locuri
                if executie == "inchidere":
                    suma = min(suma, cash / (1 + cost))
                    if suma <= 0:
                        break
                    cash -= suma * (1 + cost)
                    poz[j] = {"val": suma, "pret": c[t, j], "pret_intrare": c[t, j], "zi": zi}
                else:
                    intrari_asteptate[j] = suma
        investit = sum(p["val"] for p in poz.values())
        capital[t] = cash + investit
        expunere[t] = investit / capital[t]
    return pd.Series(capital, index=cal), pd.DataFrame(tranz), pd.Series(expunere, index=cal)


def toate_semnalele(cal, A, membri, simboluri, cost=COST) -> pd.DataFrame:
    """H3 pe fiecare actiune separat, fara limita de locuri (intrare doar cand e in univers)."""
    tranz = []
    for j, s in enumerate(simboluri):
        intrare = None
        for t in np.flatnonzero(A["are"][:, j]):
            c = A["c"][t, j]
            if intrare is not None:
                if A["sfarsit"][t, j] or c > A["s5"][t, j]:
                    tranz.append({"simbol": s, "intrare": cal[intrare].date(), "iesire": cal[t].date(),
                                  "randament": c / A["c"][intrare, j] - 1 - 2 * cost})
                    intrare = None
                continue
            if (membri[t] and j in membri[t] and not A["sfarsit"][t, j]
                    and A["rsi"][t, j] < RSI_PRAG and c > A["s200"][t, j]):
                intrare = t
    return pd.DataFrame(tranz)


# ---------------------------------------------------------------- 4. raport

def fereastra(x, per):
    idx = x.index if isinstance(x, pd.Series) else pd.DatetimeIndex(x["iesire"])
    m = (idx >= pd.Timestamp(per[0])) & (idx <= pd.Timestamp(per[1]))
    return x[m]


def stat_portofoliu(r: pd.Series, r_spy: pd.Series) -> dict:
    r, x = r.to_numpy(), r_spy.reindex(r.index).fillna(0).to_numpy()
    n = len(r)
    X = np.column_stack([np.ones(n), x])
    coef, *_ = np.linalg.lstsq(X, r, rcond=None)
    rez = r - X @ coef
    se = math.sqrt(rez @ rez / (n - 2) * np.linalg.inv(X.T @ X)[0, 0])
    eq, eq_spy = np.cumprod(1 + r), np.cumprod(1 + x)
    return {"n": n, "cagr": eq[-1] ** (ZILE_AN / n) - 1, "vol": r.std(ddof=1) * math.sqrt(ZILE_AN),
            "sharpe": r.mean() / r.std(ddof=1) * math.sqrt(ZILE_AN),
            "cadere": float(np.max(1 - eq / np.maximum.accumulate(eq))),
            "alfa": coef[0] * ZILE_AN, "t_alfa": coef[0] / se, "beta": coef[1],
            "spy_cagr": eq_spy[-1] ** (ZILE_AN / n) - 1,
            "spy_sharpe": x.mean() / x.std(ddof=1) * math.sqrt(ZILE_AN),
            "spy_cadere": float(np.max(1 - eq_spy / np.maximum.accumulate(eq_spy)))}


def stat_tranz(tr: pd.DataFrame) -> dict:
    if tr.empty:
        return {"n": 0, "medie": np.nan, "t": np.nan, "castig": np.nan}
    x = tr["randament"]
    return {"n": len(x), "medie": x.mean(), "t": x.mean() / (x.std(ddof=1) / math.sqrt(len(x))),
            "castig": (x > 0).mean()}


def linie(eticheta, s, st):
    return (f"  {eticheta}: CAGR {s['cagr'] * 100:+.1f}%  vol {s['vol'] * 100:.1f}%  Sharpe {s['sharpe']:.2f}  "
            f"cadere {s['cadere'] * 100:.1f}%  alfa {s['alfa'] * 100:+.1f}%/an (t={s['t_alfa']:+.2f}) "
            f"beta {s['beta']:.2f} | tranz n={st['n']} medie {st['medie'] * 100:+.2f}% (t={st['t']:+.2f}) "
            f"castig {st['castig'] * 100:.0f}% | SPY: CAGR {s['spy_cagr'] * 100:+.1f}% "
            f"Sharpe {s['spy_sharpe']:.2f} cadere {s['spy_cadere'] * 100:.1f}%")


def raport(cal, A, membri, simboluri, a_top, spy, qqq):
    r_spy = spy["c"].reindex(cal).pct_change()
    praguri = [v for _, v, _ in a_top if not np.isnan(v)]
    print(f"\nUnivers: {len(simboluri)} simboluri trec prefiltrul; a {TOP}-a actiune lunara are valoarea "
          f"medie minima {min(praguri) / 1e6:.0f} mil. USD/zi (prefiltru {PRAG_PREFILTRU / 1e6:.0f} -> "
          f"{'OK' if min(praguri) >= PRAG_PREFILTRU else 'PREFILTRUL A TAIAT ACTIUNI - rezultat invalid'}); "
          f"luni cu sub {TOP} eligibile: {sum(1 for *_, n in a_top if n < TOP)}")

    cap, tr, exp = simuleaza(cal, A, membri, simboluri)
    r = cap.pct_change().fillna(0)
    print(f"\n== H7: {LOCURI} locuri, executie la inchidere, cost {COST * 100:.2f}% pe sens")
    for et, per in (("calibrare 2016-2021", CALIBRARE), ("VERIFICARE 2022 - 27 nov 2026", VERIFICARE)):
        rr = fereastra(r, per)
        rr = rr[rr.index >= cal[BARE_MIN]]                  # inainte de SMA200 nu exista semnale
        print(linie(et, stat_portofoliu(rr, r_spy), stat_tranz(fereastra(tr, per))))
    s = stat_portofoliu(fereastra(r, VERIFICARE), r_spy)
    st = stat_tranz(fereastra(tr, VERIFICARE))
    c1, c2, c3 = s["alfa"] > 0 and s["t_alfa"] > 2, s["sharpe"] >= s["spy_sharpe"], st["medie"] > 0
    print(f"  CRITERIU: (1) alfa > 0 cu t={s['t_alfa']:.2f} > 2: {'da' if c1 else 'NU'}; "
          f"(2) Sharpe {s['sharpe']:.2f} >= SPY {s['spy_sharpe']:.2f}: {'da' if c2 else 'NU'}; "
          f"(3) medie/tranzactie {st['medie'] * 100:+.2f}% > 0: {'da' if c3 else 'NU'} "
          f"-> {'TRECE' if c1 and c2 and c3 else 'NU trece'}")

    print("\n  -- raportat, nu decide (toate in perioada de verificare) --")
    ts = toate_semnalele(cal, A, membri, simboluri)
    for et, per in (("calibrare", CALIBRARE), ("verificare", VERIFICARE)):
        x = stat_tranz(fereastra(ts, per))
        print(f"  toate semnalele, fara limita de locuri ({et}): n={x['n']} medie {x['medie'] * 100:+.2f}% "
              f"t={x['t']:+.2f} (t naiv: tranzactiile din aceleasi zile sunt corelate) castig {x['castig'] * 100:.0f}%")
    for loc in (5, 20):
        c_, t_, _ = simuleaza(cal, A, membri, simboluri, locuri=loc)
        print(linie(f"{loc} locuri          ", stat_portofoliu(fereastra(c_.pct_change().fillna(0), VERIFICARE), r_spy),
                    stat_tranz(fereastra(t_, VERIFICARE))))
    c_, t_, _ = simuleaza(cal, A, membri, simboluri, executie="deschidere")
    print(linie("executie deschidere", stat_portofoliu(fereastra(c_.pct_change().fillna(0), VERIFICARE), r_spy),
                stat_tranz(fereastra(t_, VERIFICARE))))
    trv = fereastra(tr, VERIFICARE)
    print(f"  iesiri prin delistare/pauza: {(trv['motiv'] == 'delistare').sum()} din {len(trv)}; "
          f"durata medie {np.mean([(b - a).days for a, b in zip(trv['intrare'], trv['iesire'])]):.1f} zile calendaristice")
    rv = fereastra(r, VERIFICARE)
    ani = (1 + rv).groupby(rv.index.year).prod() - 1
    rs = fereastra(r_spy.fillna(0), VERIFICARE)
    ani_spy = (1 + rs).groupby(rs.index.year).prod() - 1
    print("  pe ani (H7 / SPY): " + "  ".join(f"{a}: {ani[a] * 100:+.1f}/{ani_spy[a] * 100:+.1f}" for a in ani.index))
    print(f"  partea investita din capital: medie {fereastra(exp, VERIFICARE).mean() * 100:.0f}%, "
          f"zile cu cel putin o pozitie {(fereastra(exp, VERIFICARE) > 0).mean() * 100:.0f}%")
    print("  cele mai frecvente simboluri: " + ", ".join(f"{k} {v}" for k, v in trv["simbol"].value_counts().head(12).items()))
    robot = pd.concat([h3_rsi2(d.rename(columns={"c": "close"}))["strategie"] for d in (spy, qqq)],
                      axis=1).fillna(0).mean(axis=1)
    comun = fereastra(robot, VERIFICARE).index.intersection(rv.index)
    print(f"  corelatia zilnica cu robotul RSI2 SPY+QQQ (verificare): {np.corrcoef(rv[comun], robot[comun])[0, 1]:.2f}")


def main():
    os.makedirs(DIR, exist_ok=True)
    client = gap_scanner.ClientDate()
    simboluri_h4 = json.load(open(UNIVERS_H4))
    _log(f"lista H4: {len(simboluri_h4)} actiuni obisnuite (active + delistate)")
    date_brute = descarca(client, simboluri_h4)
    ref = gap_scanner.bare(client, ["SPY", "QQQ"], "1Day", START,
                           datetime(END.year, END.month, END.day, 20, tzinfo=NY), ajustare="all")
    spy, qqq = _df_bare(ref["SPY"]), _df_bare(ref["QQQ"])
    cal = spy.index
    ultima = cal[-1]
    prep = {s: prepara_simbol(df[~df.index.duplicated()], ultima) for s, df in date_brute.items()}
    _log(f"{len(prep)} simboluri pregatite; calendar {cal[0].date()} - {ultima.date()} ({len(cal)} zile)")
    simboluri, A = matrice(prep, cal)
    membri, a_top = univers_lunar(cal, A)
    raport(cal, A, membri, simboluri, a_top, spy, qqq)


if __name__ == "__main__":
    main()
