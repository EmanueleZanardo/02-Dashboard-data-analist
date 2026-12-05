"""Test tab543 '📊📋 P&L per categoria (IFRS 7.20)': registry + funzioni pure."""

import math
import re
from pathlib import Path

import pytest

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh543_num", "mh543_str", "mh543_cat",
           "mh543_voce", "mh543_demo", "mh543_riepilogo")

TITLE543 = "📊📋 P&L per categoria (IFRS 7.20)"


def _v(vid="V-1", d="x", cat="FVTPL", ia=0.0, uf=0.0, dv=0.0, ip=0.0,
       ie=0.0, cn=0.0):
    return {"id": vid, "descrizione": d, "categoria": cat,
            "interessi_attivi": ia, "utili_fv": uf, "dividendi": dv,
            "interessi_passivi": ip, "impairment_ecl": ie,
            "commissioni_nette": cn}


class TestW543Validatori:
    def test_num_ok(self):
        assert _F["mh543_num"](2, "x") == 2.0
        assert _F["mh543_num"](-3.5, "x") == -3.5

    def test_num_ko(self):
        for bad in (True, False, "1", None, math.nan, math.inf,
                    -math.inf):
            with pytest.raises(ValueError):
                _F["mh543_num"](bad, "x")

    def test_str_ok_ko(self):
        assert _F["mh543_str"]("  abc  ", "x") == "abc"
        for bad in ("", "   ", None, 12, True):
            with pytest.raises(ValueError):
                _F["mh543_str"](bad, "x")

    def test_cat_ok_ko(self):
        for c in ("FVTPL", "COSTO_AMMORTIZZATO", "FVOCI"):
            assert _F["mh543_cat"](c, "x") == c
        for bad in ("AC", "fvtpl", "", None, 1):
            with pytest.raises(ValueError):
                _F["mh543_cat"](bad, "x")


class TestW543Voce:
    def test_pl_calcolo(self):
        o = _F["mh543_voce"](_v(cat="COSTO_AMMORTIZZATO", ia=1000.0,
                               uf=0.0, dv=0.0, ip=200.0, ie=50.0,
                               cn=-30.0))
        assert o["pl_netto"] == pytest.approx(720.0)
        assert o["anomalie"] == []

    def test_fv_su_non_fvtpl_anomalia(self):
        o = _F["mh543_voce"](_v(cat="COSTO_AMMORTIZZATO", uf=500.0))
        assert len(o["anomalie"]) == 1
        assert "FVTPL" in o["anomalie"][0]

    def test_ecl_su_fvtpl_anomalia(self):
        o = _F["mh543_voce"](_v(ie=100.0, uf=50.0))
        assert len(o["anomalie"]) == 1
        assert "5.5.1" in o["anomalie"][0]

    def test_dividendi_su_ac_anomalia(self):
        o = _F["mh543_voce"](_v(cat="COSTO_AMMORTIZZATO", dv=80.0))
        assert len(o["anomalie"]) == 1
        assert "dividendi" in o["anomalie"][0]

    def test_fvtpl_senza_movimenti_anomalia(self):
        o = _F["mh543_voce"](_v())
        assert len(o["anomalie"]) == 1
        assert "senza alcun movimento" in o["anomalie"][0]

    def test_voce_ko(self):
        with pytest.raises(ValueError):
            _F["mh543_voce"]("x")
        with pytest.raises(ValueError):
            _F["mh543_voce"]({k: 0 for k in ()} | {"id": "A"})
        with pytest.raises(ValueError):
            _F["mh543_voce"](_v(vid="  "))
        with pytest.raises(ValueError):
            _F["mh543_voce"](_v(cat="X"))
        with pytest.raises(ValueError):
            _F["mh543_voce"](_v(ia=-1.0))
        with pytest.raises(ValueError):
            _F["mh543_voce"](_v(dv=-1.0))
        with pytest.raises(ValueError):
            _F["mh543_voce"](_v(ip=-1.0))
        with pytest.raises(ValueError):
            _F["mh543_voce"](_v(ie=-1.0))


class TestW543Demo:
    def test_demo_totali(self):
        righe = [_F["mh543_voce"](d) for d in _F["mh543_demo"]()]
        assert [r["categoria"] for r in righe] == [
            "FVTPL", "COSTO_AMMORTIZZATO", "FVOCI"]
        assert [r["pl_netto"] for r in righe] == [
            pytest.approx(85000.0), pytest.approx(10500.0),
            pytest.approx(19500.0)]
        assert all(r["anomalie"] == [] for r in righe)


class TestW543Riepilogo:
    def _demo(self):
        return [_F["mh543_voce"](d) for d in _F["mh543_demo"]()]

    def test_totali_demo(self):
        ri = _F["mh543_riepilogo"](self._demo())
        assert ri["n"] == 3
        assert ri["pl_totale"] == pytest.approx(115000.0)
        assert ri["per_categoria"] == {
            "FVTPL": pytest.approx(85000.0),
            "COSTO_AMMORTIZZATO": pytest.approx(10500.0),
            "FVOCI": pytest.approx(19500.0)}
        assert ri["categoria_dominante"] == "FVTPL"
        assert ri["quota_dominante_pct"] == pytest.approx(
            85000.0 / 115000.0 * 100.0)
        assert ri["n_anomalie"] == 0
        assert ri["verdetto"] == "REDDITO_NETTO_POSITIVO"

    def test_verdetto_negativo(self):
        righe = [_F["mh543_voce"](_v("A", "a", "FVTPL", uf=-50.0))]
        ri = _F["mh543_riepilogo"](righe)
        assert ri["verdetto"] == "REDDITO_NETTO_NEGATIVO"

    def test_verdetto_pareggio(self):
        righe = [_F["mh543_voce"](_v("A", "a", "FVTPL", uf=50.0)),
                 _F["mh543_voce"](_v("B", "b", "FVOCI", uf=0.0,
                                     ia=50.0, ip=100.0))]
        ri = _F["mh543_riepilogo"](righe)
        assert ri["pl_totale"] == pytest.approx(0.0)
        assert ri["verdetto"] == "PAREGGIO"

    def test_verdetto_anomalie(self):
        righe = [_F["mh543_voce"](_v("A", "a", "COSTO_AMMORTIZZATO",
                                     uf=100.0, ia=500.0))]
        ri = _F["mh543_riepilogo"](righe)
        assert ri["n_anomalie"] == 1
        assert ri["verdetto"] == "ANOMALIE_DA_VERIFICARE"

    def test_riepilogo_ko(self):
        with pytest.raises(ValueError):
            _F["mh543_riepilogo"]([])
        with pytest.raises(ValueError):
            _F["mh543_riepilogo"]("x")
        with pytest.raises(ValueError):
            _F["mh543_riepilogo"]([_F["mh543_voce"](_v(uf=1.0))] * 5)
        with pytest.raises(ValueError):
            _F["mh543_riepilogo"](["x"])
        with pytest.raises(ValueError):
            _F["mh543_riepilogo"]([{"id": "A"}])


class TestW543Registry:
    def test_titolo_543_presente(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        assert src.count(TITLE543) == 3

    def test_registry_tab_count_543(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        assert len(re.findall(r"tab\d+", line.split("= st.tabs([")[0])) == 913
        assert len(re.findall(r"^\s*with (tab\d+):", src, re.M)) == 913

    def test_tab543_chain(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        assert ", tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
        assert "with tab543:" in src

    def test_chiavi_st543_uniche(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        keys = re.findall(r'key=f?"(st543_[^\\"]+)"', src)
        assert len(set(keys)) == len(keys) >= 10
