"""Test tab570 "Proventi e oneri da commissioni (IFRS 7.17)": registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh570_num", "mh570_str", "mh570_categoria",
           "mh570_voce", "mh570_demo", "mh570_riepilogo")

TITLE570 = ("\U0001F4B8\U0001F4CA Proventi e oneri da commissioni "
            "(IFRS 7.17)")


def _v(pid="FEE-1", descrizione="voce", cat="BROKERAGE",
       pr=100_000.0, on=40_000.0, no=50_000_000.0):
    return _F["mh570_voce"](pid, descrizione, cat, pr, on, no)


class TestW570Validatori:
    def test_num_ok(self):
        assert _F["mh570_num"](2, "x") == 2.0
        assert _F["mh570_num"](-3.5, "x") == -3.5
        assert _F["mh570_num"](0, "x") == 0.0

    def test_num_ko(self):
        for bad in (True, "1", None, math.nan, math.inf):
            with pytest.raises(ValueError):
                _F["mh570_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh570_str"]("  abc ", "x") == "abc"

    def test_str_ko(self):
        for bad in ("", "   ", None, 5, b"a"):
            with pytest.raises(ValueError):
                _F["mh570_str"](bad, "x")

    def test_categoria_ok(self):
        assert _F["mh570_categoria"]("brokerage", "x") == "BROKERAGE"
        assert _F["mh570_categoria"]("CLEARING", "x") == "CLEARING"
        assert _F["mh570_categoria"]("finanziamento", "x") == "FINANZIAMENTO"

    def test_categoria_ko(self):
        for bad in ("XYZ", "", None, "DERIVATI"):
            with pytest.raises(ValueError):
                _F["mh570_categoria"](bad, "x")


class TestW570Voce:
    def test_hand_computed(self):
        r = _v(pid="FEE-001", pr=45_000.0, on=380_000.0, no=250_000_000.0)
        assert r["id"] == "FEE-001"
        assert r["categoria"] == "BROKERAGE"
        assert r["proventi"] == pytest.approx(45_000.0)
        assert r["oneri"] == pytest.approx(380_000.0)
        assert r["nozionale"] == pytest.approx(250_000_000.0)
        assert r["margine"] == pytest.approx(-335_000.0)
        assert r["segno"] == "NEGATIVO"
        assert r["intensita_pct"] == pytest.approx(0.152)

    def test_segno_positivo(self):
        r = _v(pr=250_000.0, on=60_000.0)
        assert r["margine"] == pytest.approx(190_000.0)
        assert r["segno"] == "POSITIVO"

    def test_segno_neutro(self):
        r = _v(pr=10_000.0, on=10_000.0)
        assert r["margine"] == pytest.approx(0.0)
        assert r["segno"] == "NEUTRO"

    def test_intensita_none_senza_nozionale(self):
        r = _v(pr=250_000.0, on=60_000.0, no=0.0)
        assert r["intensita_pct"] is None
        assert r["nozionale"] == pytest.approx(0.0)

    def test_input_ko(self):
        with pytest.raises(ValueError):
            _v(cat="XYZ")
        with pytest.raises(ValueError):
            _v(pid="")
        with pytest.raises(ValueError):
            _v(descrizione="   ")
        with pytest.raises(ValueError):
            _v(pr=math.nan)


class TestW570Demo:
    def test_demo_shape(self):
        d = _F["mh570_demo"]()
        assert len(d) == 3
        assert all(set(r) >= {"proventi", "oneri", "nozionale", "margine",
                              "segno", "intensita_pct", "categoria"}
                   for r in d)

    def test_demo_verdetto(self):
        r = _F["mh570_riepilogo"](_F["mh570_demo"]())
        assert r["verdetto"] == "MARGINE_NEGATIVO"
        assert r["n_anomalie"] == 0
        assert r["margine_netto"] == pytest.approx(-265_000.0)
        # 45k + 0 + 250k proventi; 380k + 120k + 60k oneri
        assert r["proventi_totali"] == pytest.approx(295_000.0)
        assert r["oneri_totali"] == pytest.approx(560_000.0)

    def test_demo_intensita_media(self):
        r = _F["mh570_riepilogo"](_F["mh570_demo"]())
        # 560000 / 430000000 * 100 = 0,1302...% < soglia 2%
        assert r["intensita_media_pct"] == pytest.approx(0.130232, rel=1e-4)
        assert r["nozionale_totale"] == pytest.approx(430_000_000.0)


class TestW570Riepilogo:
    def test_nessuna_commissione(self):
        r = _F["mh570_riepilogo"]([_v(pr=0.0, on=0.0, no=0.0)])
        # la voce nulla e' un'anomalia, ma NESSUNA_* ha la precedenza
        # (convenzione tab566/567/568/569)
        assert r["verdetto"] == "NESSUNA_COMMISIONE"

    def test_id_duplicato(self):
        r = _F["mh570_riepilogo"]([_v(pid="FEE-1", pr=10.0),
                                   _v(pid="fee-1", pr=10.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1
        assert any("duplicato" in a.lower()
                   for o in r["analizzate"] for a in o["anomalie"])

    def test_proventi_negativi_anomalia(self):
        r = _F["mh570_riepilogo"]([_v(pr=-5_000.0, on=1_000.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1

    def test_oneri_negativi_anomalia(self):
        r = _F["mh570_riepilogo"]([_v(pr=50_000.0, on=-1_000.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1

    def test_voce_nulla_anomalia(self):
        r = _F["mh570_riepilogo"]([_v(pid="FEE-1", pr=0.0, on=0.0, no=0.0),
                                   _v(pid="FEE-2", pr=100_000.0,
                                      on=10_000.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1

    def test_nozionale_negativo_anomalia(self):
        r = _F["mh570_riepilogo"]([_v(pr=50_000.0, on=10_000.0, no=-1.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1

    def test_intensita_elevata_boundary(self):
        # oneri/nozionale = 2,0% == soglia -> INTENSITA_ELEVATA (>=)
        r = _F["mh570_riepilogo"]([_v(pr=100_000.0, on=200_000.0,
                                      no=10_000_000.0)],
                                  soglia_intensita_pct=2.0)
        assert r["intensita_media_pct"] == pytest.approx(2.0)
        assert r["verdetto"] == "INTENSITA_ELEVATA"

    def test_intensita_sotto_soglia_margine_positivo(self):
        r = _F["mh570_riepilogo"]([_v(pr=300_000.0, on=100_000.0,
                                      no=50_000_000.0)],
                                  soglia_intensita_pct=2.0)
        assert r["intensita_media_pct"] == pytest.approx(0.2)
        assert r["verdetto"] == "COMMISSIONI_SOTTO_CONTROLLO"

    def test_senza_nozionale_margine_positivo(self):
        r = _F["mh570_riepilogo"]([_v(pr=250_000.0, on=60_000.0, no=0.0)])
        assert r["intensita_media_pct"] is None
        assert r["verdetto"] == "COMMISSIONI_SOTTO_CONTROLLO"

    def test_voci_vuote_ko(self):
        with pytest.raises(ValueError):
            _F["mh570_riepilogo"]([])

    def test_soglia_ko(self):
        for bad in (0.0, -100.0):
            with pytest.raises(ValueError):
                _F["mh570_riepilogo"](_F["mh570_demo"](),
                                      soglia_intensita_pct=bad)


class TestW570Registry:
    def test_titolo_presente(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        assert f'"{TITLE570}"' in src

    def test_conteggio_tab(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        m = re.search(r"= st\.tabs\(\[(.*?)\]\)", src, re.S)
        titles = re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))
        assert len(titles) == 913
        assert TITLE570 in titles

    def test_chain_tab_var(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        assert ", tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
        assert "with tab570:" in src

    def test_chiavi_univoche(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        keys = set(re.findall(r"st570_[a-z0-9_]+", src))
        assert len(keys) >= 11, keys
