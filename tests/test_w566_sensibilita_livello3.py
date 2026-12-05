"""Test tab566 "Sensibilita' fair value livello 3 (IFRS 7.27(h))": registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh566_num", "mh566_str", "mh566_livello",
           "mh566_posizione", "mh566_demo", "mh566_riepilogo")

TITLE566 = ("\U0001F4CA\U0001F3AF Sensibilita' fair value livello 3 "
            "(IFRS 7.27(h))")


def _v(pid="P-L3-1", descrizione="pos", livello="LIVELLO_3", fv=100.0,
       inome="volatilita'", ibase=1.0, shock=10.0):
    return _F["mh566_posizione"](pid, descrizione, livello, fv, inome,
                                 ibase, shock)


class TestW566Validatori:
    def test_num_ok(self):
        assert _F["mh566_num"](2, "x") == 2.0
        assert _F["mh566_num"](-3.5, "x") == -3.5
        assert _F["mh566_num"](0, "x") == 0.0

    def test_num_ko(self):
        for bad in (True, "1", None, math.nan, math.inf):
            with pytest.raises(ValueError):
                _F["mh566_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh566_str"]("  abc ", "x") == "abc"

    def test_str_ko(self):
        for bad in ("", "   ", None, 5, b"a"):
            with pytest.raises(ValueError):
                _F["mh566_str"](bad, "x")

    def test_livello_ok(self):
        for t in ("LIVELLO_1", "livello_2", " Livello_3 "):
            assert _F["mh566_livello"](t) == t.strip().upper()

    def test_livello_ko(self):
        for bad in ("LIVELLO_4", "", None, 2):
            with pytest.raises(ValueError):
                _F["mh566_livello"](bad)


class TestW566Posizione:
    def test_hand_computed(self):
        p = _F["mh566_posizione"]("POS-L3-001", "Spark spread",
                                  "LIVELLO_3", 4_800_000.0,
                                  "volatilita'", 0.42, 15.0)
        assert p["id"] == "POS-L3-001"
        assert p["livello"] == "LIVELLO_3"
        assert p["fv_shock_su"] == pytest.approx(5_520_000.0)
        assert p["fv_shock_giu"] == pytest.approx(4_080_000.0)
        assert p["var_max_pct"] == pytest.approx(15.0)

    def test_shock_non_positivo_non_calcolabile(self):
        p = _v(shock=0.0)
        assert p["fv_shock_su"] is None
        assert p["fv_shock_giu"] is None
        assert p["var_max_pct"] is None

    def test_input_ko(self):
        with pytest.raises(ValueError):
            _v(pid="")
        with pytest.raises(ValueError):
            _v(descrizione="  ")
        with pytest.raises(ValueError):
            _v(livello="LIVELLO_0")
        with pytest.raises(ValueError):
            _v(fv=math.nan)
        with pytest.raises(ValueError):
            _v(ibase="x")
        with pytest.raises(ValueError):
            _v(shock=None)


class TestW566Demo:
    def test_demo_shape(self):
        d = _F["mh566_demo"]()
        assert len(d) == 3
        assert [p["id"] for p in d] == ["POS-L3-001", "POS-L3-002",
                                       "POS-L3-003"]
        assert [p["livello"] for p in d] == ["LIVELLO_3"] * 3

    def test_demo_shocks(self):
        d = _F["mh566_demo"]()
        assert [p["var_max_pct"] for p in d] == [15.0, 10.0, 20.0]


class TestW566Riepilogo:
    def test_verdetto_demo(self):
        r = _F["mh566_riepilogo"](_F["mh566_demo"]())
        assert r["verdetto"] == "SENSIBILITA_ELEVATA"
        assert r["n_posizioni"] == 3
        assert r["fair_value_totale"] == pytest.approx(19_200_000.0)
        assert r["sensibilita_max_pct"] == pytest.approx(20.0)
        assert r["n_sopra_soglia"] == 3
        assert r["n_anomalie"] == 0
        assert all(p["sopra_soglia"] for p in r["analizzate"])

    def test_sensibilita_contenuta_soglia_alta(self):
        r = _F["mh566_riepilogo"](_F["mh566_demo"](), soglia_pct=25.0)
        assert r["verdetto"] == "SENSIBILITA_CONTENUTA"
        assert r["n_sopra_soglia"] == 0

    def test_anomalia_fv_nullo(self):
        r = _F["mh566_riepilogo"]([_v(pid="A"),
                                   _v(pid="Z", fv=0.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("nullo o negativo" in a.lower()
                   for p in r["analizzate"] for a in p["anomalie"])

    def test_anomalia_fv_negativo(self):
        r = _F["mh566_riepilogo"]([_v(pid="A"),
                                   _v(pid="Z", fv=-5.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("nullo o negativo" in a.lower()
                   for p in r["analizzate"] for a in p["anomalie"])

    def test_anomalia_shock_non_positivo(self):
        r = _F["mh566_riepilogo"]([_v(pid="Z", shock=0.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("shock non positivo" in a.lower()
                   for p in r["analizzate"] for a in p["anomalie"])

    def test_anomalia_livello_non_3(self):
        r = _F["mh566_riepilogo"](
            [_v(pid="Z", livello="LIVELLO_2", inome="")])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("non di livello 3" in a.lower()
                   for p in r["analizzate"] for a in p["anomalie"])
        # su livello 2 l'input mancante non genera anche l'anomalia
        # "input non osservabile non dichiarato"
        assert not any("non osservabile non dichiarato" in a.lower()
                       for p in r["analizzate"] for a in p["anomalie"])

    def test_anomalia_input_mancante_livello_3(self):
        r = _F["mh566_riepilogo"]([_v(pid="Z", inome="  ")])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("input non osservabile non dichiarato" in a.lower()
                   for p in r["analizzate"] for a in p["anomalie"])

    def test_anomalia_id_duplicato(self):
        r = _F["mh566_riepilogo"]([_v(pid="X"), _v(pid="x")])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("duplicato" in a.lower()
                   for p in r["analizzate"] for a in p["anomalie"])

    def test_anomalie_prevalgono_su_elevata(self):
        # sensibilita' elevata MA con anomalia -> ANOMALIE_DA_VERIFICARE
        r = _F["mh566_riepilogo"]([_v(pid="A", shock=20.0),
                                   _v(pid="A", shock=25.0)])
        assert r["sensibilita_max_pct"] == pytest.approx(25.0)
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"

    def test_nessuna_posizione(self):
        r = _F["mh566_riepilogo"]([_v(pid="Z", fv=0.0, shock=0.0)])
        assert r["verdetto"] == "NESSUNA_POSIZIONE"

    def test_lista_vuota(self):
        with pytest.raises(ValueError):
            _F["mh566_riepilogo"]([])

    def test_soglia_ko(self):
        for bad in (-1.0, 101.0, math.nan):
            with pytest.raises(ValueError):
                _F["mh566_riepilogo"]([_v()], soglia_pct=bad)


class TestW566Registry:
    def test_titolo_presente(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        assert f'"{TITLE566}"' in src

    def test_conteggio_tab(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        m = re.search(r"= st\.tabs\(\[(.*?)\]\)", src, re.S)
        titles = re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))
        assert len(titles) == 913
        assert TITLE566 in titles

    def test_chain_tab_var(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        assert ", tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
        assert "with tab566:" in src

    def test_chiavi_univoche(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        keys = set(re.findall(r"st566_[a-z0-9_]+", src))
        assert len(keys) >= 12, keys
