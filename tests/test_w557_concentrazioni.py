"""Test tab557 'Concentrazioni di rischio (IFRS 7.32)': registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh557_num", "mh557_str", "mh557_ge0", "mh557_tipo",
           "mh557_concentrazione", "mh557_demo", "mh557_riepilogo")

TITLE557 = "🗂️⚠️ Concentrazioni di rischio (IFRS 7.32)"


def _mk(cid="C-1", tipo="RISCHIO_CREDITO", car="x", det="y", esp=1000000.0):
    return _F["mh557_concentrazione"](cid, tipo, car, det, esp)


class TestW557Validatori:
    def test_num_ok(self):
        assert _F["mh557_num"](2, "x") == 2.0
        assert _F["mh557_num"](0, "x") == 0.0
        assert _F["mh557_num"](2.5, "x") == 2.5

    def test_num_ko(self):
        for bad in (True, False, "1", None, math.nan, math.inf,
                    -math.inf, -1, -0.01):
            with pytest.raises(ValueError):
                _F["mh557_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh557_str"]("  abc  ", "x") == "abc"

    def test_str_ko(self):
        for bad in (None, 1, "", "   "):
            with pytest.raises(ValueError):
                _F["mh557_str"](bad, "x")

    def test_tipo_ok(self):
        assert _F["mh557_tipo"]("rischio_credito") == "RISCHIO_CREDITO"
        assert _F["mh557_tipo"]("RISCHIO_MERCATO") == "RISCHIO_MERCATO"
        assert _F["mh557_tipo"]("RISCHIO_LIQUIDITA") == "RISCHIO_LIQUIDITA"

    def test_tipo_ko(self):
        for bad in (None, "CREDITO", "", "RISCHIO_OPERATIVO"):
            with pytest.raises(ValueError):
                _F["mh557_tipo"](bad)


class TestW557Concentrazione:
    def test_ok(self):
        c = _mk("CONC-1", "RISCHIO_MERCATO", "Hub TTF", "open position",
                5e6)
        assert c == {"id": "CONC-1", "tipo": "RISCHIO_MERCATO",
                     "caratteristica": "Hub TTF",
                     "determinazione": "open position",
                     "esposizione_lorda": 5000000.0}

    def test_ko(self):
        with pytest.raises(ValueError):
            _mk(cid="  ")
        with pytest.raises(ValueError):
            _mk(tipo="ALTRO")
        with pytest.raises(ValueError):
            _mk(car="")
        with pytest.raises(ValueError):
            _mk(det="  ")
        with pytest.raises(ValueError):
            _mk(esp=-1)


class TestW557Riepilogo:
    def test_demo(self):
        cs = _F["mh557_demo"]()
        assert len(cs) == 4
        r = _F["mh557_riepilogo"](cs)
        assert r["verdetto"] == "CONCENTRAZIONE_DOMINANTE"
        assert r["esposizione_lorda_totale"] == 22700000.0
        assert r["n_concentrazioni"] == 4
        assert r["n_dominanti"] == 3
        assert r["n_anomalie"] == 0
        assert r["hhi_max"] == pytest.approx(1.0)

    def test_demo_quote_e_status(self):
        r = _F["mh557_riepilogo"](_F["mh557_demo"]())
        per_id = {o["id"]: o for o in r["analizzate"]}
        assert per_id["CONC-001"]["quota"] == pytest.approx(9600000 / 13000000)
        assert per_id["CONC-001"]["status"] == "DOMINANTE"
        assert per_id["CONC-002"]["status"] == "SIGNIFICATIVA"
        hhi_cr = r["per_tipo"]["RISCHIO_CREDITO"]["hhi"]
        assert hhi_cr == pytest.approx((9600000 / 13000000) ** 2 +
                                       (3400000 / 13000000) ** 2)

    def test_anomalia_duplicata(self):
        cs = [_mk("A", car="Offtaker X", det="d", esp=1e6),
              _mk("B", car="offtaker x", det="d", esp=2e6)]
        r = _F["mh557_riepilogo"](cs)
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1
        assert "duplicata" in r["analizzate"][1]["anomalie"][0]

    def test_stessa_caratteristica_tipo_diverso_ok(self):
        cs = [_mk("A", tipo="RISCHIO_CREDITO", car="X", det="d", esp=1e6),
              _mk("B", tipo="RISCHIO_MERCATO", car="X", det="d", esp=1e6)]
        r = _F["mh557_riepilogo"](cs)
        assert r["n_anomalie"] == 0

    def test_anomalia_esposizione_nulla(self):
        cs = [_mk("A", esp=0.0), _mk("B", esp=2e6)]
        r = _F["mh557_riepilogo"](cs)
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("nulla" in a for a in r["analizzate"][0]["anomalie"])

    def test_nessuna_concentrazione(self):
        cs = [_mk("A", esp=0.0), _mk("B", esp=0.0)]
        r = _F["mh557_riepilogo"](cs)
        # esp 0 -> anomalia, ma totale 0 -> NESSUNA_CONCENTRAZIONE prevale
        assert r["verdetto"] == "NESSUNA_CONCENTRAZIONE"

    def test_lista_vuota(self):
        with pytest.raises(ValueError):
            _F["mh557_riepilogo"]([])

    def test_soglie_degeneri(self):
        cs = _F["mh557_demo"]()
        for bad in (0, 1, -0.1, 1.5, "x"):
            with pytest.raises(ValueError):
                _F["mh557_riepilogo"](cs, soglia_dominante=bad)

    def test_soglia_personalizzata(self):
        # soglia 80%: solo le concentrazioni uniche per tipo dominano
        r = _F["mh557_riepilogo"](_F["mh557_demo"](),
                                  soglia_dominante=0.80)
        assert r["n_dominanti"] == 2
        per_id = {o["id"]: o for o in r["analizzate"]}
        assert per_id["CONC-001"]["status"] == "SIGNIFICATIVA"

    def test_diffusa(self):
        cs = [_mk("A", car="offtaker X", esp=6e6),
              _mk("B", car="offtaker Y", esp=4e6)]
        r = _F["mh557_riepilogo"](cs, soglia_dominante=0.99)
        assert r["verdetto"] == "CONCENTRAZIONE_DIFFUSA"
        assert r["n_dominanti"] == 0
        assert r["per_tipo"]["RISCHIO_CREDITO"]["hhi"] == \
            pytest.approx(0.6 ** 2 + 0.4 ** 2)

    def test_boundary_dominanza(self):
        # quota esattamente sulla soglia -> DOMINANTE (>=)
        cs = [_mk("A", esp=3e6), _mk("B", esp=7e6)]
        r = _F["mh557_riepilogo"](cs, soglia_dominante=0.30)
        per_id = {o["id"]: o for o in r["analizzate"]}
        assert per_id["A"]["status"] == "DOMINANTE"


class TestW557Registry:
    def _src(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def test_titolo_557_presente(self):
        assert self._src().count(TITLE557) == 3

    def test_counts_557(self):
        src = self._src()
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        assert "\n" not in line
        titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
        dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
        withs = re.findall(r"    with (tab\d+):", src)
        assert len(titoli) == len(dvars) == len(withs) == 913
        assert TITLE557 in titoli
        assert "tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src

    def test_chiavi_557_univoche(self):
        src = self._src()
        righe = [ln for ln in src.split("\n")
                 if "key=" in ln and "st557_" in ln]
        basi = []
        for ln in righe:
            basi.append(re.search(r"st557_[a-z]+\d*", ln).group(0))
        assert len(basi) == len(set(basi))
        assert len(basi) >= 10
