"""Test tab593 "🔥📈 Spark/Dark spread: margini di generazione (clean)": registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh593_num", "mh593_nneg", "mh593_eff", "mh593_serie",
           "mh593_spread", "mh593_clean", "mh593_serie_spread",
           "mh593_serie_clean", "mh593_kpi", "mh593_confronto",
           "mh593_fuel_switch", "mh593_demo", "_mh593_eta")

TITLE593 = "🔥📈 Spark/Dark spread: margini di generazione (clean)"

DEMO = _F["mh593_demo"]()


class TestW593Validatori:
    def test_num_ok(self):
        assert _F["mh593_num"](2, "x") == 2.0
        assert _F["mh593_num"](-3.5, "x") == -3.5

    def test_num_ko(self):
        for bad in (True, False, "2", None, [1], math.nan, math.inf):
            with pytest.raises(ValueError):
                _F["mh593_num"](bad, "x")

    def test_nneg(self):
        assert _F["mh593_nneg"](0, "x") == 0.0
        assert _F["mh593_nneg"](1.5, "x") == 1.5
        with pytest.raises(ValueError):
            _F["mh593_nneg"](-0.1, "x")

    def test_eff(self):
        assert _F["mh593_eff"](55, "e") == 55.0
        assert _F["mh593_eff"](100, "e") == 100.0
        for bad in (0, -1, 100.01, "x", True):
            with pytest.raises(ValueError):
                _F["mh593_eff"](bad, "e")


class TestW593Serie:
    def test_ok(self):
        assert _F["mh593_serie"]([1, 2.5, -3], "s") == [1.0, 2.5, -3.0]
        assert _F["mh593_serie"]((4,), "s") == [4.0]

    def test_ko(self):
        for bad in ([], "", "1,2", None, 5, [1, "x"], [True], [math.nan]):
            with pytest.raises(ValueError):
                _F["mh593_serie"](bad, "s")


class TestW593Formule:
    def test_spread(self):
        # P=80, F=40, eta=50% -> 80 - 80 = 0
        assert _F["mh593_spread"](80, 40, 50) == pytest.approx(0.0)
        # eta=100% -> 80 - 40 = 40
        assert _F["mh593_spread"](80, 40, 100) == pytest.approx(40.0)

    def test_spread_negativi(self):
        with pytest.raises(ValueError):
            _F["mh593_spread"](80, -1, 50)
        with pytest.raises(ValueError):
            _F["mh593_spread"](80, 40, 0)

    def test_clean(self):
        # spread=10, co2=100, ef=0.2, eta=50% -> 10 - 40 = -30
        assert _F["mh593_clean"](10, 100, 0.2, 50) == pytest.approx(-30.0)

    def test_clean_senza_co2(self):
        assert _F["mh593_clean"](7.5, 0, 0.341, 40) == pytest.approx(7.5)

    def test_serie_spread(self):
        r = _F["mh593_serie_spread"]([100, 80], [40, 40], 50)
        assert r == pytest.approx([20.0, 0.0])

    def test_serie_spread_lunghezze(self):
        with pytest.raises(ValueError):
            _F["mh593_serie_spread"]([100, 80], [40], 50)

    def test_serie_clean_scalare_e_serie(self):
        r1 = _F["mh593_serie_clean"]([10, 10], 100, 0.2, 50)
        r2 = _F["mh593_serie_clean"]([10, 10], [100, 50], 0.2, 50)
        assert r1 == pytest.approx([-30.0, -30.0])
        assert r2 == pytest.approx([-30.0, -10.0])

    def test_serie_clean_lunghezze(self):
        with pytest.raises(ValueError):
            _F["mh593_serie_clean"]([10, 10], [100], 0.2, 50)


class TestW593Kpi:
    def test_kpi(self):
        k = _F["mh593_kpi"]([10, -5, 0, 20])
        assert k["n"] == 4
        assert k["media"] == pytest.approx(6.25)
        assert k["minimo"] == pytest.approx(-5.0)
        assert k["massimo"] == pytest.approx(20.0)
        assert k["somma"] == pytest.approx(25.0)
        assert k["ore_positive"] == 2
        assert k["ore_negative"] == 1
        assert k["pct_positive"] == pytest.approx(50.0)
        assert k["pct_negative"] == pytest.approx(25.0)

    def test_kpi_vuoto(self):
        with pytest.raises(ValueError):
            _F["mh593_kpi"]([])


class TestW593Confronto:
    def test_migliore(self):
        r = _F["mh593_confronto"]({"gas": 3.5, "carbone": 9.2})
        assert r["migliore"] == "carbone"
        assert [n for n, _ in r["classifica"]] == ["carbone", "gas"]

    def test_pareggio_deterministico(self):
        r = _F["mh593_confronto"]({"b": 1.0, "a": 1.0})
        assert r["migliore"] == "a"

    def test_ko(self):
        for bad in ({}, {"x": "no"}, {"": 1.0}, {"x": True}, [("a", 1)]):
            with pytest.raises(ValueError):
                _F["mh593_confronto"](bad)


class TestW593FuelSwitch:
    def test_switch(self):
        r = _F["mh593_fuel_switch"]([5, 1, 3], [4, 6, 3])
        assert r["ore_gas_vince"] == 1
        assert r["ore_carbone_vince"] == 1
        assert r["ore_pari"] == 1
        assert r["n"] == 3
        assert r["pct_gas_vince"] == pytest.approx(100.0 / 3)

    def test_lunghezze(self):
        with pytest.raises(ValueError):
            _F["mh593_fuel_switch"]([1, 2], [1])


class TestW593Demo:
    def test_demo_shape(self):
        assert len(DEMO["power"]) == 48
        assert len(DEMO["gas"]) == 48
        assert len(DEMO["coal"]) == 48
        assert DEMO["co2"] == pytest.approx(82.5)
        assert DEMO["eff_gas"] == pytest.approx(55.0)
        assert DEMO["eff_coal"] == pytest.approx(40.0)

    def test_demo_coerente(self):
        sp = _F["mh593_serie_spread"](DEMO["power"], DEMO["gas"],
                                      DEMO["eff_gas"])
        cs = _F["mh593_serie_clean"](sp, DEMO["co2"], DEMO["ef_gas"],
                                     DEMO["eff_gas"])
        k = _F["mh593_kpi"](cs)
        assert k["n"] == 48
        # con CO2 a 82.5 il clean spark medio della demo e' negativo
        assert k["media"] < 0


class TestW593Registry:
    def _src(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def test_tab_count(self):
        m = re.search(r"= st\.tabs\(\[(.*?)\]\)", self._src(), re.S)
        titles = re.findall(r'"([^"]+)"', m.group(1))
        assert len(titles) == 913
        assert TITLE593 in titles
        assert TITLE593 in titles

    def test_chain(self):
        assert ", tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in self._src()
        assert "with tab593:" in self._src()

    def test_keys(self):
        keys = set(re.findall(r"st593_[a-z0-9_]+", self._src()))
        assert len(keys) >= 12, keys
