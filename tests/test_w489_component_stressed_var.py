"""Test tab489 '🪓🌪️ Component Stressed VaR: quale linea tagliare sotto stress?': registry + funzioni pure."""

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh489_num", "mh489_segno", "mh489_mese", "mh489_z",
           "mh489_mult", "mh489_limite",
           "mh489_dv01_linea", "mh489_sigma_mtm_linea",
           "mh489_var_stress_linea", "mh489_riga", "mh489_componenti",
           "mh489_taglio")

TITLE489 = "🪓🌪️ Component Stressed VaR: quale linea tagliare sotto stress?"
TITLE488 = "🌪️📉 Stressed VaR: il VaR sotto volatilità stressata"

Z99 = 2.3263478740408408

# Demo A: long TTF 100k MWh, scadenza 2027-01, f_fix 95.00, f_now 88.00,
# vol giornaliera 2.5%, z 99%, stress x2.
SIGMA_MTM_A = 220000.0
VAR_STRESS_A = 1023593.06457797

# Demo B: portafoglio 3 linee (TTF long 2027-01 sigma 2.5%,
# TTF short 2026-12 sigma 2.5%, Power DE long 2027-03 sigma 1.8%),
# z 99%, stress x2, limite 2'500'000 EUR.
POS_B = [
    {"commodity": "TTF gas", "scadenza": "2027-01",
     "volume_mwh": 100000.0, "segno": 1.0, "f_fix": 95.00,
     "f_now": 88.00, "sigma_pct": 2.5},
    {"commodity": "TTF gas", "scadenza": "2026-12",
     "volume_mwh": 50000.0, "segno": -1.0, "f_fix": 91.00,
     "f_now": 90.00, "sigma_pct": 2.5},
    {"commodity": "Power baseload DE", "scadenza": "2027-03",
     "volume_mwh": 200000.0, "segno": 1.0, "f_fix": 110.00,
     "f_now": 116.00, "sigma_pct": 1.8},
]
VAR_STRESS_B = [1023593.06457797, 523428.2716596892, 1942965.7443985098]
VAR_STRESS_CONS_B = 3489987.080636169
PEG_B = "Power baseload DE 2027-03"
LIMITE_B = 2500000.0


def _righe_b():
    return [_F["mh489_riga"](p["commodity"], p["scadenza"], p["volume_mwh"],
                             p["segno"], p["f_fix"], p["f_now"],
                             p["sigma_pct"]) for p in POS_B]


class TestRegistry489:
    def _src(self):
        return (Path(__file__).resolve().parent.parent / "app.py"
                ).read_text(encoding="utf-8")

    def test_counts(self):
        src = self._src()
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
        dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
        withs = re.findall(r"    with (tab\d+):", src)
        assert len(titoli) == len(dvars) == len(withs) == 913
        assert TITLE489 in titoli
        assert "tab491" in dvars

    def test_ui_indentata(self):
        src = self._src()
        assert "    with tab489:" in src

    def test_titolo_occorrenze(self):
        src = self._src()
        # header W489 + lista titoli + H1 nella UI
        assert src.count(TITLE489) == 3

    def test_dvar_line(self):
        src = self._src()
        assert "tab487, tab488, tab489, tab490, tab491, tab492, tab493, tab494, tab495, tab496, tab497, tab498, tab499, tab500, tab501, tab502, tab503, tab504, tab505, tab506, tab507, tab508, tab509, tab510, tab511, tab512, tab513, tab514, tab515, tab516, tab517, tab518, tab519, tab520, tab521, tab522, tab523, tab524, tab525, tab526, tab527, tab528, tab529, tab530, tab531, tab532, tab533, tab534, tab535, tab536, tab537, tab538, tab539, tab540, tab541, tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src

    def test_chiavi_univoche(self):
        src = self._src()
        righe = [ln for ln in src.split("\n")
                 if "key=" in ln and "st489_" in ln]
        basi = [re.search(r"st489_[a-z]+", ln).group(0) for ln in righe]
        # ogni base compare una sola volta nel sorgente
        # (il loop for genera le 3 istanze a runtime)
        assert len(basi) == len(set(basi))
        assert len(basi) >= 10


class TestNum489:
    def test_ok(self):
        assert _F["mh489_num"](3, "x") == 3.0
        assert _F["mh489_num"](2.5, "x") == 2.5

    def test_ko(self):
        for v in (True, "3", None, float("nan"), float("inf")):
            with pytest.raises(ValueError):
                _F["mh489_num"](v, "x")


class TestSegno489:
    def test_ok(self):
        assert _F["mh489_segno"](1.0, "s") == 1.0
        assert _F["mh489_segno"](-1.0, "s") == -1.0

    def test_ko(self):
        for v in (0.0, 2.0, "long", 0):
            with pytest.raises(ValueError):
                _F["mh489_segno"](v, "s")


class TestMese489:
    def test_ok(self):
        assert _F["mh489_mese"]("2027-01", "m") == "2027-01"
        assert _F["mh489_mese"](" 2027-03 ", "m") == "2027-03"

    def test_ko(self):
        for v in ("2027", "2027-13", "2027-00", 202701, "gen-2027"):
            with pytest.raises(ValueError):
                _F["mh489_mese"](v, "m")


class TestZ489:
    def test_ok(self):
        assert _F["mh489_z"](0.99, "c") == Z99
        assert _F["mh489_z"](0.975, "c") == pytest.approx(1.959963984540054)

    def test_ko(self):
        with pytest.raises(ValueError):
            _F["mh489_z"](0.95, "c")


class TestMult489:
    def test_ok(self):
        assert _F["mh489_mult"](2.0) == 2.0
        assert _F["mh489_mult"](10.0) == 10.0

    def test_ko(self):
        for v in (0.0, -1.0, 10.5):
            with pytest.raises(ValueError):
                _F["mh489_mult"](v)


class TestLimite489:
    def test_ok(self):
        assert _F["mh489_limite"](2500000.0) == 2500000.0

    def test_ko(self):
        for v in (0.0, -5.0):
            with pytest.raises(ValueError):
                _F["mh489_limite"](v)


class TestDv01489:
    def test_ok(self):
        assert _F["mh489_dv01_linea"](1.0, 100000.0) == 100000.0
        assert _F["mh489_dv01_linea"](-1.0, 50000.0) == -50000.0

    def test_ko(self):
        with pytest.raises(ValueError):
            _F["mh489_dv01_linea"](1.0, -1.0)


class TestSigmaMtm489:
    def test_demo_a(self):
        assert _F["mh489_sigma_mtm_linea"](100000.0, 2.5, 88.00) == SIGMA_MTM_A

    def test_ko(self):
        with pytest.raises(ValueError):
            _F["mh489_sigma_mtm_linea"](100000.0, 0.0, 88.00)
        with pytest.raises(ValueError):
            _F["mh489_sigma_mtm_linea"](100000.0, 101.0, 88.00)
        with pytest.raises(ValueError):
            _F["mh489_sigma_mtm_linea"](100000.0, 2.5, -1.0)


class TestVarStressLinea489:
    def test_demo_a(self):
        assert _F["mh489_var_stress_linea"](
            SIGMA_MTM_A, Z99, 2.0) == pytest.approx(VAR_STRESS_A, rel=1e-9)

    def test_scala_con_mult(self):
        v1 = _F["mh489_var_stress_linea"](SIGMA_MTM_A, Z99, 1.0)
        v3 = _F["mh489_var_stress_linea"](SIGMA_MTM_A, Z99, 3.0)
        assert v3 == pytest.approx(3.0 * v1)

    def test_ko(self):
        with pytest.raises(ValueError):
            _F["mh489_var_stress_linea"](-1.0, Z99, 2.0)
        with pytest.raises(ValueError):
            _F["mh489_var_stress_linea"](SIGMA_MTM_A, 0.0, 2.0)
        with pytest.raises(ValueError):
            _F["mh489_var_stress_linea"](SIGMA_MTM_A, Z99, 0.0)


class TestRiga489:
    def test_demo_a(self):
        r = _F["mh489_riga"]("TTF gas", "2027-01", 100000.0, 1.0, 95.00,
                             88.00, 2.5)
        assert r["scadenza"] == "2027-01"
        assert r["dv01"] == 100000.0
        assert r["sigma_mtm"] == SIGMA_MTM_A

    def test_ko(self):
        with pytest.raises(ValueError):
            _F["mh489_riga"]("TTF gas", "2027-13", 100000.0, 1.0, 95.00,
                             88.00, 2.5)
        with pytest.raises(ValueError):
            _F["mh489_riga"]("TTF gas", "2027-01", 100000.0, 1.0, -95.00,
                             88.00, 2.5)


class TestComponenti489:
    def test_demo_b(self):
        c = _F["mh489_componenti"](_righe_b(), Z99, 2.0)
        for got, exp in zip(c["var_stress"], VAR_STRESS_B):
            assert got == pytest.approx(exp, rel=1e-9)
        assert c["var_stress_cons"] == pytest.approx(VAR_STRESS_CONS_B,
                                                    rel=1e-9)
        # conservativo = somma (attribuzione lineare, corr=1)
        assert sum(c["var_stress"]) == pytest.approx(c["var_stress_cons"])
        # indipendenza: RSS
        import math
        assert c["var_stress_ind"] == pytest.approx(
            math.sqrt(sum(v * v for v in VAR_STRESS_B)))
        assert c["var_stress_ind"] <= c["var_stress_cons"]
        # Eulero: i componenti d'indipendenza sommano al VaR indipendente
        assert sum(c["comp_ind"]) == pytest.approx(c["var_stress_ind"])
        # share conservative: sommano a 1
        assert sum(c["share_cons"]) == pytest.approx(1.0)
        # la linea C e' la peggiore
        assert c["share_cons"][2] == max(c["share_cons"])
        assert 0.0 <= c["div_benefit"] <= 1.0

    def test_riga_vuota_ko(self):
        with pytest.raises(ValueError):
            _F["mh489_componenti"]([], Z99, 2.0)

    def test_volumi_nulli(self):
        r = _F["mh489_riga"]("TTF gas", "2027-01", 0.0, 1.0, 95.00, 88.00,
                             2.5)
        c = _F["mh489_componenti"]([r], Z99, 2.0)
        assert c["var_stress_cons"] == 0.0
        assert c["share_cons"] == [0.0]


class TestTaglio489:
    def test_demo_b_sfondato(self):
        t = _F["mh489_taglio"](_righe_b(), Z99, 2.0, LIMITE_B)
        assert t["peggiore"] == PEG_B
        assert t["verdetto"].startswith(f"TAGLIARE {PEG_B}:")
        assert t["verdetto"].endswith("LIMITE SFONDATO SOTTO STRESS")
        _per_mwh = VAR_STRESS_B[2] / 200000.0
        assert t["taglio_mwh"] == pytest.approx(
            (VAR_STRESS_CONS_B - LIMITE_B) / _per_mwh, rel=1e-9)
        assert 0.0 < t["taglio_mwh"] < 200000.0
        # dopo il taglio il VaR stressato torna (circa) al limite
        assert t["var_dopo_taglio"] == pytest.approx(LIMITE_B, rel=1e-9)

    def test_entro_limite(self):
        t = _F["mh489_taglio"](_righe_b(), Z99, 2.0, 10_000_000.0)
        assert t["peggiore"] is None
        assert t["taglio_mwh"] is None
        assert t["verdetto"] == ("NESSUN TAGLIO NECESSARIO — "
                                 "ENTRO IL LIMITE SOTTO STRESS")
        assert t["var_dopo_taglio"] == pytest.approx(VAR_STRESS_CONS_B,
                                                    rel=1e-9)

    def test_limite_uguale_var(self):
        t = _F["mh489_taglio"](_righe_b(), Z99, 2.0, VAR_STRESS_CONS_B)
        assert t["peggiore"] is None

    def test_limite_ko(self):
        with pytest.raises(ValueError):
            _F["mh489_taglio"](_righe_b(), Z99, 2.0, 0.0)

    def test_soglia_zero(self):
        # volume nullo -> VaR nullo -> nessun taglio, nessun errore
        r = _F["mh489_riga"]("TTF gas", "2027-01", 0.0, 1.0, 95.00, 88.00,
                             2.5)
        t = _F["mh489_taglio"]([r], Z99, 2.0, 1.0)
        assert t["peggiore"] is None
        assert t["taglio_mwh"] is None
