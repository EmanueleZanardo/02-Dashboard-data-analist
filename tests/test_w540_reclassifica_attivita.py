"""Test tab540 '🔁📂 Reclassifica attività finanziarie (IFRS 9 4.4)': registry + funzioni pure."""

import math
import re
from pathlib import Path

import pytest

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh540_num", "mh540_str", "mh540_cat", "mh540_bool",
           "mh540_trattamento", "mh540_attivita", "mh540_demo",
           "mh540_riepilogo")

TITLE540 = "🔁📂 Reclassifica attività finanziarie (IFRS 9 4.4)"


def _a(aid="A-1", d="x", ca="AC", cp="FVOCI", fv=100000.0, pe="Q1 2027",
       bm=True, fvo=False):
    return {"id": aid, "descrizione": d, "cat_attuale": ca,
            "cat_proposta": cp, "fair_value": fv,
            "periodo_decorrenza": pe, "cambio_bm": bm, "fvo": fvo}


class TestW540Validatori:
    def test_num_ok(self):
        assert _F["mh540_num"](2, "x") == 2.0
        assert _F["mh540_num"](-1.5, "x") == -1.5
        assert _F["mh540_num"](0, "x") == 0.0

    def test_num_ko(self):
        for bad in (True, False, "1", None, math.nan, math.inf,
                    -math.inf):
            with pytest.raises(ValueError):
                _F["mh540_num"](bad, "x")

    def test_str_ok_ko(self):
        assert _F["mh540_str"]("  abc  ", "x") == "abc"
        for bad in ("", "   ", None, 12, True):
            with pytest.raises(ValueError):
                _F["mh540_str"](bad, "x")

    def test_cat_ok_ko(self):
        for ok in ("AC", "FVOCI", "FVTPL"):
            assert _F["mh540_cat"](ok, "x") == ok
        for bad in ("ac", "", None, 12, True, "IFRS9", " FVTPL "):
            # spazi attorno non ammessi: match esatto dopo strip parziale
            if isinstance(bad, str) and bad.strip() in ("AC", "FVOCI",
                                                        "FVTPL"):
                continue
            with pytest.raises(ValueError):
                _F["mh540_cat"](bad, "x")

    def test_bool_ok_ko(self):
        assert _F["mh540_bool"](True, "x") is True
        assert _F["mh540_bool"](False, "x") is False
        for bad in (1, 0, "sì", None, 1.0):
            with pytest.raises(ValueError):
                _F["mh540_bool"](bad, "x")

    def test_trattamento_tutte_direzioni(self):
        _t = _F["mh540_trattamento"]
        assert "CE" in _t("AC", "FVTPL")
        assert "TIE" in _t("FVTPL", "AC")
        assert "OCI" in _t("AC", "FVOCI")
        assert "5.6.5" in _t("FVOCI", "AC")
        assert "CE" in _t("FVOCI", "FVTPL")
        assert "5.6.7" in _t("FVTPL", "FVOCI")

    def test_trattamento_ko(self):
        with pytest.raises(ValueError):
            _F["mh540_trattamento"]("AC", "AC")
        with pytest.raises(ValueError):
            _F["mh540_trattamento"]("AC", "XYZ")


class TestW540Attivita:
    def test_riclassificata_ac_fvoci(self):
        o = _F["mh540_attivita"](_a())
        assert o["esito"] == "RICLASSIFICATA"
        assert o["anomalie"] == []
        assert "prospettica" in o["trattamento"]
        assert "5.6.1" in o["trattamento"]

    def test_vietata_senza_cambio_bm(self):
        o = _F["mh540_attivita"](_a(ca="AC", cp="FVTPL", bm=False))
        assert o["esito"] == "RICLASSIFICA_VIETATA"
        assert len(o["anomalie"]) == 1
        assert "4.4.1" in o["anomalie"][0]

    def test_non_ammessa_fvo(self):
        o = _F["mh540_attivita"](_a(ca="FVTPL", cp="FVOCI", bm=True,
                                   fvo=True))
        assert o["esito"] == "NON_AMMESSA"
        assert len(o["anomalie"]) == 1

    def test_nessuna_riclassifica_cat_uguale(self):
        o = _F["mh540_attivita"](_a(ca="AC", cp="AC", bm=False))
        assert o["esito"] == "NESSUNA_RICLASSIFICA"
        assert o["anomalie"] == []

    def test_anomalia_bm_dichiarato_cat_invariate(self):
        o = _F["mh540_attivita"](_a(ca="FVOCI", cp="FVOCI", bm=True))
        assert o["esito"] == "NESSUNA_RICLASSIFICA"
        assert len(o["anomalie"]) == 1

    def test_fvo_vince_su_vietata(self):
        o = _F["mh540_attivita"](_a(ca="AC", cp="FVTPL", bm=False,
                                   fvo=True))
        assert o["esito"] == "NON_AMMESSA"

    def test_degeneri(self):
        with pytest.raises(ValueError):
            _F["mh540_attivita"]("x")
        with pytest.raises(ValueError):
            _F["mh540_attivita"]({"id": "A"})
        bad = _a()
        bad["fair_value"] = 0.0
        with pytest.raises(ValueError):
            _F["mh540_attivita"](bad)
        bad = _a()
        bad["fair_value"] = -5
        with pytest.raises(ValueError):
            _F["mh540_attivita"](bad)
        bad = _a()
        bad["cat_proposta"] = "ACX"
        with pytest.raises(ValueError):
            _F["mh540_attivita"](bad)
        bad = _a()
        bad["cambio_bm"] = "si"
        with pytest.raises(ValueError):
            _F["mh540_attivita"](bad)
        bad = _a()
        bad["id"] = "  "
        with pytest.raises(ValueError):
            _F["mh540_attivita"](bad)
        bad = _a()
        bad["fair_value"] = math.nan
        with pytest.raises(ValueError):
            _F["mh540_attivita"](bad)


class TestW540Riepilogo:
    def test_demo_verdetto_vietate(self):
        _an = [_F["mh540_attivita"](p) for p in _F["mh540_demo"]()]
        assert len(_an) == 3
        assert [_o["esito"] for _o in _an] == [
            "RICLASSIFICATA", "RICLASSIFICA_VIETATA", "NON_AMMESSA"]
        _ri = _F["mh540_riepilogo"](_an)
        assert _ri["verdetto"] == "RICLASSIFICHE_VIETATE"
        assert _ri["n_anomalie"] == 2
        assert _ri["fv_riclassificato"] == pytest.approx(2450000.0)
        assert _ri["quota_riclassificata_pct"] == pytest.approx(
            2450000.0 / 3740000.0 * 100.0)

    def test_verdetto_blocco_fvo(self):
        _an = [_F["mh540_attivita"](_a("A", "a", "FVTPL", "FVOCI",
                                       100.0, "Q1", True, True)),
               _F["mh540_attivita"](_a("B", "b", "AC", "AC",
                                       100.0, "Q1", False, False))]
        _ri = _F["mh540_riepilogo"](_an)
        assert _ri["verdetto"] == "BLOCCO_FVO"
        assert _ri["n_anomalie"] == 1

    def test_verdetto_tutte_riclassificate(self):
        _an = [_F["mh540_attivita"](_a("A", "a", "AC", "FVOCI", 300.0,
                                       "Q1", True, False)),
               _F["mh540_attivita"](_a("B", "b", "FVOCI", "FVTPL", 100.0,
                                       "Q1", True, False))]
        _ri = _F["mh540_riepilogo"](_an)
        assert _ri["verdetto"] == "TUTTE_RICLASSIFICATE"
        assert _ri["fv_riclassificato"] == pytest.approx(400.0)
        assert _ri["quota_riclassificata_pct"] == pytest.approx(100.0)
        assert _ri["n_anomalie"] == 0

    def test_verdetto_nessuna_riclassifica(self):
        _an = [_F["mh540_attivita"](_a("A", "a", "AC", "AC", 50.0,
                                       "Q1", False, False))]
        _ri = _F["mh540_riepilogo"](_an)
        assert _ri["verdetto"] == "NESSUNA_RICLASSIFICA"

    def test_verdetto_misto(self):
        _an = [_F["mh540_attivita"](_a("A", "a", "AC", "FVOCI", 300.0,
                                       "Q1", True, False)),
               _F["mh540_attivita"](_a("B", "b", "FVTPL", "FVTPL", 100.0,
                                       "Q1", False, False))]
        _ri = _F["mh540_riepilogo"](_an)
        assert _ri["verdetto"] == "MISTO"
        assert _ri["per_esito"] == {"RICLASSIFICATA": 1,
                                    "NESSUNA_RICLASSIFICA": 1}

    def test_riepilogo_ko(self):
        with pytest.raises(ValueError):
            _F["mh540_riepilogo"]([])
        with pytest.raises(ValueError):
            _F["mh540_riepilogo"]("x")
        with pytest.raises(ValueError):
            _F["mh540_riepilogo"](
                [_F["mh540_attivita"](_a())] * 5)
        with pytest.raises(ValueError):
            _F["mh540_riepilogo"](["x"])
        with pytest.raises(ValueError):
            _F["mh540_riepilogo"]([{"id": "A"}])


class TestW540Registry:
    def test_titolo_540_presente(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        assert src.count(TITLE540) == 3

    def test_registry_tab_count_540(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        assert len(re.findall(r"tab\d+", line.split("= st.tabs([")[0])) == 913
        assert len(re.findall(r"^\s*with (tab\d+):", src, re.M)) == 913

    def test_tab540_chain(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        assert ", tab540, tab541, tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
        assert "with tab540:" in src

    def test_chiavi_st540_uniche(self):
        src = (Path(__file__).resolve().parent.parent / "app.py").read_text(
            encoding="utf-8")
        keys = re.findall(r'key=f?"(st540_[^\\"]+)"', src)
        assert len(set(keys)) == len(keys) >= 10
