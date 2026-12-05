"""Test tab518 '➡️ Forward element escluso (IFRS 9)': registry + funzioni pure."""

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh518_num", "mh518_str", "mh518_forward", "mh518_valutazione",
           "mh518_riepilogo")

TITLE518 = "➡️ Forward element escluso (IFRS 9)"
TITLE517 = "🧩 Componenti di rischio designati (IFRS 9)"


def _f(rid="FW-2026-001", fv=18400.0, spot=17800.0, fe=600.0,
       tipo="periodo", nper=4, real=False):
    return {"id": rid, "fair_value": fv, "spot_value": spot,
            "forward_element": fe, "tipo": tipo, "n_periodi": nper,
            "transazione_realizzata": real}


class TestW518Validatori:
    def test_num_ok(self):
        assert _F["mh518_num"](2, "x") == 2.0

    def test_num_ko(self):
        for bad in (True, "2", None, float("nan"), float("inf")):
            with pytest.raises(ValueError):
                _F["mh518_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh518_str"]("  FW-1 ", "x") == "FW-1"

    def test_str_ko(self):
        for bad in (None, "", "   ", 5):
            with pytest.raises(ValueError):
                _F["mh518_str"](bad, "x")


class TestW518Forward:
    def test_ok(self):
        r = _F["mh518_forward"](_f())
        assert r["id"] == "FW-2026-001"
        assert r["forward_element"] == 600.0
        assert r["scostamento_ok"] is True
        assert r["scostamento"] == pytest.approx(0.0)

    def test_scostamento_flag(self):
        r = _F["mh518_forward"](_f(fe=610.0))
        assert r["scostamento_ok"] is False
        assert r["scostamento"] == pytest.approx(-10.0)

    def test_scostamento_tolleranza(self):
        r = _F["mh518_forward"](_f(fe=600.004))
        assert r["scostamento_ok"] is True
        r2 = _F["mh518_forward"](_f(fe=600.006))
        assert r2["scostamento_ok"] is False

    def test_tipo_ko(self):
        with pytest.raises(ValueError):
            _F["mh518_forward"](_f(tipo="futuro"))

    def test_nperiodi_ko(self):
        for bad in (0, -2, 1.5, True, "4", None):
            with pytest.raises(ValueError):
                _F["mh518_forward"](_f(nper=bad))

    def test_real_ko(self):
        for bad in (1, "no", None):
            with pytest.raises(ValueError):
                _F["mh518_forward"](_f(real=bad))

    def test_chiavi_mancanti(self):
        d = _f()
        del d["spot_value"]
        with pytest.raises(ValueError):
            _F["mh518_forward"](d)

    def test_non_dict(self):
        with pytest.raises(ValueError):
            _F["mh518_forward"](["id"])


class TestW518Valutazione:
    def test_demo(self):
        a = _F["mh518_valutazione"](
            [_f(), _f(rid="FW-2026-002", fv=9150.0, spot=9000.0, fe=150.0,
                      tipo="transazione", nper=1)])
        t = a["totali"]
        assert t["costo_totale"] == pytest.approx(750.0)
        assert t["ammortizzato_totale"] == pytest.approx(600.0)
        assert t["differito_totale"] == pytest.approx(150.0)
        assert t["rilasciato_totale"] == pytest.approx(0.0)
        assert t["n_scostamenti"] == 0
        assert t["verdetto_complessivo"] == "MISTO"
        r1 = a["righe"][0]
        assert r1["verdetto"] == "AMMORTAMENTO_SISTEMATICO"
        assert r1["quota_periodo"] == pytest.approx(150.0)
        assert len(r1["piano"]) == 4
        assert r1["piano"][0]["quota"] == pytest.approx(150.0)
        assert r1["piano"][0]["residuo"] == pytest.approx(450.0)
        assert r1["piano"][-1]["residuo"] == pytest.approx(0.0)
        r2 = a["righe"][1]
        assert r2["verdetto"] == "DIFFERITO_OCI"
        assert r2["piano"] == []
        assert r2["quota_periodo"] is None

    def test_rilascio(self):
        a = _F["mh518_valutazione"](
            [_f(tipo="transazione", nper=1, real=True)])
        r = a["righe"][0]
        assert r["verdetto"] == "RILASCIO_A_PNL"
        assert r["rilasciato"] == pytest.approx(600.0)
        assert a["totali"]["verdetto_complessivo"] == "TUTTO_RILASCIATO"

    def test_tutto_differito(self):
        a = _F["mh518_valutazione"](
            [_f(tipo="transazione"), _f(rid="B", tipo="transazione")])
        assert a["totali"]["verdetto_complessivo"] == "TUTTO_DIFFERITO"

    def test_tutto_ammortamento(self):
        a = _F["mh518_valutazione"]([_f(), _f(rid="B")])
        assert a["totali"]["verdetto_complessivo"] == "AMMORTAMENTO_SISTEMATICO"

    def test_piano_periodo_1(self):
        a = _F["mh518_valutazione"]([_f(nper=1)])
        p = a["righe"][0]["piano"]
        assert len(p) == 1
        assert p[0]["quota"] == pytest.approx(600.0)
        assert p[0]["residuo"] == pytest.approx(0.0)

    def test_degeneri(self):
        with pytest.raises(ValueError):
            _F["mh518_valutazione"]([])
        with pytest.raises(ValueError):
            _F["mh518_valutazione"]("non una lista")
        with pytest.raises(ValueError):
            _F["mh518_valutazione"]([_f(rid="A"), _f(rid="A")])

    def test_riepilogo_wrapper(self):
        a = _F["mh518_riepilogo"]([_f()])
        assert a["totali"]["n_forward"] == 1
        assert a["righe"][0]["verdetto"] == "AMMORTAMENTO_SISTEMATICO"


def test_registry_tab518():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(
        encoding="utf-8")
    line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
    titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
    assert len(titoli) == 913
    assert TITLE518 in titoli
    assert src.count(TITLE518) == 3
    assert ", tab518, tab519, tab520, tab521, tab522, tab523, tab524, tab525, tab526, tab527, tab528, tab529, tab530, tab531, tab532, tab533, tab534, tab535, tab536, tab537, tab538, tab539, tab540, tab541, tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
    assert "    with tab518:" in src
    dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
    assert "tab518" in dvars
    withs = re.findall(r"    with (tab\d+):", src)
    assert "tab518" in withs
    assert len(withs) == len(dvars) == 913
    # ordine: tab518 dopo tab517
    _decl518 = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
    assert _decl518.index(f'"{TITLE517}"') < _decl518.index(f'"{TITLE518}"')
    assert titoli[dvars.index("tab518")] == TITLE518


def test_chiavi_st518_uniche():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(
        encoding="utf-8")
    keys = re.findall(r'key="(st518_[^"]+)"', src) + re.findall(
        r'key=f"(st518_[^"]+)"', src)
    assert len(keys) == len(set(keys)) > 5
