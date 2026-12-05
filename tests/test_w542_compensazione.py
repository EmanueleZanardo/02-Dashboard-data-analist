"""Test tab542 '⚖️📑 Compensazione attività/passività finanziarie (IFRS 7.13A-13F)': registry + funzioni pure."""

import math
import re
from pathlib import Path

import pytest

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh542_num", "mh542_str", "mh542_bool",
           "mh542_voce", "mh542_demo", "mh542_riepilogo")

TITLE542 = "⚖️📑 Compensazione attività/passività finanziarie (IFRS 7.13A-13F)"


def _v(vid="V-1", d="x", cp="CPTY", al=1000.0, pl=400.0, ca=0.0, cp2=0.0,
       dl=False, inn=False, sn=0.0, cc=0.0):
    return {"id": vid, "descrizione": d, "controparte": cp,
            "attivo_lordo": al, "passivo_lordo": pl,
            "comp_attivo": ca, "comp_passivo": cp2,
            "diritto_legale": dl, "intenzione_netto": inn,
            "strumenti_netting": sn, "collateral_cash": cc}


class TestW542Validatori:
    def test_num_ok(self):
        assert _F["mh542_num"](2, "x") == 2.0
        assert _F["mh542_num"](0, "x") == 0.0

    def test_num_ko(self):
        for bad in (True, False, "1", None, math.nan, math.inf,
                    -math.inf):
            with pytest.raises(ValueError):
                _F["mh542_num"](bad, "x")

    def test_str_ok_ko(self):
        assert _F["mh542_str"]("  abc  ", "x") == "abc"
        for bad in ("", "   ", None, 12, True):
            with pytest.raises(ValueError):
                _F["mh542_str"](bad, "x")

    def test_bool_ok_ko(self):
        assert _F["mh542_bool"](True, "x") is True
        assert _F["mh542_bool"](False, "x") is False
        for bad in (1, 0, "sì", None, 1.0):
            with pytest.raises(ValueError):
                _F["mh542_bool"](bad, "x")


class TestW542Voce:
    def test_nessuna_compensazione(self):
        o = _F["mh542_voce"](_v())
        assert o["esito"] == "NESSUNA_COMPENSAZIONE"
        assert o["attivo_netto"] == pytest.approx(1000.0)
        assert o["passivo_netto"] == pytest.approx(400.0)
        assert o["esposizione_residua"] == pytest.approx(1000.0)
        assert o["anomalie"] == []

    def test_compensata(self):
        o = _F["mh542_voce"](_v(ca=400.0, cp2=400.0, dl=True, inn=True,
                               sn=100.0, cc=50.0))
        assert o["esito"] == "COMPENSATA"
        assert o["compensazione_ammessa"] is True
        assert o["attivo_netto"] == pytest.approx(600.0)
        assert o["passivo_netto"] == pytest.approx(0.0)
        assert o["esposizione_residua"] == pytest.approx(450.0)
        assert o["anomalie"] == []

    def test_solo_informativa(self):
        o = _F["mh542_voce"](_v(dl=True, inn=False, sn=400.0, cc=100.0))
        assert o["esito"] == "SOLO_INFORMATIVA"
        assert o["attivo_netto"] == pytest.approx(1000.0)
        assert o["esposizione_residua"] == pytest.approx(500.0)
        assert o["anomalie"] == []

    def test_compensazione_non_ammessa(self):
        o = _F["mh542_voce"](_v(ca=400.0, cp2=400.0, dl=True, inn=False))
        assert o["esito"] == "COMPENSAZIONE_NON_AMMESSA"
        assert o["compensazione_ammessa"] is False
        assert o["attivo_netto"] == pytest.approx(1000.0)
        assert len(o["anomalie"]) == 1
        assert "32.42" in o["anomalie"][0]

    def test_garanzie_eccedono(self):
        o = _F["mh542_voce"](_v(sn=900.0, cc=200.0))
        assert o["esito"] == "SOLO_INFORMATIVA"
        assert o["esposizione_residua"] == pytest.approx(-100.0)
        assert len(o["anomalie"]) == 1

    def test_voce_ko(self):
        with pytest.raises(ValueError):
            _F["mh542_voce"]("x")
        with pytest.raises(ValueError):
            _F["mh542_voce"]({k: 0 for k in ()} | {"id": "A"})
        with pytest.raises(ValueError):
            _F["mh542_voce"](_v(al=-1.0))
        with pytest.raises(ValueError):
            _F["mh542_voce"](_v(pl=-5.0))
        with pytest.raises(ValueError):
            _F["mh542_voce"](_v(ca=1000.01))
        with pytest.raises(ValueError):
            _F["mh542_voce"](_v(cp2=400.01))
        with pytest.raises(ValueError):
            _F["mh542_voce"](_v(sn=-1.0))
        with pytest.raises(ValueError):
            _F["mh542_voce"](_v(cc=-1.0))
        with pytest.raises(ValueError):
            _F["mh542_voce"](_v(dl=1))


class TestW542Demo:
    def test_demo_esiti(self):
        righe = [_F["mh542_voce"](d) for d in _F["mh542_demo"]()]
        assert [r["esito"] for r in righe] == [
            "COMPENSATA", "SOLO_INFORMATIVA", "NESSUNA_COMPENSAZIONE"]
        assert righe[0]["esposizione_residua"] == pytest.approx(
            1500000.0)
        assert righe[1]["esposizione_residua"] == pytest.approx(300000.0)
        assert righe[2]["esposizione_residua"] == pytest.approx(
            1200000.0)


class TestW542Riepilogo:
    def _demo(self):
        return [_F["mh542_voce"](d) for d in _F["mh542_demo"]()]

    def test_totali_demo(self):
        ri = _F["mh542_riepilogo"](self._demo())
        assert ri["n"] == 3
        assert ri["attivo_lordo"] == pytest.approx(12700000.0)
        assert ri["comp_attivo"] == pytest.approx(6200000.0)
        assert ri["attivo_netto"] == pytest.approx(6500000.0)
        assert ri["passivo_netto"] == pytest.approx(2900000.0)
        assert ri["esposizione_residua"] == pytest.approx(3000000.0)
        assert ri["quota_compensata_pct"] == pytest.approx(
            6200000.0 / 12700000.0 * 100.0)
        assert ri["n_anomalie"] == 0

    def test_verdetto_compensazione_parziale(self):
        ri = _F["mh542_riepilogo"](self._demo())
        assert ri["verdetto"] == "COMPENSAZIONE_PARZIALE"

    def test_verdetto_netting_significativo(self):
        righe = [_F["mh542_voce"](_v("A", "a", "C", 100.0, 60.0, 60.0,
                                     60.0, True, True))]
        ri = _F["mh542_riepilogo"](righe)
        assert ri["verdetto"] == "NETTING_SIGNIFICATIVO"

    def test_verdetto_da_verificare(self):
        righe = [_F["mh542_voce"](_v("A", "a", "C", 100.0, 60.0, 60.0,
                                     60.0, True, False))]
        ri = _F["mh542_riepilogo"](righe)
        assert ri["verdetto"] == "COMPENSAZIONI_DA_VERIFICARE"

    def test_verdetto_solo_informativa(self):
        righe = [_F["mh542_voce"](_v("A", "a", "C", sn=10.0))]
        ri = _F["mh542_riepilogo"](righe)
        assert ri["verdetto"] == "SOLO_INFORMATIVA_NETTING"

    def test_verdetto_nessuna(self):
        righe = [_F["mh542_voce"](_v("A", "a", "C"))]
        ri = _F["mh542_riepilogo"](righe)
        assert ri["verdetto"] == "NESSUNA_COMPENSAZIONE"

    def test_riepilogo_ko(self):
        with pytest.raises(ValueError):
            _F["mh542_riepilogo"]([])
        with pytest.raises(ValueError):
            _F["mh542_riepilogo"]("x")
        with pytest.raises(ValueError):
            _F["mh542_riepilogo"]([_F["mh542_voce"](_v())] * 5)
        with pytest.raises(ValueError):
            _F["mh542_riepilogo"](["x"])
        with pytest.raises(ValueError):
            _F["mh542_riepilogo"]([{"id": "A"}])


class TestW542Registry:
    def test_titolo_542_presente(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        assert src.count(TITLE542) == 3

    def test_registry_tab_count_542(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        assert len(re.findall(r"tab\d+", line.split("= st.tabs([")[0])) == 913
        assert len(re.findall(r"^\s*with (tab\d+):", src, re.M)) == 913

    def test_tab542_chain(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        assert ", tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
        assert "with tab542:" in src

    def test_chiavi_st542_uniche(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        keys = re.findall(r'key=f?"(st542_[^\\"]+)"', src)
        assert len(set(keys)) == len(keys) >= 10
