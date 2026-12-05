"""Test tab483 '🧪💥 Shock di curva: P&L del portafoglio sotto scenari di prezzo'.

Demo (stesse 3 linee di tab481/tab482, data di valutazione 2026-10-15):
  1. TTF gas 2026-11 100k long  95->92 : MtM -300'000, DV01 +100'000, 46 gg  -> "31–90 gg"
  2. Power baseload DE 2026-12 50k short 110->108: MtM +100'000, DV01 -50'000, 77 gg -> "31–90 gg"
  3. CO2 EUA 2027-01 200k long  78->80 : MtM +400'000, DV01 +200'000, 108 gg -> "91–180 gg"
MtM tot +200'000; DV01 tot +250'000.
Parallelo +10: delta_tot +2'500'000; stress_tot +2'700'000.
  bucket "31–90 gg": mtm -200'000, dv01 +50'000, delta +500'000, stress +300'000.
  bucket "91–180 gg": mtm +400'000, dv01 +200'000, delta +2'000'000, stress +2'400'000.
Ripida: delta = 50'000*5 + 200'000*0 = +250'000. Inversione: -250'000.
Stress gas +25: delta = +6'250'000.
Verdetto demo (parallelo +10): ratio 2.5M/200k = 12.5 -> CRITICO, peggiore "91–180 gg".
"""

import math
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh483_num", "mh483_segno", "mh483_mese", "mh483_fine_mese",
           "mh483_giorni", "mh483_bucket", "mh483_posizione",
           "mh483_preset_shock", "mh483_scenario", "mh483_verdetto",
           "_mh483_buckets")

BUCKETS = ["≤30 gg", "31–90 gg", "91–180 gg", "181–365 gg", ">365 gg"]

TITLE483 = "🧪💥 Shock di curva: P&L del portafoglio sotto scenari di prezzo"

DVAL = date(2026, 10, 15)

POS_DEMO = [
    {"commodity": "TTF gas", "scadenza": "2026-11",
     "volume_mwh": 100000.0, "segno": 1.0, "f_fix": 95.00, "f_now": 92.00},
    {"commodity": "Power baseload DE", "scadenza": "2026-12",
     "volume_mwh": 50000.0, "segno": -1.0, "f_fix": 110.00, "f_now": 108.00},
    {"commodity": "CO2 EUA", "scadenza": "2027-01",
     "volume_mwh": 200000.0, "segno": 1.0, "f_fix": 78.00, "f_now": 80.00},
]


def _approx(a, b):
    assert math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-6), f"{a} != {b}"


# ---------- mh483_num ----------

def test_num_ok():
    assert _F["mh483_num"](3, "x") == 3.0
    assert _F["mh483_num"](-2.5, "x") == -2.5


@pytest.mark.parametrize("bad", [True, "5", None, float("nan"), float("inf")])
def test_num_ko(bad):
    with pytest.raises(ValueError):
        _F["mh483_num"](bad, "x")


# ---------- mh483_segno ----------

def test_segno():
    assert _F["mh483_segno"]("long") == 1.0
    assert _F["mh483_segno"]("SHORT") == -1.0
    assert _F["mh483_segno"](1.0) == 1.0
    assert _F["mh483_segno"](-1.0) == -1.0


@pytest.mark.parametrize("bad", [0.0, 2.0, "x", "", None])
def test_segno_ko(bad):
    with pytest.raises(ValueError):
        _F["mh483_segno"](bad)


# ---------- mese / fine_mese / giorni / bucket ----------

def test_mese():
    assert _F["mh483_mese"]("2026-11") == (2026, 11)
    assert _F["mh483_mese"](" 2027-01 ") == (2027, 1)


@pytest.mark.parametrize("bad", ["2026-13", "2026-00", "2026", "11-2026",
                                 "2026-1", "", None])
def test_mese_ko(bad):
    with pytest.raises(ValueError):
        _F["mh483_mese"](bad)


def test_fine_mese():
    assert _F["mh483_fine_mese"](2026, 2) == date(2026, 2, 28)
    assert _F["mh483_fine_mese"](2024, 2) == date(2024, 2, 29)  # bisestile
    assert _F["mh483_fine_mese"](2026, 11) == date(2026, 11, 30)
    with pytest.raises(ValueError):
        _F["mh483_fine_mese"](2026, 13)


def test_giorni_demo():
    g = _F["mh483_giorni"]
    assert g(DVAL, "2026-11") == 46
    assert g(DVAL, "2026-12") == 77
    assert g(DVAL, "2027-01") == 108


def test_giorni_scorso():
    with pytest.raises(ValueError):
        _F["mh483_giorni"](DVAL, "2026-09")


@pytest.mark.parametrize("gg,exp", [(0, "≤30 gg"), (30, "≤30 gg"),
                                    (31, "31–90 gg"), (90, "31–90 gg"),
                                    (91, "91–180 gg"), (180, "91–180 gg"),
                                    (181, "181–365 gg"), (365, "181–365 gg"),
                                    (366, ">365 gg"), (730, ">365 gg")])
def test_bucket_confini(gg, exp):
    assert _F["mh483_bucket"](gg) == exp


def test_bucket_ko():
    with pytest.raises(ValueError):
        _F["mh483_bucket"](-1)


# ---------- mh483_posizione ----------

def test_posizione_demo():
    p = _F["mh483_posizione"]("TTF gas", "2026-11", 100000.0, 1.0, 95.0, 92.0)
    _approx(p["mtm"], -300000.0)
    _approx(p["dv01"], 100000.0)
    p2 = _F["mh483_posizione"]("Power", "2026-12", 50000.0, -1.0, 110.0, 108.0)
    _approx(p2["mtm"], 100000.0)
    _approx(p2["dv01"], -50000.0)


@pytest.mark.parametrize("kw", [{"volume_mwh": -1.0}, {"f_fix": -1.0},
                                {"f_now": -1.0}, {"segno": 0.0},
                                {"scadenza": "2026-13"}])
def test_posizione_ko(kw):
    base = {"commodity": "X", "scadenza": "2026-11", "volume_mwh": 1.0,
            "segno": 1.0, "f_fix": 1.0, "f_now": 1.0}
    base.update(kw)
    with pytest.raises(ValueError):
        _F["mh483_posizione"](**base)


# ---------- preset ----------

def test_preset_parallelo():
    p = _F["mh483_preset_shock"]("📐 Parallelo +10 €/MWh")
    assert set(p) == set(BUCKETS)
    assert all(v == 10.0 for v in p.values())
    n = _F["mh483_preset_shock"]("📐 Parallelo −10 €/MWh")
    assert all(v == -10.0 for v in n.values())


def test_preset_ripida_inversione():
    r = _F["mh483_preset_shock"]("📈 Ripida (front +10, back −10)")
    assert r == {"≤30 gg": 10.0, "31–90 gg": 5.0, "91–180 gg": 0.0,
                 "181–365 gg": -5.0, ">365 gg": -10.0}
    i = _F["mh483_preset_shock"]("📉 Inversione (front −10, back +10)")
    assert i["≤30 gg"] == -10.0 and i[">365 gg"] == 10.0
    assert i["31–90 gg"] == -r["31–90 gg"]


def test_preset_stress_gas():
    g = _F["mh483_preset_shock"]("🔥 Stress gas +25 €/MWh")
    assert all(v == 25.0 for v in g.values())


def test_preset_ko():
    with pytest.raises(ValueError):
        _F["mh483_preset_shock"]("boh")


# ---------- mh483_scenario ----------

def test_scenario_parallelo_demo():
    s = _F["mh483_scenario"](POS_DEMO, DVAL,
                             _F["mh483_preset_shock"]("📐 Parallelo +10 €/MWh"))
    _approx(s["mtm_tot"], 200000.0)
    _approx(s["delta_tot"], 2500000.0)
    _approx(s["mtm_stress_tot"], 2700000.0)
    _approx(s["dv01_tot"], 250000.0)
    pb = s["per_bucket"]
    _approx(pb["31–90 gg"]["mtm"], -200000.0)
    _approx(pb["31–90 gg"]["dv01"], 50000.0)
    _approx(pb["31–90 gg"]["delta"], 500000.0)
    _approx(pb["31–90 gg"]["mtm_stress"], 300000.0)
    _approx(pb["91–180 gg"]["delta"], 2000000.0)
    _approx(pb["91–180 gg"]["mtm_stress"], 2400000.0)
    assert pb["≤30 gg"]["n"] == 0
    _approx(pb["≤30 gg"]["delta"], 0.0)
    # coerenza riga per riga
    for r in s["righe"]:
        _approx(r["delta"], r["dv01"] * r["shift"])
        _approx(r["mtm_stress"], r["mtm"] + r["delta"])


def test_scenario_altri_preset():
    r = _F["mh483_scenario"](POS_DEMO, DVAL,
                             _F["mh483_preset_shock"]("📈 Ripida (front +10, back −10)"))
    _approx(r["delta_tot"], 250000.0)
    i = _F["mh483_scenario"](POS_DEMO, DVAL,
                             _F["mh483_preset_shock"]("📉 Inversione (front −10, back +10)"))
    _approx(i["delta_tot"], -250000.0)
    g = _F["mh483_scenario"](POS_DEMO, DVAL,
                             _F["mh483_preset_shock"]("🔥 Stress gas +25 €/MWh"))
    _approx(g["delta_tot"], 6250000.0)


def test_scenario_shift_mancanti_zero():
    s = _F["mh483_scenario"](POS_DEMO, DVAL, {})
    _approx(s["delta_tot"], 0.0)
    _approx(s["mtm_stress_tot"], s["mtm_tot"])


def test_scenario_ko():
    with pytest.raises(ValueError):
        _F["mh483_scenario"]([], DVAL, {})
    with pytest.raises(ValueError):
        _F["mh483_scenario"](POS_DEMO, DVAL, "non-dict")


# ---------- mh483_verdetto ----------

def _pb(delta_b):
    pb = {b: {"mtm": 0.0, "dv01": 0.0, "delta": 0.0,
              "mtm_stress": 0.0, "n": 0} for b in BUCKETS}
    for b, d in delta_b.items():
        pb[b]["delta"] = d
    return pb


def test_verdetto_demo_critico():
    s = _F["mh483_scenario"](POS_DEMO, DVAL,
                             _F["mh483_preset_shock"]("📐 Parallelo +10 €/MWh"))
    v = _F["mh483_verdetto"](s["delta_tot"], s["per_bucket"], s["mtm_tot"])
    assert v["verdetto"] == "CRITICO"
    _approx(v["ratio"], 12.5)
    assert v["bucket_peggiore"] == "91–180 gg"
    _approx(v["delta_peggiore"], 2000000.0)


def test_verdetto_rami():
    v = _F["mh483_verdetto"](10000.0, _pb({"≤30 gg": 10000.0}), 200000.0)
    assert v["verdetto"] == "RESILIENTE"  # 5% esatto -> RESILIENTE
    v = _F["mh483_verdetto"](40000.0, _pb({"31–90 gg": 40000.0}), 200000.0)
    assert v["verdetto"] == "DA GESTIRE"  # 20%
    v = _F["mh483_verdetto"](-60000.0, _pb({">365 gg": -60000.0}), 200000.0)
    assert v["verdetto"] == "CRITICO"  # 30%


def test_verdetto_base_dv01_se_mtm_zero():
    # posizione con f_fix == f_now: MtM 0, DV01 +100k, shift +10 -> delta 1M
    s = _F["mh483_scenario"](
        [{"commodity": "X", "scadenza": "2026-11", "volume_mwh": 100000.0,
          "segno": 1.0, "f_fix": 90.0, "f_now": 90.0}], DVAL,
        {"≤30 gg": 0.0, "31–90 gg": 10.0, "91–180 gg": 0.0,
         "181–365 gg": 0.0, ">365 gg": 0.0})
    _approx(s["mtm_tot"], 0.0)
    v = _F["mh483_verdetto"](s["delta_tot"], s["per_bucket"], s["mtm_tot"])
    _approx(v["base"], 100000.0)
    assert v["verdetto"] == "CRITICO"


def test_verdetto_portafoglio_vuoto():
    with pytest.raises(ValueError):
        _F["mh483_verdetto"](0.0, _pb({}), 0.0)


# ---------- registry ----------

def test_registry_titolo_e_tab():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(
        encoding="utf-8")
    assert TITLE483 in src
    # commento header W483 + lista titoli + H1 nella UI
    assert src.count(TITLE483) == 3
    assert "tab483, tab484, tab485, tab486, tab487, tab488, tab489, tab490, tab491, tab492, tab493, tab494, tab495, tab496, tab497, tab498, tab499, tab500, tab501, tab502, tab503, tab504, tab505, tab506, tab507, tab508, tab509, tab510, tab511, tab512, tab513, tab514, tab515, tab516, tab517, tab518, tab519, tab520, tab521, tab522, tab523, tab524, tab525, tab526, tab527, tab528, tab529, tab530, tab531, tab532, tab533, tab534, tab535, tab536, tab537, tab538, tab539, tab540, tab541, tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
    assert "    with tab483:" in src


def test_chiavi_st483_uniche():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(
        encoding="utf-8")
    import re
    keys = re.findall(r'key="(st483_[^"]+)"', src) + re.findall(
        r'key=f"(st483_[^"]+)"', src)
    assert len(keys) >= 10
    assert len(keys) == len(set(keys)), "chiavi st483_* duplicate"
