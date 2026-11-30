"""H6 din IPOTEZE.md: momentum intraday pe SPY ("Noise Area", Zarattini/Aziz/Barbon 2024).

Doua etape, in ordinea fixata in pre-inregistrare:
  1. reproducere (verifica doar codul): 1 feb 2016 - 30 apr 2024, randamentele lunare comparate cu
     tabelul din anexa articolului; trece daca corelatia >= 0.8. In etapa asta datele de dupa
     30 apr 2024 nici nu se incarca.
  2. verificare (decide): 1 mai 2024 - 27 nov 2026, doar cu --verificare si doar daca reproducerea
     trece.

Rulare (in WSL, din radacina proiectului; prima data descarca ~11 ani de bare de 1 minut):
    ./venv/bin/python cercetare/h6_momentum_intraday.py
    ./venv/bin/python cercetare/h6_momentum_intraday.py --verificare
"""
import argparse
import math
import os
import pickle
import sys
from datetime import date, datetime, timedelta

import numpy as np
import pandas as pd

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AICI))

import gap_scanner                                         # noqa: E402
from analyst import NY                                     # noqa: E402

DIR = os.path.join(AICI, "cache", "h6")
DESCARCARE = (date(2015, 12, 1), date(2026, 11, 27))
REPRODUCERE = (date(2016, 2, 1), date(2024, 4, 30))
VERIFICARE = (date(2024, 5, 1), date(2026, 11, 27))

LOOKBACK = 14                  # zile pentru sigma (miscarea de la deschidere) si pentru volatilitatea SPY
MIN_VALORI_SIGMA = 10
PAS = 30                       # decizii la HH:00 si HH:30
TINTA_VOL = 0.02
LEVIER_MAX = 4.0
CAPITAL = 100_000.0
COST_ARTICOL = 0.0035 + 0.001  # USD pe actiune pe sens
COST_DECISIV = 0.01
COST_MARE = 0.02
PRAG_CORELATIE = 0.8
ZILE_AN = 252

# Randamentele lunare (%) din tabelul Q24 al articolului (versiunea din 3 feb 2025), 2016 - apr 2024.
ARTICOL_LUNAR = {
    2016: [-1.0, -1.9, 1.3, -1.4, 0.4, -7.3, -3.1, -5.2, 8.4, -5.0, 1.4, 0.7],
    2017: [-3.3, 0.9, 1.7, -3.3, -2.4, 0.4, -1.8, 3.6, -1.1, 2.9, -2.2, -2.3],
    2018: [3.5, 8.9, 7.2, 3.5, -4.7, 2.0, 6.2, -1.7, -3.5, 13.4, 3.0, 12.5],
    2019: [0.9, -0.7, 2.9, 0.9, -5.1, -0.5, 1.4, 6.8, -1.4, 2.6, -1.7, 1.0],
    2020: [5.3, 1.9, -0.5, -1.8, -0.2, 8.0, 0.1, -1.8, 14.3, 2.8, -1.1, -1.9],
    2021: [7.8, 3.1, 0.7, 6.1, 2.6, -1.0, 2.8, 1.7, 2.8, 3.3, -3.2, 4.1],
    2022: [-5.5, 2.8, 0.2, 9.0, 2.1, 0.5, 0.2, 6.3, -1.0, 5.8, 1.6, 0.7],
    2023: [2.9, -1.3, 7.8, 1.8, 2.9, 4.1, 2.2, 6.0, 2.9, -1.1, 0.5, 3.8],
    2024: [8.8, -1.5, -0.4, 5.8],
}


def _log(msg):
    print(f"[{datetime.now():%H:%M:%S}] {msg}", flush=True)


# ---------------------------------------------------------------- date

def calendar(client) -> dict[date, tuple[datetime, datetime]]:
    cale = os.path.join(DIR, "calendar.pkl")
    if os.path.exists(cale):
        return pickle.load(open(cale, "rb"))
    cal = client.get("/v2/calendar", {"start": DESCARCARE[0].isoformat(), "end": DESCARCARE[1].isoformat()},
                     trading=True)
    rez = {}
    for z in cal:
        d = date.fromisoformat(z["date"])
        rez[d] = (datetime.fromisoformat(f"{z['date']}T{z['open']}").replace(tzinfo=NY),
                  datetime.fromisoformat(f"{z['date']}T{z['close']}").replace(tzinfo=NY))
    pickle.dump(rez, open(cale, "wb"))
    return rez


def bare_simbol(client, simbol: str, pana_la: date) -> list[dict]:
    """Bare SIP de 1 minut, neajustate, pe luni (fiecare luna salvata separat in cache)."""
    toate = []
    an, luna = DESCARCARE[0].year, DESCARCARE[0].month
    while date(an, luna, 1) <= pana_la:
        cale = os.path.join(DIR, f"{simbol}_{an}-{luna:02d}.pkl")
        if os.path.exists(cale):
            lista = pickle.load(open(cale, "rb"))
        else:
            start = datetime(an, luna, 1, tzinfo=NY)
            urm = datetime(an + (luna == 12), luna % 12 + 1, 1, tzinfo=NY)
            capat = datetime(DESCARCARE[1].year, DESCARCARE[1].month, DESCARCARE[1].day, 20, tzinfo=NY)
            lista = gap_scanner.bare(client, [simbol], "1Min", start, min(urm, capat) - timedelta(minutes=1),
                                     ajustare="raw").get(simbol, [])
            pickle.dump(lista, open(cale, "wb"))
            _log(f"{simbol} {an}-{luna:02d}: {len(lista)} bare")
        toate += lista
        an, luna = an + (luna == 12), luna % 12 + 1
    return toate


def construieste_zile(bare: list[dict], cal: dict, pana_la: date) -> tuple[list[dict], list[date]]:
    """O intrare pe zi de bursa, doar sesiunea normala. Pe pozitia k (minute de la deschidere):
    O/C/V/VW ale barei care incepe la deschidere + k minute. Zilele cu sub 90% din bare lipsesc
    (raportate separat)."""
    df = pd.DataFrame(bare)
    df["t"] = pd.to_datetime(df["t"], utc=True).dt.tz_convert(NY)
    df["zi"] = df["t"].dt.date
    grupuri = dict(tuple(df.groupby("zi")))
    zile, lipsa = [], []
    for zi in sorted(cal):
        if zi > pana_la:
            break
        deschidere, inchidere = cal[zi]
        L = int((inchidere - deschidere).total_seconds() // 60)
        g = grupuri.get(zi)
        if g is not None:
            g = g[(g["t"] >= deschidere) & (g["t"] < inchidere)]
        if g is None or len(g) < 0.9 * L:
            lipsa.append(zi)
            continue
        k = ((g["t"] - deschidere).dt.total_seconds() // 60).astype(int).to_numpy()
        arr = {c: np.full(L, np.nan) for c in ("o", "c", "v", "vw")}
        for c in arr:
            arr[c][k] = g[c].to_numpy(dtype=float)
        zile.append({"zi": zi, "L": L, "O": arr["o"], "C": arr["c"], "V": arr["v"], "VW": arr["vw"]})
    return zile, lipsa


# ---------------------------------------------------------------- calcule pure

def preturi_si_vwap(O, C, V, VW) -> tuple[float, np.ndarray, np.ndarray]:
    """Deschiderea zilei; P[k] = pretul la deschidere + k minute (= inchiderea barei k-1, cu bare
    lipsa completate cu ultimul pret), k = 0..L; VWAP[k] din barele 0..k-1."""
    L = len(C)
    deschidere = O[0] if not np.isnan(O[0]) else O[~np.isnan(O)][0]
    P = np.empty(L + 1)
    P[0] = deschidere
    P[1:] = pd.Series(C).ffill().to_numpy()
    P[1:][np.isnan(P[1:])] = deschidere                   # inainte de prima bara existenta
    v = np.nan_to_num(V)
    pret_vw = np.where(np.isnan(VW), np.nan_to_num(C), VW)
    cum_v = np.concatenate([[0.0], np.cumsum(v)])
    cum_pv = np.concatenate([[0.0], np.cumsum(v * pret_vw)])
    with np.errstate(invalid="ignore", divide="ignore"):
        vwap = np.where(cum_v > 0, cum_pv / cum_v, np.nan)
    return float(deschidere), P, vwap


def sigma_miscari(miscari: np.ndarray) -> np.ndarray:
    """miscari[z, k] = |P[k]/deschidere - 1| (NaN unde ziua nu are ora k).
    sigma[z, k] = media pe ultimele LOOKBACK zile *anterioare* care au ora k (minim MIN_VALORI_SIGMA)."""
    sig = np.full_like(miscari, np.nan)
    for k in range(miscari.shape[1]):
        s = pd.Series(miscari[:, k]).dropna()
        m = s.rolling(LOOKBACK, min_periods=MIN_VALORI_SIGMA).mean().shift(1)
        sig[m.index.to_numpy(), k] = m.to_numpy()
    return sig


def semnal(pret: float, sus: float, jos: float, vwap: float) -> int:
    if np.isnan(vwap):
        vwap = pret
    if pret > max(sus, vwap):
        return 1
    if pret < min(jos, vwap):
        return -1
    return 0


def numar_actiuni(capital: float, deschidere: float, vol_spy: float, levier: bool) -> int:
    expunere = min(LEVIER_MAX, TINTA_VOL / vol_spy) if levier else 1.0
    return int(math.floor(capital * expunere / deschidere))


def simuleaza_zi(P, O, sig, baza_sus, baza_jos, vwap, actiuni: int, cost_ps: float) -> dict:
    """O zi: decizii la k = 30, 60, ... pana la L-30; executie la deschiderea barei k; totul se
    inchide la P[L]. Intoarce castigul in USD pe partea long si short, costul si numarul de
    schimbari de pozitie."""
    L = len(P) - 1
    poz, intrare = 0, 0.0
    rez = {"long": 0.0, "short": 0.0, "cost": 0.0, "schimbari": 0}

    def realizeaza(pret):
        if poz == 1:
            rez["long"] += (pret - intrare) * actiuni
        elif poz == -1:
            rez["short"] += (intrare - pret) * actiuni

    for k in range(PAS, L - PAS + 1, PAS):
        s = sig[k]
        noua = 0 if np.isnan(s) else semnal(P[k], baza_sus * (1 + s), baza_jos * (1 - s), vwap[k])
        if noua != poz:
            pret = O[k] if not np.isnan(O[k]) else P[k]
            realizeaza(pret)
            rez["cost"] += abs(noua - poz) * actiuni * cost_ps
            rez["schimbari"] += 1
            poz, intrare = noua, pret
    if poz != 0:
        realizeaza(P[L])
        rez["cost"] += actiuni * cost_ps
    return rez


# ---------------------------------------------------------------- simularea pe toate zilele

def pregateste(zile: list[dict], cal: dict) -> dict:
    zile_cal = sorted(cal)
    poz_cal = {z: i for i, z in enumerate(zile_cal)}
    L_max = max(z["L"] for z in zile)
    miscari = np.full((len(zile), L_max + 1), np.nan)
    for i, z in enumerate(zile):
        z["deschidere"], z["P"], z["vwap"] = preturi_si_vwap(z["O"], z["C"], z["V"], z["VW"])
        z["inchidere"] = z["P"][-1]
        miscari[i, 1:z["L"] + 1] = np.abs(z["P"][1:] / z["deschidere"] - 1)
    sig = sigma_miscari(miscari)
    inch = np.array([z["inchidere"] for z in zile])
    consecutive = np.array([i > 0 and poz_cal[zile[i]["zi"]] - poz_cal[zile[i - 1]["zi"]] == 1
                            for i in range(len(zile))])
    r = np.full(len(zile), np.nan)
    r[1:] = inch[1:] / inch[:-1] - 1
    r[~consecutive] = np.nan
    vol = pd.Series(r).rolling(LOOKBACK, min_periods=LOOKBACK).std(ddof=1).shift(1).to_numpy()
    return {"zile": zile, "sigma": sig, "r_spy": r, "vol": vol, "consecutive": consecutive}


def simuleaza(prep: dict, cost_ps: float, levier: bool = True) -> pd.DataFrame:
    zile, sig, vol = prep["zile"], prep["sigma"], prep["vol"]
    capital, linii = CAPITAL, []
    for i, z in enumerate(zile):
        if not prep["consecutive"][i] or np.isnan(vol[i]) or vol[i] <= 0:
            continue
        inch_ant = zile[i - 1]["inchidere"]
        actiuni = numar_actiuni(capital, z["deschidere"], vol[i], levier)
        d = simuleaza_zi(z["P"], z["O"], sig[i], max(z["deschidere"], inch_ant), min(z["deschidere"], inch_ant),
                         z["vwap"], actiuni, cost_ps)
        net = d["long"] + d["short"] - d["cost"]
        linii.append({"zi": z["zi"], "capital": capital, "actiuni": actiuni,
                      "expunere": actiuni * z["deschidere"] / capital, "long": d["long"],
                      "short": d["short"], "cost": d["cost"], "schimbari": d["schimbari"],
                      "r": net / capital, "r_spy": prep["r_spy"][i]})
        capital += net
    return pd.DataFrame(linii)


# ---------------------------------------------------------------- statistici

def statistici(df: pd.DataFrame) -> dict:
    r, n = df["r"].to_numpy(), len(df)
    eq = np.cumprod(1 + r)
    cadere = float(np.max(1 - eq / np.maximum.accumulate(eq)))
    x = df["r_spy"].to_numpy()
    X = np.column_stack([np.ones(n), x])
    coef, *_ = np.linalg.lstsq(X, r, rcond=None)
    rez = r - X @ coef
    s2 = rez @ rez / (n - 2)
    se_alfa = math.sqrt(s2 * np.linalg.inv(X.T @ X)[0, 0])
    eq_spy = np.cumprod(1 + x)
    return {
        "n": n, "medie_bp": r.mean() * 1e4, "t": r.mean() / (r.std(ddof=1) / math.sqrt(n)),
        "cagr": eq[-1] ** (ZILE_AN / n) - 1, "vol": r.std(ddof=1) * math.sqrt(ZILE_AN),
        "sharpe": r.mean() / r.std(ddof=1) * math.sqrt(ZILE_AN), "cadere": cadere,
        "zile_plus": (r > 0).mean(), "zile_cu_pozitie": (df["schimbari"] > 0).mean(),
        "alfa_an": coef[0] * ZILE_AN, "t_alfa": coef[0] / se_alfa, "beta": coef[1],
        "spy_cagr": eq_spy[-1] ** (ZILE_AN / n) - 1,
        "spy_sharpe": x.mean() / x.std(ddof=1) * math.sqrt(ZILE_AN),
        "spy_cadere": float(np.max(1 - eq_spy / np.maximum.accumulate(eq_spy))),
        "long_pct": df["long"].sum() / (df["long"].sum() + df["short"].sum()) if n else float("nan"),
    }


def fereastra(df: pd.DataFrame, per: tuple[date, date]) -> pd.DataFrame:
    return df[(df["zi"] >= per[0]) & (df["zi"] <= per[1])].reset_index(drop=True)


def tipareste(eticheta: str, s: dict):
    print(f"  {eticheta}: n={s['n']}  medie {s['medie_bp']:+.1f} bp/zi (t={s['t']:+.2f})  "
          f"CAGR {s['cagr'] * 100:+.1f}%  vol {s['vol'] * 100:.1f}%  Sharpe {s['sharpe']:.2f}  "
          f"cadere {s['cadere'] * 100:.1f}%  alfa {s['alfa_an'] * 100:+.1f}%/an (t={s['t_alfa']:+.2f}) "
          f"beta {s['beta']:+.2f}  | SPY: CAGR {s['spy_cagr'] * 100:+.1f}% Sharpe {s['spy_sharpe']:.2f} "
          f"cadere {s['spy_cadere'] * 100:.1f}%")


def lunar(df: pd.DataFrame) -> pd.Series:
    luna = pd.to_datetime(df["zi"]).dt.to_period("M")
    return (1 + df["r"]).groupby(luna.to_numpy()).prod() - 1


def pe_ani(df: pd.DataFrame) -> pd.Series:
    an = pd.to_datetime(df["zi"]).dt.year
    return (1 + df["r"]).groupby(an.to_numpy()).prod() - 1


def articol_lunar() -> pd.Series:
    return pd.Series({pd.Period(f"{a}-{l + 1:02d}", "M"): v / 100
                      for a, vals in ARTICOL_LUNAR.items() for l, v in enumerate(vals)})


# ---------------------------------------------------------------- etape

def reproducere(prep) -> bool:
    print("\n==== ETAPA 1: REPRODUCERE (1 feb 2016 - 30 apr 2024; verifica doar codul) ====")
    df = fereastra(simuleaza(prep, COST_ARTICOL), REPRODUCERE)
    tipareste("cost articol", statistici(df))
    tipareste("cost DECISIV 0.01", statistici(fereastra(simuleaza(prep, COST_DECISIV), REPRODUCERE)))
    noi, art = lunar(df), articol_lunar()
    comune = noi.index.intersection(art.index)
    corel = float(np.corrcoef(noi[comune], art[comune])[0, 1])
    ani_noi, ani_art = pe_ani(df), (1 + art).groupby(art.index.year).prod() - 1
    print("  pe ani (noi / articol): " + "  ".join(
        f"{a}: {ani_noi.get(a, float('nan')) * 100:+.1f}/{ani_art.get(a) * 100:+.1f}" for a in ani_art.index))
    dif = (noi[comune] - art[comune]).abs()
    print(f"  luni comparate: {len(comune)}; diferenta absoluta mediana {dif.median() * 100:.2f} pp, "
          f"cea mai mare {dif.max() * 100:.2f} pp ({dif.idxmax()})")
    ok = corel >= PRAG_CORELATIE
    print(f"  CRITERIU COD: corelatia lunara {corel:.3f} >= {PRAG_CORELATIE} -> "
          f"{'REPRODUCE (se poate rula verificarea)' if ok else 'NU reproduce: caut greseala, NU rulez verificarea'}")
    return ok


def verificare(prep, prep_qqq):
    print("\n==== ETAPA 2: VERIFICARE (1 mai 2024 - 27 nov 2026; DECIDE) ====")
    df = fereastra(simuleaza(prep, COST_DECISIV), VERIFICARE)
    s = statistici(df)
    tipareste("DECISIV (levier, 0.01/actiune)", s)
    c1 = s["medie_bp"] > 0 and s["t"] > 2
    c2 = s["alfa_an"] > 0 and s["t_alfa"] > 2
    c3 = s["cadere"] <= 0.25
    print(f"  CRITERIU: (1) medie > 0 cu t={s['t']:.2f} > 2: {'da' if c1 else 'NU'}; "
          f"(2) alfa > 0 cu t={s['t_alfa']:.2f} > 2: {'da' if c2 else 'NU'}; "
          f"(3) cadere {s['cadere'] * 100:.1f}% <= 25%: {'da' if c3 else 'NU'} "
          f"-> {'TRECE' if c1 and c2 and c3 else 'NU trece'}")
    print("\n  -- raportat, nu decide --")
    tipareste("cost articol      ", statistici(fereastra(simuleaza(prep, COST_ARTICOL), VERIFICARE)))
    tipareste("cost 0.02         ", statistici(fereastra(simuleaza(prep, COST_MARE), VERIFICARE)))
    tipareste("fara levier (1x)  ", statistici(fereastra(simuleaza(prep, COST_DECISIV, levier=False), VERIFICARE)))
    print(f"  long / short (USD, decisiv): {df['long'].sum():+,.0f} / {df['short'].sum():+,.0f}; "
          f"cost {df['cost'].sum():,.0f}; schimbari de pozitie/zi {df['schimbari'].mean():.2f}; "
          f"zile cu pozitie {s['zile_cu_pozitie'] * 100:.0f}%; expunere medie "
          f"{df['expunere'].mean():.2f}x (la plafon 4x: {(df['expunere'] > 3.9).mean() * 100:.0f}% din zile)")
    print("  pe ani: " + "  ".join(f"{a}: {v * 100:+.1f}%" for a, v in pe_ani(df).items()))
    print("  pe luni: " + "  ".join(f"{p}: {v * 100:+.1f}" for p, v in lunar(df).items()))
    if prep_qqq is not None:
        tipareste("QQQ (explorare)   ", statistici(fereastra(simuleaza(prep_qqq, COST_DECISIV), VERIFICARE)))


def incarca(client, cal, simbol: str, pana_la: date):
    zile, lipsa = construieste_zile(bare_simbol(client, simbol, pana_la), cal, pana_la)
    _log(f"{simbol}: {len(zile)} zile cu date, {len(lipsa)} zile lipsa"
         + (f" ({', '.join(map(str, lipsa[:10]))}{' ...' if len(lipsa) > 10 else ''})" if lipsa else ""))
    return pregateste(zile, cal)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verificare", action="store_true", help="ruleaza si perioada care decide")
    args = ap.parse_args()
    os.makedirs(DIR, exist_ok=True)
    client = gap_scanner.ClientDate()
    cal = calendar(client)
    pana_la = DESCARCARE[1] if args.verificare else REPRODUCERE[1]
    prep = incarca(client, cal, "SPY", pana_la)
    if not reproducere(prep):
        sys.exit(1)
    if args.verificare:
        verificare(prep, incarca(client, cal, "QQQ", pana_la))


if __name__ == "__main__":
    main()
