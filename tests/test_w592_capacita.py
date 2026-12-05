"""Test tab592 "⚡🏛️ Asta del mercato della capacità: clearing e de-rating": registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh592_num", "mh592_pos", "mh592_nneg", "mh592_pct",
           "mh592_str", "mh592_unita", "mh592_domanda",
           "mh592_prezzo_domanda", "mh592_clearing", "mh592_riepilogo",
           "mh592_demo")

TITLE592 = "⚡🏛️ Asta del mercato della capacità: clearing e de-rating"

DEMO_U = [_F["mh592_unita"](*_r)
          for _r in _F["mh592_demo"]()["unita"]]
DEMO_D = {"target_mw": 600.0, "pmax": 75.0}


class TestW592Validatori:
    def test_num_ok(self):
        assert _F["mh592_num"](2, "x") == 2.0
        assert _F["mh592_num"](-3.5, "x") == -3.5

    def test_num_ko(self):
        for bad in (True, "1", None, math.nan, math.inf):
            with pytest.raises(ValueError):
                _F["mh592_num"](bad, "x")

    def test_pos_ko(self):
        for bad in (0, -1.5):
            with pytest.raises(ValueError):
                _F["mh592_pos"](bad, "x")
        assert _F["mh592_pos"](0.5, "x") == 0.5

    def test_nneg_ko(self):
        with pytest.raises(ValueError):
            _F["mh592_nneg"](-0.1, "x")
        assert _F["mh592_nneg"](0, "x") == 0.0

    def test_pct_ko(self):
        for bad in (-0.1, 100.1):
            with pytest.raises(ValueError):
                _F["mh592_pct"](bad, "x")
        assert _F["mh592_pct"](0, "x") == 0.0
        assert _F["mh592_pct"](100, "x") == 100.0

    def test_str_ok_ko(self):
        assert _F["mh592_str"]("  a ", "x") == "a"
        for bad in ("", "   ", 5, None):
            with pytest.raises(ValueError):
                _F["mh592_str"](bad, "x")

    def test_unita_ok(self):
        u = _F["mh592_unita"](" U1 ", "CCGT", 400, 90, 12)
        assert u == {"id": "U1", "descr": "CCGT", "targa_mw": 400.0,
                     "derating_pct": 90.0, "offerta": 12.0,
                     "derated_mw": 360.0}

    def test_unita_ko(self):
        with pytest.raises(ValueError):
            _F["mh592_unita"]("U1", "d", 0, 90, 12)       # targa <= 0
        with pytest.raises(ValueError):
            _F["mh592_unita"]("U1", "d", 100, 101, 12)    # derating > 100
        with pytest.raises(ValueError):
            _F["mh592_unita"]("U1", "d", 100, 90, -1)     # bid < 0
        with pytest.raises(ValueError):
            _F["mh592_unita"]("", "d", 100, 90, 12)       # id vuoto

    def test_domanda_ko(self):
        with pytest.raises(ValueError):
            _F["mh592_domanda"](0, 75)
        with pytest.raises(ValueError):
            _F["mh592_domanda"](600, 0)


class TestW592Domanda:
    def test_bordi(self):
        assert _F["mh592_prezzo_domanda"](0.0, DEMO_D) == 75.0
        assert _F["mh592_prezzo_domanda"](600.0, DEMO_D) == 0.0
        assert _F["mh592_prezzo_domanda"](1200.0, DEMO_D) == 0.0

    def test_lineare(self):
        assert _F["mh592_prezzo_domanda"](300.0, DEMO_D) == pytest.approx(37.5)
        assert _F["mh592_prezzo_domanda"](150.0, DEMO_D) == pytest.approx(56.25)


class TestW592Clearing:
    def _u(self, uid, targa, der, bid, descr="d"):
        return _F["mh592_unita"](uid, descr, targa, der, bid)

    def test_demo_hand_computed(self):
        # Ordine di merito: CC1(12,360) -> DR1(18,40) -> ST1(25,50) -> OC1(55,190)
        # Confronto a INIZIO blocco (unità marginale = scalino che incrocia
        # la domanda): CC1: P(0)=75 >= 12 ok; DR1: P(360)=30 >= 18 ok;
        # ST1: P(400)=25 >= 25 ok (marginale, fissa il prezzo);
        # OC1: P(450)=18.75 < 55 stop.
        r = _F["mh592_clearing"](DEMO_U, DEMO_D)
        assert [u["id"] for u in r["accettate"]] == ["CC1", "DR1", "ST1"]
        assert [u["id"] for u in r["rifiutate"]] == ["OC1"]
        assert r["prezzo_clearing"] == pytest.approx(25.0)
        assert r["q_accettata_mw"] == pytest.approx(450.0)
        assert r["deficit_mw"] == pytest.approx(150.0)
        assert r["verdetto"] == "COPERTURA_PARZIALE"
        assert r["costo_totale_eur_anno"] == pytest.approx(25.0 * 450 * 1000)
        assert not r["prezzo_al_cap"]
        cc1 = r["accettate"][0]
        assert cc1["margine_eur_anno"] == pytest.approx(360 * 1000 * (25 - 12))
        st1 = r["accettate"][2]
        assert st1["margine_eur_anno"] == pytest.approx(0.0)  # marginale

    def test_piena_copertura(self):
        # A fissa il prezzo (20), B chiude il fabbisogno a bid 0.
        uu = [self._u("A", 60, 100, 20), self._u("B", 50, 100, 0)]
        r = _F["mh592_clearing"](uu, _F["mh592_domanda"](100, 50))
        assert r["verdetto"] == "PIENA_COPERTURA"
        assert r["q_accettata_mw"] == pytest.approx(110.0)
        assert r["deficit_mw"] == pytest.approx(0.0)
        assert r["prezzo_clearing"] == pytest.approx(20.0)

    def test_nessuna_accettazione(self):
        uu = [self._u("A", 10, 100, 100)]
        r = _F["mh592_clearing"](uu, _F["mh592_domanda"](100, 50))
        assert r["verdetto"] == "NESSUNA_ACCETTAZIONE"
        assert r["prezzo_clearing"] == 0.0
        assert r["q_accettata_mw"] == pytest.approx(0.0)

    def test_prezzo_al_cap(self):
        # Unità a derating 0: Q cumulata resta 0, P(0) = Pmax -> bid=Pmax passa.
        uu = [self._u("A", 100, 0, 50)]
        r = _F["mh592_clearing"](uu, _F["mh592_domanda"](100, 50))
        assert r["prezzo_clearing"] == pytest.approx(50.0)
        assert r["prezzo_al_cap"] is True

    def test_tie_break_deterministico(self):
        uu = [self._u("piccola", 50, 100, 10),
              self._u("grande", 100, 100, 10)]
        r = _F["mh592_clearing"](uu, _F["mh592_domanda"](1000, 50))
        assert [u["id"] for u in r["accettate"]] == ["grande", "piccola"]

    def test_stop_al_primo_rifiuto(self):
        # B rifiutata: C ha bid maggiore e non può passare dopo.
        uu = [self._u("A", 10, 100, 5), self._u("B", 500, 100, 60),
              self._u("C", 10, 100, 61)]
        r = _F["mh592_clearing"](uu, _F["mh592_domanda"](100, 50))
        assert [u["id"] for u in r["accettate"]] == ["A"]
        assert [u["id"] for u in r["rifiutate"]] == ["B", "C"]

    def test_id_duplicati_e_vuota(self):
        uu = [self._u("A", 10, 100, 5), self._u("A", 10, 100, 6)]
        with pytest.raises(ValueError):
            _F["mh592_clearing"](uu, _F["mh592_domanda"](100, 50))
        with pytest.raises(ValueError):
            _F["mh592_clearing"]([], _F["mh592_domanda"](100, 50))

    def test_riepilogo(self):
        r = _F["mh592_clearing"](DEMO_U, DEMO_D)
        s = _F["mh592_riepilogo"](r)
        assert "COPERTURA_PARZIALE" in s
        assert "25.00" in s


class TestW592Registry:
    def _src(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def test_tab_count(self):
        m = re.search(r"= st\.tabs\(\[(.*?)\]\)", self._src(), re.S)
        titles = re.findall(r'"([^"]+)"', m.group(1))
        assert len(titles) == 913
        assert TITLE592 in titles
        assert TITLE592 in titles

    def test_chain(self):
        assert ", tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in self._src()
        assert "with tab592:" in self._src()

    def test_keys(self):
        keys = set(re.findall(r"st592_[a-z0-9_]+", self._src()))
        assert len(keys) >= 12, keys
