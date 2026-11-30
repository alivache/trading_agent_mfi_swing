"""Teste pentru h7_rsi2_actiuni.py: capcanele care ar falsifica H7 (privit in viitor in univers,
simboluri refolosite, delistari, limita de locuri, executia)."""
import numpy as np
import pandas as pd
import pytest

from h7_rsi2_actiuni import COST, prepara_simbol, simuleaza, toate_semnalele, univers_lunar

CAL = pd.bdate_range("2020-01-01", periods=10)


def matrici(T, N, c=100.0):
    """Matrici neutre: pret constant, RSI 50 (fara semnal), SMA-uri egale cu pretul."""
    A = {"o": np.full((T, N), c), "c": np.full((T, N), c), "rsi": np.full((T, N), 50.0),
         "s200": np.full((T, N), c - 10), "s5": np.full((T, N), c + 1), "run": np.full((T, N), 500.0),
         "valoare": np.full((T, N), 1e9), "sfarsit": np.zeros((T, N), bool)}
    A["are"] = np.ones((T, N), bool)
    return A


def toti(T, N):
    return [set(range(N))] * T


def test_segment_nou_dupa_pauza_lunga_si_sfarsit_de_segment():
    zile = list(pd.bdate_range("2020-01-01", periods=250)) + list(pd.bdate_range("2021-06-01", periods=30))
    df = pd.DataFrame({"o": 10.0, "c": 10.0, "v": 1e6}, index=pd.DatetimeIndex(zile))
    p = prepara_simbol(df, ultima_zi=pd.Timestamp(zile[-1]))
    assert p["run"].iloc[249] == 250 and p["run"].iloc[250] == 1       # se reia numaratoarea
    assert not np.isnan(p["s200"].iloc[249]) and np.isnan(p["s200"].iloc[250])
    assert p["sfarsit"].iloc[249]                                      # ultima bara inainte de pauza
    assert not p["sfarsit"].iloc[-1]                                   # ultima zi a datelor nu e delistare
    assert p["sfarsit"].sum() == 1


def test_universul_foloseste_ultima_zi_a_lunii_anterioare_si_filtrele():
    cal = pd.DatetimeIndex(["2020-01-30", "2020-01-31", "2020-02-03", "2020-02-04"])
    A = matrici(4, 4)
    A["valoare"][:] = [[4, 3, 2, 1]] * 4
    A["valoare"][1] = [1, 2, 3, 4]                                     # clasamentul de la 31 ian decide
    A["c"][1, 3] = 4.0                                                  # sub 5 USD -> exclus
    A["run"][1, 2] = 150                                                # sub 200 de bare -> exclus
    A["valoare"][2:] = [100, 100, 100, 100]                             # ce se intampla in feb nu conteaza
    membri, a_top = univers_lunar(cal, A, top=2)
    assert membri[0] is None and membri[1] is None
    assert membri[2] == membri[3] == {1, 0}
    assert a_top[0][2] == 2


def test_intrare_si_iesire_la_inchidere_cu_costuri():
    A = matrici(6, 1)
    A["rsi"][2, 0] = 5.0                                                # semnal in ziua 2
    A["c"][3, 0], A["c"][4, 0] = 95.0, 110.0
    A["s5"][3, 0] = 120.0                                               # ziua 3: inca sub SMA5
    A["s5"][4, 0] = 100.0                                               # ziua 4: peste SMA5 -> iese
    cap, tr, exp = simuleaza(CAL[:6], A, toti(6, 1), ["X"], locuri=10)
    assert len(tr) == 1
    assert tr.iloc[0]["randament"] == pytest.approx(110 / 100 - 1 - 2 * COST)
    # 10% din capital investit: castig 10% din +10%, minus costuri
    assert cap.iloc[-1] == pytest.approx(1 + 0.1 * (1.1 * (1 - COST)) - 0.1 * (1 + COST), rel=1e-9)
    assert exp.iloc[3] > 0 and exp.iloc[5] == 0


def test_limita_de_locuri_alege_rsi_cel_mai_mic():
    A = matrici(3, 3)
    A["rsi"][1] = [8.0, 2.0, 5.0]
    A["s5"][2] = 50.0                                                   # in ziua 2 iese tot ce e detinut
    _, tr, _ = simuleaza(CAL[:3], A, toti(3, 3), ["A", "B", "C"], locuri=2)
    assert sorted(tr["simbol"]) == ["B", "C"]


def test_nu_cumpara_in_afara_universului():
    A = matrici(3, 2)
    A["rsi"][1] = [2.0, 2.0]
    A["s5"][2] = 50.0                                                   # iese tot ce e detinut
    membri = [{1}] * 3
    _, tr, _ = simuleaza(CAL[:3], A, membri, ["A", "B"])
    assert list(tr["simbol"]) == ["B"]


def test_delistare_inchide_la_ultima_inchidere():
    A = matrici(5, 1)
    A["rsi"][1, 0] = 2.0
    A["s5"][:] = 1000.0                                                 # semnalul de iesire nu vine niciodata
    A["c"][2, 0] = 40.0
    A["sfarsit"][2, 0] = True
    A["are"][3:, 0] = False
    A["c"][3:, 0] = np.nan
    _, tr, _ = simuleaza(CAL[:5], A, toti(5, 1), ["X"])
    assert len(tr) == 1 and tr.iloc[0]["motiv"] == "delistare"
    assert tr.iloc[0]["randament"] == pytest.approx(40 / 100 - 1 - 2 * COST)


def test_banii_nu_devin_negativi():
    A = matrici(4, 12)
    A["rsi"][1] = np.arange(12)
    A["s5"][:] = 1000.0
    _, _, exp = simuleaza(CAL[:4], A, toti(4, 12), [f"S{i}" for i in range(12)], locuri=10)
    assert exp.max() <= 1.0 + 1e-12


def test_executie_la_deschiderea_urmatoare():
    A = matrici(5, 1)
    A["rsi"][1, 0] = 2.0
    A["o"][2, 0] = 102.0                                                # intrare la deschiderea zilei 2
    A["c"][2, 0] = 104.0
    A["s5"][2, 0] = 103.0                                               # semnal de iesire la inchiderea zilei 2
    A["o"][3, 0] = 101.0                                                # iesire la deschiderea zilei 3
    _, tr, _ = simuleaza(CAL[:5], A, toti(5, 1), ["X"], executie="deschidere")
    assert len(tr) == 1
    assert tr.iloc[0]["randament"] == pytest.approx(101 / 102 - 1 - 2 * COST)


def test_toate_semnalele_fara_limita():
    A = matrici(4, 3)
    A["rsi"][1] = [2.0, 3.0, 4.0]
    A["c"][2] = [110.0, 90.0, 120.0]
    A["s5"][2] = 100.0
    tr = toate_semnalele(CAL[:4], A, toti(4, 3), ["A", "B", "C"])
    assert len(tr) == 2                                                 # B ramane deschis (sub SMA5)
    assert sorted(tr["simbol"]) == ["A", "C"]
