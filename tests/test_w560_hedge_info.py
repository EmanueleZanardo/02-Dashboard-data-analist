"""Test tab560 'Informativa sull'hedge accounting (IFRS 7.24A-24F)': registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh560_num", "mh560_str", "mh560_ge0", "mh560_tipo",
           "mh560_rischio", "mh560_relazione", "mh560_demo",
           "mh560_riepilogo")

TITLE560 = "\U0001F9FE\U0001F4DD Informativa sull'hedge accounting (IFRS 7.24A-24F)"


def _r(rid="H-1", tp="CASH_FLOW", rs="GAS", st="Swap",
       no=1000000.0, vc=0.0, df=1000.0, di=-900.0, oc=0.0, rp=0.0):
    return _F["mh560_relazione"](rid, tp, rs, st, no, vc, df, di, oc, rp)


class TestW560Validatori:
    def test_num_ok(self):
        assert _F["mh560_num"](2, "x") == 2.0
        assert _F["mh560_num"](-3.5, "x") == -3.5

    def test_num_ko(self):
        for bad in (True, "1", None, math.nan, math.inf):
            with pytest.raises(ValueError):
                _F["mh560_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh560_str"]("  abc  ", "x") == "abc"

    def test_str_ko(self):
        for bad in (None, 1, "", "   "):
            with pytest.raises(ValueError):
                _F["mh560_str"](bad, "x")

    def test_ge0_ok_ko(self):
        assert _F["mh560_ge0"](0, "x") == 0.0
        with pytest.raises(ValueError):
            _F["mh560_ge0"](-0.01, "x")

    def test_tipo_ok(self):
        assert _F["mh560_tipo"]("cash_flow") == "CASH_FLOW"
        assert _F["mh560_tipo"]("FAIR_VALUE") == "FAIR_VALUE"
        assert _F["mh560_tipo"]("net_investment") == "NET_INVESTMENT"

    def test_tipo_ko(self):
        for bad in (None, "", "HEDGE"):
            with pytest.raises(ValueError):
                _F["mh560_tipo"](bad)

    def test_rischio_ok_ko(self):
        assert _F["mh560_rischio"]("power") == "POWER"
        with pytest.raises(ValueError):
            _F["mh560_rischio"]("OIL")


class TestW560Relazione:
    def test_ok_hr001(self):
        r = _F["mh560_relazione"](
            "HR-001", "CASH_FLOW", "GAS", "Swap TTF Cal-27",
            42000000.0, 3200000.0, 1850000.0, -1790000.0,
            1790000.0, 220000.0)
        assert r["inefficacia"] == pytest.approx(60000.0)
        assert r["rapporto_inefficacia"] == pytest.approx(
            60000.0 / 1850000.0)
        assert r["esito"] == "INEFFICACIA_CONTENUTA"
        assert r["nozionale"] == 42000000.0

    def test_significativa(self):
        r = _r(df=1000.0, di=-500.0)
        assert r["inefficacia"] == pytest.approx(500.0)
        assert r["rapporto_inefficacia"] == pytest.approx(0.5)
        assert r["esito"] == "INEFFICACIA_SIGNIFICATIVA"

    def test_nessuna_variazione(self):
        r = _r(df=0.0, di=0.0)
        assert r["inefficacia"] == pytest.approx(0.0)
        assert r["rapporto_inefficacia"] == pytest.approx(0.0)
        assert r["esito"] == "NESSUNA_VARIAZIONE"

    def test_segni_opposti_si_compensano(self):
        r = _r(df=-960000.0, di=900000.0)
        assert r["inefficacia"] == pytest.approx(-60000.0)

    def test_ko(self):
        with pytest.raises(ValueError):
            _r(rid="  ")
        with pytest.raises(ValueError):
            _r(tp="BOH")
        with pytest.raises(ValueError):
            _r(rs="OIL")
        with pytest.raises(ValueError):
            _r(st="")
        with pytest.raises(ValueError):
            _r(no=-1.0)


class TestW560Riepilogo:
    def test_demo(self):
        d = _F["mh560_demo"]()
        assert len(d) == 3
        r = _F["mh560_riepilogo"](d)
        assert r["n_relazioni"] == 3
        assert r["n_anomalie"] == 0
        assert r["nozionale_totale"] == pytest.approx(85000000.0)
        assert r["inefficacia_totale"] == pytest.approx(-25000.0)
        assert r["inefficacia_ass_totale"] == pytest.approx(145000.0)
        assert r["quota_inefficacia"] == pytest.approx(
            145000.0 / 85000000.0)
        assert r["verdetto"] == "INFORMATIVA_ADEGUATA"
        assert r["per_tipo"] == {"CASH_FLOW": 2, "FAIR_VALUE": 1,
                                 "NET_INVESTMENT": 0}
        assert len(r["analizzate"]) == 3

    def test_id_duplicato(self):
        r = _F["mh560_riepilogo"]([_r("DUP"), _r("dup")])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["n_anomalie"] == 1
        assert any("duplicato" in a.lower()
                   for a in r["analizzate"][1]["anomalie"])

    def test_nozionale_nullo(self):
        r = _F["mh560_riepilogo"]([_r(no=0.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("nozionale" in a.lower()
                   for a in r["analizzate"][0]["anomalie"])

    def test_variazioni_nulle(self):
        r = _F["mh560_riepilogo"]([_r(df=0.0, di=0.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert r["analizzate"][0]["esito"] == "NESSUNA_VARIAZIONE"

    def test_stesso_segno(self):
        r = _F["mh560_riepilogo"]([_r(df=1000.0, di=500.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("non compensative" in a
                   for a in r["analizzate"][0]["anomalie"])

    def test_inefficacia_significativa(self):
        r = _F["mh560_riepilogo"]([_r(no=1000000.0, df=500000.0,
                                      di=0.0)])
        assert r["quota_inefficacia"] == pytest.approx(0.5)
        assert r["verdetto"] == "INEFFICACIA_SIGNIFICATIVA"

    def test_vuota(self):
        r = _F["mh560_riepilogo"]([])
        assert r["verdetto"] == "NESSUNA_RELAZIONE"
        assert r["n_relazioni"] == 0
        assert r["n_anomalie"] == 0


class TestW560Registry:
    def _src(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def test_titolo_560_presente(self):
        assert self._src().count(TITLE560) == 3

    def test_counts_560(self):
        src = self._src()
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        assert "\n" not in line
        titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
        dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
        withs = re.findall(r"    with (tab\d+):", src)
        assert len(titoli) == len(dvars) == len(withs) == 913
        assert TITLE560 in titoli
        assert "tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src

    def test_chiavi_560_univoche(self):
        src = self._src()
        righe = [ln for ln in src.split("\n")
                 if "key=" in ln and "st560_" in ln]
        basi = []
        for ln in righe:
            basi.append(re.search(r"st560_[a-z]+\d*", ln).group(0))
        assert len(basi) == len(set(basi))
        assert len(basi) >= 10
