"""Test tab596 "🌍🏠 ETS2: costo carbonio per edifici & trasporti".

Tutti i valori attesi sono calcolati a mano nei commenti (aritmetica
indipendente dagli helper).
"""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh596_num", "mh596_nneg", "mh596_pct", "mh596_anno",
           "mh596_ef_kg_l", "mh596_costo_litro", "mh596_costo_mwh_gas",
           "mh596_prezzo_finale", "mh596_quota_pct", "mh596_costo_auto",
           "mh596_costo_riscaldamento", "mh596_cap45", "mh596_fuel_row",
           "mh596_confronto", "mh596_demo")

TITLE596 = "🌍🏠 ETS2: costo carbonio per edifici & trasporti"

DEMO = _F["mh596_demo"]()
# Demo: prezzo_ets2 = 45.0 €/t, anno 2027.
#   diesel €/l = 45*2.68/1000 = 120.6/1000 = 0.1206
#   benzina €/l = 45*2.31/1000 = 103.95/1000 = 0.10395
#   gpl €/l = 45*1.53/1000 = 68.85/1000 = 0.06885
#   gas €/MWh = 45*0.202 = 9.09
#   finale diesel = 1.70+0.1206 = 1.8206
#   quota diesel = 0.1206/1.8206*100 = 6.62419%
#   auto diesel: litri = 15000*6/100 = 900 ; annuo = 900*0.1206 = 108.54 ;
#                €/100km = 6*0.1206 = 0.7236
#   auto benzina: litri = 12000*7/100 = 840 ; annuo = 840*0.10395 = 87.318 ;
#                 €/100km = 7*0.10395 = 0.72765
#   risc gas: 15000*9.09 = 136350.0 ; risc gasolio: 2000*0.1206 = 241.2
ROW_DIESEL = _F["mh596_fuel_row"]("Diesel", "€/l", 1.70, 0.1206)


class TestW596Validatori:
    def test_num_ok(self):
        assert _F["mh596_num"](2, "x") == 2.0
        assert _F["mh596_num"](-3.5, "x") == -3.5

    def test_num_ko(self):
        for bad in (True, False, "2", None, [1], math.nan, math.inf):
            with pytest.raises(ValueError):
                _F["mh596_num"](bad, "x")

    def test_nneg(self):
        assert _F["mh596_nneg"](0, "x") == 0.0
        assert _F["mh596_nneg"](1.5, "x") == 1.5
        with pytest.raises(ValueError):
            _F["mh596_nneg"](-0.1, "x")

    def test_pct(self):
        assert _F["mh596_pct"](0, "x") == 0.0
        assert _F["mh596_pct"](100, "x") == 100.0
        for bad in (-0.1, 100.1, "x", True):
            with pytest.raises(ValueError):
                _F["mh596_pct"](bad, "x")

    def test_anno(self):
        for a in (2027, 2028, 2029, 2030, 2027.0):
            assert _F["mh596_anno"](a) == int(a)
        for bad in (2026, 2031, 2027.5, "2027", True, None):
            with pytest.raises(ValueError):
                _F["mh596_anno"](bad)


class TestW596Conversioni:
    def test_ef(self):
        assert _F["mh596_ef_kg_l"]("diesel") == 2.68
        assert _F["mh596_ef_kg_l"]("Benzina") == 2.31
        assert _F["mh596_ef_kg_l"]("GASOLIO") == 2.68
        assert _F["mh596_ef_kg_l"]("gpl") == 1.53
        for bad in ("kerosene", "", None, 2.68):
            with pytest.raises(ValueError):
                _F["mh596_ef_kg_l"](bad)

    def test_costo_litro(self):
        assert _F["mh596_costo_litro"](45.0, "diesel") == pytest.approx(0.1206)
        assert _F["mh596_costo_litro"](45.0, "benzina") == pytest.approx(
            0.10395)
        assert _F["mh596_costo_litro"](45.0, "gpl") == pytest.approx(0.06885)
        assert _F["mh596_costo_litro"](0.0, "diesel") == 0.0
        with pytest.raises(ValueError):
            _F["mh596_costo_litro"](-1.0, "diesel")

    def test_costo_mwh_gas(self):
        # 45*0.202 = 9.09
        assert _F["mh596_costo_mwh_gas"](45.0) == pytest.approx(9.09)
        assert _F["mh596_costo_mwh_gas"](100.0) == pytest.approx(20.2)
        with pytest.raises(ValueError):
            _F["mh596_costo_mwh_gas"](-5.0)

    def test_prezzo_finale(self):
        assert _F["mh596_prezzo_finale"](1.70, 0.1206) == pytest.approx(1.8206)
        assert _F["mh596_prezzo_finale"](0.0, 0.0) == 0.0
        with pytest.raises(ValueError):
            _F["mh596_prezzo_finale"](-1.0, 0.1)

    def test_quota_pct(self):
        # 0.1206/1.8206*100 = 6.6241898
        assert _F["mh596_quota_pct"](0.1206, 1.8206) == pytest.approx(6.62419,
                                                                     abs=1e-4)
        assert _F["mh596_quota_pct"](0.0, 5.0) == 0.0
        for bad in ((1.0, 0.0), (1.0, -2.0)):
            with pytest.raises(ValueError):
                _F["mh596_quota_pct"](*bad)


class TestW596Usi:
    def test_auto_diesel(self):
        v = _F["mh596_costo_auto"](15000.0, 6.0, 0.1206)
        assert v["litri_anno"] == pytest.approx(900.0)
        assert v["costo_annuo"] == pytest.approx(108.54)
        assert v["costo_100km"] == pytest.approx(0.7236)

    def test_auto_benzina(self):
        v = _F["mh596_costo_auto"](12000.0, 7.0, 0.10395)
        assert v["litri_anno"] == pytest.approx(840.0)
        assert v["costo_annuo"] == pytest.approx(87.318)
        assert v["costo_100km"] == pytest.approx(0.72765)

    def test_auto_ko(self):
        for bad in ((0, 6.0, 0.1), (-5, 6.0, 0.1), (15000, 0, 0.1),
                    (15000, 6.0, -0.1)):
            with pytest.raises(ValueError):
                _F["mh596_costo_auto"](*bad)

    def test_riscaldamento(self):
        assert _F["mh596_costo_riscaldamento"](15000.0, 9.09) == pytest.approx(
            136350.0)
        assert _F["mh596_costo_riscaldamento"](2000.0, 0.1206) == pytest.approx(
            241.2)
        with pytest.raises(ValueError):
            _F["mh596_costo_riscaldamento"](0, 9.09)

    def test_cap45(self):
        sotto = _F["mh596_cap45"](45.0)
        assert sotto["verdetto"] == "SOTTO_CAP"
        sopra = _F["mh596_cap45"](45.01)
        assert sopra["verdetto"] == "CAP_ATTIVO"
        assert "20 Mt" in sopra["nota"]


class TestW596RigaConfronto:
    def test_fuel_row_diesel(self):
        r = ROW_DIESEL
        assert r["nome"] == "Diesel"
        assert r["unita"] == "€/l"
        assert r["prezzo_base"] == 1.70
        assert r["costo_ets2"] == pytest.approx(0.1206)
        assert r["prezzo_finale"] == pytest.approx(1.8206)
        assert r["quota_pct"] == pytest.approx(6.62419, abs=1e-4)

    def test_fuel_row_ko(self):
        with pytest.raises(ValueError):
            _F["mh596_fuel_row"]("", "€/l", 1.7, 0.12)
        with pytest.raises(ValueError):
            _F["mh596_fuel_row"]("x", "", 1.7, 0.12)

    def test_confronto_piu_colpito(self):
        # quote: diesel 6.6242%, benzina 5.6069%, gas 8.7328% ->
        # piu' colpito = Gas naturale
        #   benzina: 0.10395/1.85395*100 = 5.6069473%
        #   gas: 9.09/104.09*100 = 8.7328274%
        righe = [
            _F["mh596_fuel_row"]("Diesel", "€/l", 1.70, 0.1206),
            _F["mh596_fuel_row"]("Benzina", "€/l", 1.75, 0.10395),
            _F["mh596_fuel_row"]("Gas naturale", "€/MWh", 95.0, 9.09),
        ]
        c = _F["mh596_confronto"](righe)
        assert c["piu_colpito"] == "Gas naturale"
        assert c["quota_max"] == pytest.approx(8.73283, abs=1e-4)
        assert len(c["righe"]) == 3

    def test_confronto_ko(self):
        with pytest.raises(ValueError):
            _F["mh596_confronto"]([])
        with pytest.raises(ValueError):
            _F["mh596_confronto"]([{"nome": "x"}])


class TestW596Demo:
    def test_demo(self):
        assert DEMO["prezzo_ets2"] == 45.0
        assert DEMO["anno"] == 2027
        assert DEMO["prezzi_base"]["diesel"] == 1.70
        assert DEMO["auto_diesel"]["km_anno"] == 15000.0
        assert DEMO["risc_gas_kwh"] == 15000.0
        assert DEMO["risc_gasolio_l"] == 2000.0


class TestW596Registry:
    def _src(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def test_tab_count(self):
        m = re.search(r"= st\.tabs\(\[(.*?)\]\)", self._src(), re.S)
        titles = re.findall(r'"([^"]+)"', m.group(1))
        assert len(titles) == 913
        assert TITLE596 in titles
        assert TITLE596 in titles

    def test_chain(self):
        assert ", tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in self._src()
        assert "with tab596:" in self._src()

    def test_keys(self):
        keys = set(re.findall(r"st596_[a-z0-9_]+", self._src()))
        assert len(keys) >= 12, keys

    def test_no_secrets(self):
        src = self._src()
        for pat in ("api_key", "apikey", "password", "secret"):
            assert pat not in src.lower().split("with tab596:")[1].split(
                "# Footer")[0], pat
