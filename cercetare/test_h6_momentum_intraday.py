"""Teste pentru h6_momentum_intraday.py: capcanele care ar falsifica rezultatul H6
(privit in viitor, semnul short-ului, executia, dimensionarea)."""
import math

import numpy as np
import pytest

from h6_momentum_intraday import (PAS, numar_actiuni, preturi_si_vwap, semnal, sigma_miscari,
                                  simuleaza_zi)

L = 390


def zi_plata(pret=100.0):
    """Bare constante: deschidere = inchidere = pret, volum 1."""
    O = np.full(L, pret)
    C = np.full(L, pret)
    return O, C, np.ones(L), C.copy()


def test_semnal_long_short_si_zona_neutra():
    assert semnal(101, sus=100.5, jos=99.5, vwap=100) == 1
    assert semnal(101, sus=100.5, jos=99.5, vwap=101.5) == 0        # peste banda dar sub VWAP
    assert semnal(99, sus=100.5, jos=99.5, vwap=100) == -1
    assert semnal(99, sus=100.5, jos=99.5, vwap=98) == 0            # sub banda dar peste VWAP
    assert semnal(100, sus=100.5, jos=99.5, vwap=100) == 0


def test_pretul_la_ora_k_e_inchiderea_barei_anterioare():
    O, C, V, VW = zi_plata()
    C[29] = 105.0                                                    # bara 9:59, se inchide la 10:00
    deschidere, P, _ = preturi_si_vwap(O, C, V, VW)
    assert deschidere == 100.0
    assert P[PAS] == 105.0 and P[PAS + 1] == 100.0


def test_vwap_foloseste_doar_barele_terminate():
    O, C, V, VW = zi_plata()
    VW[30:] = 200.0                                                  # bara de la 10:00 inca nu s-a terminat la 10:00
    _, _, vwap = preturi_si_vwap(O, C, V, VW)
    assert vwap[PAS] == pytest.approx(100.0)


def test_sigma_nu_vede_ziua_curenta():
    m = np.full((20, 3), 0.01)
    m[15, 1] = 0.50                                                  # miscare uriasa in ziua 15
    sig = sigma_miscari(m)
    assert sig[15, 1] == pytest.approx(0.01)                         # ziua 15 nu se foloseste pe ea insasi
    assert sig[16, 1] > 0.01
    assert np.isnan(sig[5, 1])                                       # sub 10 zile de istoric


def test_sigma_sare_zilele_fara_ora_respectiva():
    m = np.full((20, 2), 0.01)
    m[10, 1] = np.nan                                                # zi scurta
    m[:10, 1] = 0.02
    sig = sigma_miscari(m)
    # in ziua 11, ultimele 14 zile *cu valoare* sunt 0..9 (0.02) si nimic altceva: ziua 10 nu conteaza
    assert sig[11, 1] == pytest.approx(0.02)


def test_trend_in_sus_aduce_castig_long():
    O, C, V, VW = zi_plata()
    urcare = np.linspace(100, 110, L)
    O[:], C[:], VW[:] = urcare, urcare, urcare
    deschidere, P, vwap = preturi_si_vwap(O, C, V, VW)
    sig = np.full(L + 1, 0.001)
    r = simuleaza_zi(P, O, sig, deschidere, deschidere, vwap, actiuni=10, cost_ps=0.0)
    assert r["long"] > 0 and r["short"] == 0
    # intrare la deschiderea barei de 10:00, iesire la ultima inchidere
    assert r["long"] == pytest.approx((C[-1] - O[PAS]) * 10)


def test_short_castiga_cand_pretul_se_prabuseste_si_nu_depaseste_100():
    O, C, V, VW = zi_plata()
    cadere = np.linspace(100, 10, L)                                 # -90%
    O[:], C[:], VW[:] = cadere, cadere, cadere
    deschidere, P, vwap = preturi_si_vwap(O, C, V, VW)
    sig = np.full(L + 1, 0.001)
    r = simuleaza_zi(P, O, sig, deschidere, deschidere, vwap, actiuni=1, cost_ps=0.0)
    assert r["short"] > 0 and r["long"] == 0
    assert r["short"] == pytest.approx(O[PAS] - C[-1])
    assert r["short"] / O[PAS] < 1.0


def test_fara_miscare_nu_tranzactioneaza_si_nu_costa():
    O, C, V, VW = zi_plata()
    deschidere, P, vwap = preturi_si_vwap(O, C, V, VW)
    r = simuleaza_zi(P, O, np.full(L + 1, 0.001), deschidere, deschidere, vwap, actiuni=100, cost_ps=0.01)
    assert r == {"long": 0.0, "short": 0.0, "cost": 0.0, "schimbari": 0}


def test_decizia_nu_depinde_de_pretul_de_dupa_ora_deciziei():
    O, C, V, VW = zi_plata()
    C[29] = 101.0                                                    # la 10:00 pretul e peste banda
    O2, C2 = O.copy(), C.copy()
    C2[30:] = 50.0                                                   # dupa 10:00 se prabuseste
    sig = np.full(L + 1, 0.001)
    d1, P1, v1 = preturi_si_vwap(O, C, V, C.copy())
    d2, P2, v2 = preturi_si_vwap(O2, C2, V, C2.copy())
    assert semnal(P1[PAS], d1 * 1.001, d1 * 0.999, v1[PAS]) == semnal(P2[PAS], d2 * 1.001, d2 * 0.999, v2[PAS]) == 1


def test_costul_se_plateste_la_intrare_si_la_iesire():
    O, C, V, VW = zi_plata()
    urcare = np.linspace(100, 110, L)
    O[:], C[:], VW[:] = urcare, urcare, urcare
    deschidere, P, vwap = preturi_si_vwap(O, C, V, VW)
    r = simuleaza_zi(P, O, np.full(L + 1, 0.001), deschidere, deschidere, vwap, actiuni=100, cost_ps=0.01)
    assert r["cost"] == pytest.approx(2 * 100 * 0.01)


def test_inversare_plateste_dublu():
    O, C, V, VW = zi_plata()
    p = np.concatenate([np.linspace(100, 105, 60), np.linspace(105, 90, L - 60)])
    O[:], C[:], VW[:] = p, p, np.full(L, 100.0)                    # VWAP fix ca inversarea sa fie imediata
    deschidere, P, vwap = preturi_si_vwap(O, C, V, VW)
    r = simuleaza_zi(P, O, np.full(L + 1, 0.001), deschidere, deschidere, vwap, actiuni=1, cost_ps=1.0)
    # long la 10:00, short cand trece sub banda: intrare 1 + inversare 2 + iesire 1
    assert r["long"] != 0 and r["short"] > 0
    assert r["cost"] == pytest.approx(4.0)


def test_dimensionare_dupa_volatilitate_si_plafon():
    assert numar_actiuni(100_000, 100.0, vol_spy=0.02, levier=True) == 1000     # 1x
    assert numar_actiuni(100_000, 100.0, vol_spy=0.04, levier=True) == 500      # jumatate
    assert numar_actiuni(100_000, 100.0, vol_spy=0.001, levier=True) == 4000    # plafon 4x
    assert numar_actiuni(100_000, 100.0, vol_spy=0.001, levier=False) == 1000
    assert numar_actiuni(100_000, 300.0, vol_spy=0.02, levier=True) == math.floor(100_000 / 300)
