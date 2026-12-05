"""Test tab562 'DVA: debit valuation adjustment del portafoglio': registry + funzioni pure."""

import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh562_num", "mh562_str", "mh562_ge0", "mh562_bps",
           "mh562_csa", "mh562_netting", "mh562_demo",
           "mh562_riepilogo")

TITLE562 = ("\U0001F4B3\U0001F4CA DVA: debit valuation adjustment "
            "del portafoglio")


def _e6(*vals):
    vals = list(vals) + [0.0] * (6 - len(vals))
    return tuple(vals[:6])


def _v(nid="D-1", cp="CP", ene=None, sp=100.0, ta=0.0, csa="CSA_NO"):
    return _F["mh562_netting"](
        nid, cp, _e6(*(ene or (1000000.0,))), sp, ta, csa)


class TestW562Validatori:
    def test_num_ok(self):
        assert _F["mh562_num"](2, "x") == 2.0
        assert _F["mh562_num"](0, "x") == 0.0

    def test_num_ko(self):
        for bad in (True, "1", None, math.nan, math.inf, -0.01):
            with pytest.raises(ValueError):
                _F["mh562_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh562_str"]("  abc  ", "x") == "abc"

    def test_str_ko(self):
        for bad in (None, 1, "", "   "):
            with pytest.raises(ValueError):
                _F["mh562_str"](bad, "x")

    def test_bps_ok(self):
        assert _F["mh562_bps"](10000.0) == 10000.0

    def test_bps_ko(self):
        for bad in (10000.01, -1.0, "x"):
            with pytest.raises(ValueError):
                _F["mh562_bps"](bad)

    def test_csa_ok(self):
        assert _F["mh562_csa"]("csa_si") == "CSA_SI"
        assert _F["mh562_csa"]("CSA_NO") == "CSA_NO"

    def test_csa_ko(self):
        for bad in ("SI", "", None, 1):
            with pytest.raises(ValueError):
                _F["mh562_csa"](bad)


class TestW562Netting:
    def test_voce_semplice(self):
        # 1M su fascia 0-3M, spread 100bps=1%, r=0:
        # DVA = 1e6 * 0.01 * 0.25 * 1.0 = 2500
        v = _v()
        assert v["ene_totale"] == 1000000.0
        assert v["dva_lordo"] == pytest.approx(2500.0)
        assert v["dva"] == pytest.approx(2500.0)
        assert v["csa"] == "CSA_NO"

    def test_csa_dimezza(self):
        v = _v(csa="CSA_SI")
        assert v["dva_lordo"] == pytest.approx(2500.0)
        assert v["dva"] == pytest.approx(1250.0)

    def test_sconto_riduce(self):
        v0 = _v(ta=0.0)
        v5 = _v(ta=5.0)
        assert v5["dva"] < v0["dva"]
        assert v5["dva"] == pytest.approx(
            2500.0 * 1.05 ** -0.125)

    def test_ene_sei_fasce(self):
        with pytest.raises(ValueError):
            _F["mh562_netting"]("D-9", "CP", (1.0, 2.0, 3.0),
                                100.0, 0.0, "CSA_NO")

    def test_ene_negativa(self):
        with pytest.raises(ValueError):
            _v(ene=(-1.0, 0.0, 0.0, 0.0, 0.0, 0.0))

    def test_spread_max(self):
        with pytest.raises(ValueError):
            _v(sp=10001.0)


class TestW562Riepilogo:
    def test_demo(self):
        d = _F["mh562_demo"]()
        assert len(d) == 3
        r = _F["mh562_riepilogo"](d)
        assert r["n_netting"] == 3
        assert r["n_anomalie"] == 0
        assert r["ene_totale"] == pytest.approx(40000000.0)
        assert [round(x["dva_lordo"], 2) for x in d] == [
            pytest.approx(104701.67, abs=0.01),
            pytest.approx(112561.28, abs=0.01),
            pytest.approx(16305.57, abs=0.01)]
        # DVA-002 ha CSA_SI -> dimezzato
        assert d[1]["dva"] == pytest.approx(d[1]["dva_lordo"] / 2.0)
        assert r["verdetto"] == "DVA_CONTENUTO"
        assert r["dva_su_ene"] == pytest.approx(
            r["dva_totale"] / 40000000.0)
        assert r["dva_su_ene"] < 0.02

    def test_demo_deterministica(self):
        assert _F["mh562_demo"]() == _F["mh562_demo"]()

    def test_significativo(self):
        # spread 10000bps=100% su 1M fascia 0-3M, r=0 -> DVA 250k, ratio 25%
        r = _F["mh562_riepilogo"]([_v(sp=10000.0)])
        assert r["verdetto"] == "DVA_SIGNIFICATIVO"
        assert r["dva_su_ene"] == pytest.approx(0.25)

    def test_id_duplicato(self):
        r = _F["mh562_riepilogo"]([_v("DUP"), _v("dup")])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("duplicato" in a.lower()
                   for a in r["analizzati"][1]["anomalie"])

    def test_ene_nulla(self):
        r = _F["mh562_riepilogo"]([_v(ene=(0.0,) * 6), _v("D-2")])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("nullo" in a.lower() or "nulla" in a.lower()
                   for a in r["analizzati"][0]["anomalie"])

    def test_spread_nullo(self):
        r = _F["mh562_riepilogo"]([_v(sp=0.0)])
        assert r["verdetto"] == "ANOMALIE_DA_VERIFICARE"
        assert any("spread" in a.lower()
                   for a in r["analizzati"][0]["anomalie"])

    def test_nessuna_esposizione(self):
        r = _F["mh562_riepilogo"]([_v(ene=(0.0,) * 6, sp=0.0)])
        assert r["verdetto"] == "NESSUNA_ESPOSIZIONE"
        assert r["dva_totale"] == 0.0

    def test_lista_vuota(self):
        with pytest.raises(ValueError):
            _F["mh562_riepilogo"]([])


class TestW562Registry:
    def _src(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def test_titolo_562_presente(self):
        assert self._src().count(TITLE562) == 3

    def test_counts_562(self):
        src = self._src()
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        assert "\n" not in line
        titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
        dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
        withs = re.findall(r"    with (tab\d+):", src)
        assert len(titoli) == len(dvars) == len(withs) == 913
        assert TITLE562 in titoli
        assert "tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src

    def test_chiavi_562_univoche(self):
        src = self._src()
        righe = [ln for ln in src.split("\n")
                 if "key=" in ln and "st562_" in ln]
        basi = []
        for ln in righe:
            basi.append(re.search(r"st562_[a-z]+\d*", ln).group(0))
        assert len(basi) == len(set(basi))
        assert len(basi) >= 10
