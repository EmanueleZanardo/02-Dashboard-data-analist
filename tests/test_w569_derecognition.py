"""Test tab569 "Utili/perdite da derecognition di attivita' al costo
ammortizzato (IFRS 7.20A)": registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh569_num", "mh569_str", "mh569_categoria", "mh569_motivo",
           "mh569_evento", "mh569_demo", "mh569_riepilogo")

TITLE569 = ("\U0001F4CA\U0001F4C9 Utili/perdite da derecognition di "
            "attivit\xe0 al costo ammortizzato (IFRS 7.20A)")


def _v(pid="DRC-1", descrizione="pos", cat="CREDITI_COMMERCIALI",
       mot="VENDITA_ATTIVA", data="2026-01-31", vc=10_000_000.0,
       co=10_400_000.0):
    return _F["mh569_evento"](pid, descrizione, cat, mot, data, vc, co)


class TestW569Validatori:
    def test_num_ok(self):
        assert _F["mh569_num"](2, "x") == 2.0
        assert _F["mh569_num"](-3.5, "x") == -3.5
        assert _F["mh569_num"](0, "x") == 0.0

    def test_num_ko(self):
        for bad in (True, "1", None, math.nan, math.inf):
            with pytest.raises(ValueError):
                _F["mh569_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh569_str"]("  abc ", "x") == "abc"

    def test_str_ko(self):
        for bad in ("", "   ", None, 5, b"a"):
            with pytest.raises(ValueError):
                _F["mh569_str"](bad, "x")

    def test_categoria_ok(self):
        assert _F["mh569_categoria"]("crediti_ppa", "x") == "CREDITI_PPA"
        assert _F["mh569_categoria"]("TITOLI_DEBITO", "x") == "TITOLI_DEBITO"
        assert _F["mh569_categoria"]("finanziamenti",
                                     "x") == "FINANZIAMENTI"

    def test_categoria_ko(self):
        for bad in ("XYZ", "", None, "DERIVATI"):
            with pytest.raises(ValueError):
                _F["mh569_categoria"](bad, "x")

    def test_motivo_ok(self):
        assert _F["mh569_motivo"]("vendita_attiva",
                                  "x") == "VENDITA_ATTIVA"
        assert _F["mh569_motivo"]("CARTOLARIZZAZIONE",
                                  "x") == "CARTOLARIZZAZIONE"
        assert _F["mh569_motivo"]("altro", "x") == "ALTRO"

    def test_motivo_ko(self):
        for bad in ("FURTO", "", None, 5):
            with pytest.raises(ValueError):
                _F["mh569_motivo"](bad, "x")


class TestW569Evento:
    def test_hand_computed(self):
        r = _v(pid="DRC-001", vc=12_000_000.0, co=12_600_000.0)
        assert r["id"] == "DRC-001"
        assert r["categoria"] == "CREDITI_COMMERCIALI"
        assert r["motivo"] == "VENDITA_ATTIVA"
        assert r["valore_contabile"] == pytest.approx(12_000_000.0)
        assert r["corrispettivo"] == pytest.approx(12_600_000.0)
        assert r["pnl"] == pytest.approx(600_000.0)
        assert r["segno"] == "UTILE"

    def test_segno_perdita(self):
        r = _v(vc=8_000_000.0, co=7_700_000.0)
        assert r["pnl"] == pytest.approx(-300_000.0)
        assert r["segno"] == "PERDITA"

    def test_segno_neutro(self):
        r = _v(vc=5_000_000.0, co=5_000_000.0)
        assert r["pnl"] == pytest.approx(0.0)
        assert r["segno"] == "NEUTRO"

    def test_input_ko(self):
        with pytest.raises(ValueError):
            _v(cat="XYZ")
        with pytest.raises(ValueError):
            _v(mot="REGALO")
        with pytest.raises(ValueError):
            _v(pid="")
        with pytest.raises(ValueError):
            _v(vc=math.nan)
        with pytest.raises(ValueError):
            _v(data="   ")


class TestW569Demo:
    def test_demo_shape(self):
        d = _F["mh569_demo"]()
        assert len(d) == 3
        assert all(set(r) >= {"valore_contabile", "corrispettivo", "pnl",
                              "segno", "motivo"} for r in d)

    def test_demo_verdetto(self):
        r = _F["mh569_riepilogo"](_F["mh569_demo"]())
        assert r["verdetto"] == "IMPATTO_CONTENUTO"
        assert r["n_anomalie"] == 0
        assert r["pnl_netto"] == pytest.approx(350_000.0)
        # +600k - 300k + 50k
        assert r["utili_totali"] == pytest.approx(650_000.0)
        assert r["perdite_totali"] == pytest.approx(-300_000.0)

    def test_demo_vc_totale(self):
        r = _F["mh569_riepilogo"](_F["mh569_demo"]())
        assert r["valore_contabile_totale"] == pytest.approx(25_000_000.0)


class TestW569Riepilogo:
    def test_utile_significativo_soglia_bassa(self):
        rs = [_v(pid="A", vc=10_000_000.0, co=12_000_000.0)]
        r = _F["mh569_riepilogo"](rs, soglia_eur=1_000_000.0)
        assert r["verdetto"] == "UTILE_NETTO_SIGNIFICATIVO"
        assert r["n_anomalie"] == 0

    def test_perdita_significativa(self):
        rs = [_v(pid="A", vc=10_000_000.0, co=8_000_000.0)]
        r = _F["mh569_riepilogo"](rs, soglia_eur=1_000_000.0)
        assert r["verdetto"] == "PERDITA_NETTA_SIGNIFICATIVA"
        assert r["perdite_totali"] == pytest.approx(-2_000_000.0)

    def test_impatto_contenuto(self):
        rs = [_v(pid="A", vc=10_000_000.0, co=10_400_000.0)]
        r = _F["mh569_riepilogo"](rs, soglia_eur=1_000_000.0)
        assert r["verdetto"] == "IMPATTO_CONTENUTO"

    def test_nessuna_derecognition(self):
        r = _F["mh569_riepilogo"]([_v(vc=0.0, co=0.0)])
        assert r["verdetto"] == "NESSUNA_DERECOGNITION"

    def test_anomalia_vc_non_positivo(self):
        # convenzione tab566/567/568: NESSUNA_DERECOGNITION prevale sul
        # solo evento anomalo, quindi serve un evento valido accanto
        r = _F["mh569_riepilogo"]([_v(pid="A"), _v(pid="B", vc=-1.0,
                                            co=5.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("valore contabile" in a.lower()
                   for p in r["analizzati"] for a in p["anomalie"])

    def test_anomalia_corrispettivo_negativo(self):
        r = _F["mh569_riepilogo"]([_v(vc=10.0, co=-5.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("corrispettivo negativo" in a.lower()
                   for p in r["analizzati"] for a in p["anomalie"])

    def test_anomalia_sproporzione(self):
        # perdita del 50% del VC: oltre il 30%
        r = _F["mh569_riepilogo"]([_v(vc=10_000_000.0, co=5_000_000.0)])
        assert any("30%" in a for p in r["analizzati"]
                   for a in p["anomalie"])

    def test_sproporzione_sotto_soglia_ok(self):
        # 10% di scarto: nessuna anomalia di proporzionalita'
        r = _F["mh569_riepilogo"]([_v(vc=10_000_000.0, co=9_000_000.0)])
        assert r["n_anomalie"] == 0

    def test_anomalia_id_duplicato(self):
        r = _F["mh569_riepilogo"]([_v(pid="DRC-X"), _v(pid="drc-x")])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1

    def test_anomalie_prevalgono_su_significativo(self):
        rs = [_v(pid="DRC-X", vc=10_000_000.0, co=20_000_000.0),
              _v(pid="DRC-X", vc=10_000_000.0, co=10_000_000.0)]
        r = _F["mh569_riepilogo"](rs, soglia_eur=1_000_000.0)
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"

    def test_utili_perdite_separati(self):
        rs = [_v(pid="A", vc=10_000_000.0, co=11_000_000.0),
              _v(pid="B", vc=10_000_000.0, co=9_500_000.0)]
        r = _F["mh569_riepilogo"](rs, soglia_eur=1_000_000.0)
        assert r["utili_totali"] == pytest.approx(1_000_000.0)
        assert r["perdite_totali"] == pytest.approx(-500_000.0)
        assert r["pnl_netto"] == pytest.approx(500_000.0)
        assert r["verdetto"] == "IMPATTO_CONTENUTO"

    def test_lista_vuota(self):
        with pytest.raises(ValueError):
            _F["mh569_riepilogo"]([])

    def test_soglia_ko(self):
        for bad in (0.0, -100.0):
            with pytest.raises(ValueError):
                _F["mh569_riepilogo"](_F["mh569_demo"](),
                                      soglia_eur=bad)


class TestW569Registry:
    def test_titolo_presente(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        assert f'"{TITLE569}"' in src

    def test_conteggio_tab(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        m = re.search(r"= st\.tabs\(\[(.*?)\]\)", src, re.S)
        titles = re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))
        assert len(titles) == 913
        assert TITLE569 in titles

    def test_chain_tab_var(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        assert ", tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
        assert "with tab569:" in src

    def test_chiavi_univoche(self):
        src = Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")
        keys = set(re.findall(r"st569_[a-z0-9_]+", src))
        assert len(keys) >= 11, keys
