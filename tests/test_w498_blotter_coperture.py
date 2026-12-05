"""Test tab498 '📓 Blotter delle coperture: registro operazioni': registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh498_num", "mh498_num_ge0", "mh498_num_pos", "mh498_mese",
           "mh498_data", "mh498_lato", "mh498_spread_bps", "mh498_fee",
           "mh498_tol", "mh498_operazione", "mh498_costo_spread",
           "mh498_costo_operazione", "mh498_netting", "mh498_verdetto",
           "mh498_riepilogo")

TITLE498 = "📓 Blotter delle coperture: registro operazioni"
TITLE497 = "🔓🛡️ Rilascio della copertura: quando alleggerire l'hedge?"


def _op(data, comm, scad, lato, vol, pz, bps, fee):
    return _F["mh498_operazione"](data, comm, scad, lato, vol, pz, bps, fee)


# Demo: due righe sulla stessa linea (buy + sell parziale) e una su altra linea
OP_BUY = _op("2026-10-12", "TTF gas", "2027-01", "ACQUISTO", 60000.0, 88.40, 2.0, 250.0)
OP_SELL = _op("2026-10-13", "TTF gas", "2027-01", "VENDITA", 20000.0, 89.10, 2.0, 120.0)
OP_PWR = _op("2026-10-13", "Power baseload DE", "2027-03", "ACQUISTO", 49938.26, 116.20, 3.0, 400.0)
RIGHE = _F["mh498_netting"]([OP_BUY, OP_SELL, OP_PWR])


class TestW498Validatori:
    def test_num_ok(self):
        assert _F["mh498_num"](3, "x") == 3.0

    def test_num_ko(self):
        for bad in (True, "3", None, float("nan"), float("inf")):
            with pytest.raises(ValueError):
                _F["mh498_num"](bad, "x")

    def test_num_pos_ko(self):
        for bad in (0.0, -1.0):
            with pytest.raises(ValueError):
                _F["mh498_num_pos"](bad, "x")

    def test_mese_ok(self):
        assert _F["mh498_mese"]("2027-01", "x") == "2027-01"

    def test_mese_ko(self):
        for bad in ("2027-13", "27-01", 202701, "2027/01"):
            with pytest.raises(ValueError):
                _F["mh498_mese"](bad, "x")

    def test_data_ok(self):
        assert _F["mh498_data"]("2026-10-12", "x") == "2026-10-12"

    def test_data_ko(self):
        for bad in ("2026-13-01", "12/10/2026", "2026-02-30"):
            with pytest.raises(ValueError):
                _F["mh498_data"](bad, "x")

    def test_lato(self):
        assert _F["mh498_lato"]("acquisto", "x") == 1.0
        assert _F["mh498_lato"]("VENDITA", "x") == -1.0
        with pytest.raises(ValueError):
            _F["mh498_lato"]("BUY", "x")

    def test_spread_fee(self):
        assert _F["mh498_spread_bps"](0.0, "x") == 0.0
        for bad in (-1.0, 501.0):
            with pytest.raises(ValueError):
                _F["mh498_spread_bps"](bad, "x")
        with pytest.raises(ValueError):
            _F["mh498_fee"](-5.0, "x")
        with pytest.raises(ValueError):
            _F["mh498_tol"](0.51, "x")


class TestW498Operazione:
    def test_operazione_ok(self):
        assert OP_BUY["lato"] == 1.0
        assert OP_SELL["lato"] == -1.0
        assert OP_BUY["data"] == "2026-10-12"
        assert OP_BUY["scadenza"] == "2027-01"

    def test_operazione_ko(self):
        with pytest.raises(ValueError):
            _op("2026-10-12", "TTF gas", "2027-01", "ACQUISTO", 0.0, 88.40, 2.0, 0.0)
        with pytest.raises(ValueError):
            _op("2026-10-12", "TTF gas", "2027-01", "ACQUISTO", 100.0, -5.0, 2.0, 0.0)
        with pytest.raises(ValueError):
            _op("2026-10-12", "", "2027-01", "ACQUISTO", 100.0, 88.40, 2.0, 0.0)


class TestW498Costi:
    def test_costo_spread(self):
        assert _F["mh498_costo_spread"](1_000_000.0, 5.0) == pytest.approx(500.0)
        assert _F["mh498_costo_spread"](1_000_000.0, 0.0) == 0.0

    def test_costo_operazione(self):
        c = _F["mh498_costo_operazione"](OP_BUY)
        noz = 60000.0 * 88.40
        assert c["nozionale_eur"] == pytest.approx(noz)
        assert c["costo_spread"] == pytest.approx(noz * 2.0 / 10000.0)
        assert c["commissioni"] == 250.0
        assert c["costo_totale"] == pytest.approx(noz * 2.0 / 10000.0 + 250.0)


class TestW498Netting:
    def test_netting_linee(self):
        gas = next(r for r in RIGHE if r["commodity"] == "TTF gas")
        assert (gas["commodity"], gas["scadenza"]) == ("TTF gas", "2027-01")
        assert gas["n_ops"] == 2
        assert gas["acquisti_mwh"] == pytest.approx(60000.0)
        assert gas["vendite_mwh"] == pytest.approx(20000.0)
        assert gas["netto_mwh"] == pytest.approx(40000.0)
        # prezzo medio ponderato sui volumi firmati
        assert gas["prezzo_medio_eur_mwh"] == pytest.approx(88.05)
        assert gas["nozionale_eur"] == pytest.approx(60000.0 * 88.40 + 20000.0 * 89.10)
        assert gas["costo_spread"] == pytest.approx(
            (60000.0 * 88.40 + 20000.0 * 89.10) * 2.0 / 10000.0)
        assert gas["commissioni"] == pytest.approx(370.0)
        assert gas["costo_totale"] == pytest.approx(gas["costo_spread"] + 370.0)

    def test_netting_seconda_linea(self):
        pwr = next(r for r in RIGHE if r["commodity"] == "Power baseload DE")
        assert pwr["netto_mwh"] == pytest.approx(49938.26)
        assert pwr["prezzo_medio_eur_mwh"] == pytest.approx(116.20)

    def test_netting_ordinato(self):
        assert len(RIGHE) == 2
        chiavi = [(r["commodity"], r["scadenza"]) for r in RIGHE]
        assert chiavi == sorted(chiavi)

    def test_netting_netto_zero_prezzo_none(self):
        b = _op("2026-10-12", "TTF gas", "2027-01", "ACQUISTO", 100.0, 90.0, 2.0, 0.0)
        s = _op("2026-10-12", "TTF gas", "2027-01", "VENDITA", 100.0, 90.0, 2.0, 0.0)
        righe = _F["mh498_netting"]([b, s])
        assert righe[0]["netto_mwh"] == pytest.approx(0.0)
        assert righe[0]["prezzo_medio_eur_mwh"] is None
        assert righe[0]["nozionale_eur"] == pytest.approx(18000.0)

    def test_netting_vuoto_ko(self):
        with pytest.raises(ValueError):
            _F["mh498_netting"]([])


class TestW498Riepilogo:
    def _rie(self, budget, tol=0.05):
        op = _op("2026-10-12", "TTF gas", "2027-01", "ACQUISTO",
                 100000.0, 100.0, 5.0, 100.0)
        return _F["mh498_riepilogo"]([op], budget, tol)

    def test_verdetti(self):
        assert self._rie(10000.0)["verdetto"] == "SOTTO_BUDGET"
        assert self._rie(5000.0)["verdetto"] == "IN_LINEA"
        assert self._rie(4000.0)["verdetto"] == "SOPRA_BUDGET"
        # costo = 5100 esatto
        r = self._rie(10000.0)
        assert r["costo_totale"] == pytest.approx(5100.0)
        assert r["varianza_eur"] == pytest.approx(-4900.0)
        assert r["varianza_pct"] == pytest.approx(-0.49)
        assert r["n_operazioni"] == 1
        assert r["mwh_netti"] == pytest.approx(100000.0)

    def test_verdetto_bordo(self):
        # costo == budget*(1-tol) -> SOTTO_BUDGET
        assert _F["mh498_verdetto"](5100.0, 5100.0 / 0.95, 0.05) == "SOTTO_BUDGET"
        # costo == budget*(1+tol) -> IN_LINEA
        assert _F["mh498_verdetto"](5100.0, 5100.0 / 1.05, 0.05) == "IN_LINEA"

    def test_riepilogo_ko(self):
        with pytest.raises(ValueError):
            _F["mh498_riepilogo"]([OP_BUY], 0.0, 0.05)
        with pytest.raises(ValueError):
            _F["mh498_riepilogo"]([], 10000.0, 0.05)


def test_registry_tab498():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(encoding="utf-8")
    line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
    titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
    assert len(titoli) == 913
    assert TITLE498 in titoli
    assert src.count(TITLE498) == 3
    assert "tab499, tab500, tab501, tab502, tab503, tab504, tab505, tab506, tab507, tab508, tab509, tab510, tab511, tab512, tab513, tab514, tab515, tab516, tab517, tab518, tab519, tab520, tab521, tab522, tab523, tab524, tab525, tab526, tab527, tab528, tab529, tab530, tab531, tab532, tab533, tab534, tab535, tab536, tab537, tab538, tab539, tab540, tab541, tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
    assert "    with tab498:" in src
    dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
    assert "tab498" in dvars
    withs = re.findall(r"    with (tab\d+):", src)
    assert "tab498" in withs
    assert len(withs) == len(dvars) == 913
    # ordine: tab498 dopo tab497
    _decl498 = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
    assert _decl498.index(f'"{TITLE497}"') < _decl498.index(f'"{TITLE498}"')
    assert titoli[dvars.index("tab498")] == TITLE498


def test_chiavi_st498_uniche():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(encoding="utf-8")
    keys = re.findall(r'key="(st498_[^"]+)"', src) + re.findall(
        r'key=f"(st498_[^"]+)"', src)
    assert len(keys) == len(set(keys)) > 10
