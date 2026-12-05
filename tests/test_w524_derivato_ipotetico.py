"""Test tab524 '🧪📐 Derivato ipotetico (IFRS 9 B6.5.5)': registry + funzioni pure."""

import re
from pathlib import Path

import pytest

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh524_num", "mh524_str", "mh524_periodo", "mh524_misura",
           "mh524_riepilogo")

TITLE524 = "🧪📐 Derivato ipotetico (IFRS 9 B6.5.5)"
TITLE523 = "🔀📊 Tipo di copertura (IFRS 9 6.5.2)"


def _p(pid="DER-IPO-2026-Q3", qta=10000.0, dp=2.50, dreal=-20000.0,
       tipo="cash_flow", d="Acquisto forecast gas"):
    return {"id": pid, "qta_item_mwh": qta, "delta_p_item": dp,
            "delta_fv_strumento": dreal, "tipo": tipo, "descrizione": d}


class TestW524Validatori:
    def test_num_ok(self):
        assert _F["mh524_num"](2, "x") == 2.0
        assert _F["mh524_num"](-1.5, "x") == -1.5
        assert _F["mh524_num"](0.0, "x") == 0.0

    def test_num_ko(self):
        for bad in (True, "2", None, float("nan"), float("inf")):
            with pytest.raises(ValueError):
                _F["mh524_num"](bad, "x")

    def test_str_ok(self):
        assert _F["mh524_str"]("  DER-1 ", "x") == "DER-1"

    def test_str_ko(self):
        for bad in (None, "", "   ", 5):
            with pytest.raises(ValueError):
                _F["mh524_str"](bad, "x")


class TestW524Periodo:
    def test_ok(self):
        p = _F["mh524_periodo"](_p())
        assert p["id"] == "DER-IPO-2026-Q3"
        assert p["qta_item_mwh"] == pytest.approx(10000.0)
        assert p["delta_p_item"] == pytest.approx(2.50)
        assert p["delta_fv_strumento"] == pytest.approx(-20000.0)
        assert p["tipo"] == "cash_flow"
        assert p["descrizione"] == "Acquisto forecast gas"
        assert p["delta_fv_item"] == pytest.approx(25000.0)

    def test_default_tipo_desc(self):
        d = _p()
        del d["tipo"]
        del d["descrizione"]
        p = _F["mh524_periodo"](d)
        assert p["tipo"] == "cash_flow"
        assert p["descrizione"] == ""

    def test_qta_ko(self):
        for bad in (0, -100, True, "1000", float("nan")):
            with pytest.raises(ValueError):
                _F["mh524_periodo"](_p(qta=bad))

    def test_dp_dreal_ko(self):
        for bad in (True, "2.5", None, float("inf")):
            with pytest.raises(ValueError):
                _F["mh524_periodo"](_p(dp=bad))
            with pytest.raises(ValueError):
                _F["mh524_periodo"](_p(dreal=bad))

    def test_tipo_ko(self):
        for bad in ("fair", "", None):
            with pytest.raises(ValueError):
                _F["mh524_periodo"](_p(tipo=bad))

    def test_chiave_mancante(self):
        d = _p()
        del d["delta_p_item"]
        with pytest.raises(ValueError):
            _F["mh524_periodo"](d)

    def test_non_dict(self):
        with pytest.raises(ValueError):
            _F["mh524_periodo"](["id"])

    def test_id_vuoto(self):
        with pytest.raises(ValueError):
            _F["mh524_periodo"](_p(pid="  "))

    def test_descrizione_non_str(self):
        with pytest.raises(ValueError):
            _F["mh524_periodo"](_p(d=5))


class TestW524Misura:
    def test_efficace_80_boundary(self):
        # d_item = 25000, d_real = -20000 -> offset 0.80 EFFICACE
        r = _F["mh524_misura"](_p())
        assert r["delta_fv_item"] == pytest.approx(25000.0)
        assert r["delta_fv_ipotetico"] == pytest.approx(-25000.0)
        assert r["offset"] == pytest.approx(0.80)
        assert r["offset_pct"] == pytest.approx(80.0)
        assert r["esito"] == "EFFICACE"
        assert r["motivo"] == ""
        assert r["inefficacia"] == pytest.approx(5000.0)
        assert r["quota_efficace"] == pytest.approx(-25000.0)
        assert r["destinazione"] == "OCI (riserva CFHR)"

    def test_efficace_100(self):
        r = _F["mh524_misura"](_p(pid="A", qta=1000.0, dp=10.0,
                                  dreal=-10000.0))
        assert r["offset"] == pytest.approx(1.0)
        assert r["esito"] == "EFFICACE"
        assert r["inefficacia"] == pytest.approx(0.0)

    def test_efficace_125_boundary(self):
        r = _F["mh524_misura"](_p(pid="A", qta=1000.0, dp=10.0,
                                  dreal=-12500.0))
        assert r["offset"] == pytest.approx(1.25)
        assert r["esito"] == "EFFICACE"

    def test_inefficace_sotto_80(self):
        r = _F["mh524_misura"](_p(pid="B", qta=10000.0, dp=2.50,
                                  dreal=-12500.0))
        assert r["offset"] == pytest.approx(0.50)
        assert r["esito"] == "INEFFICACE"
        assert "sottocopertura" in r["motivo"]
        assert "50.0%" in r["motivo"]
        assert r["inefficacia"] == pytest.approx(12500.0)

    def test_inefficace_sopra_125(self):
        r = _F["mh524_misura"](_p(pid="C", qta=1000.0, dp=10.0,
                                  dreal=-13000.0))
        assert r["offset"] == pytest.approx(1.3)
        assert r["esito"] == "INEFFICACE"
        assert "sovracopertura" in r["motivo"]

    def test_inefficace_segno_opposto(self):
        # strumento si muove COME l'item: peggiora invece di compensare
        r = _F["mh524_misura"](_p(pid="D", qta=1000.0, dp=10.0,
                                  dreal=5000.0))
        assert r["offset"] == pytest.approx(-0.5)
        assert r["esito"] == "INEFFICACE"
        assert r["inefficacia"] == pytest.approx(15000.0)

    def test_fair_value_destinazione(self):
        r = _F["mh524_misura"](_p(tipo="fair_value"))
        assert r["destinazione"] == "P&L (adeguamento carrying amount)"
        assert r["esito"] == "EFFICACE"

    def test_non_misurabile(self):
        r = _F["mh524_misura"](_p(pid="E", qta=1000.0, dp=0.0,
                                  dreal=0.0))
        assert r["esito"] == "NON_MISURABILE"
        assert r["offset"] is None
        assert r["offset_pct"] is None
        assert r["inefficacia"] == pytest.approx(0.0)

    def test_item_fermo_strumento_mosso(self):
        r = _F["mh524_misura"](_p(pid="F", qta=1000.0, dp=0.0,
                                  dreal=-500.0))
        assert r["esito"] == "INEFFICACE"
        assert r["offset"] is None
        assert r["inefficacia"] == pytest.approx(-500.0)
        assert "item fermo" in r["motivo"]

    def test_delta_p_negativo(self):
        # prezzo scende: item perde, lo strumento deve guadagnare
        r = _F["mh524_misura"](_p(pid="G", qta=1000.0, dp=-10.0,
                                  dreal=8000.0))
        assert r["delta_fv_item"] == pytest.approx(-10000.0)
        assert r["offset"] == pytest.approx(0.80)
        assert r["esito"] == "EFFICACE"
        assert r["inefficacia"] == pytest.approx(-2000.0)

    def test_degeneri(self):
        with pytest.raises(ValueError):
            _F["mh524_misura"]("non un dict")
        with pytest.raises(ValueError):
            _F["mh524_misura"]({"id": "X"})


class TestW524Riepilogo:
    def test_misto(self):
        a = _F["mh524_riepilogo"](
            [_p(), _p(pid="DER-IPO-2026-Q4", dreal=-12500.0,
                      d="Swap sottodimensionato")])
        t = a["totali"]
        assert t["n_periodi"] == 2
        assert t["n_efficaci"] == 1
        assert t["n_inefficaci"] == 1
        assert t["n_non_misurabili"] == 0
        assert t["inefficacia_totale"] == pytest.approx(17500.0)
        assert t["inefficacia_media"] == pytest.approx(8750.0)
        assert t["quota_efficace_totale"] == pytest.approx(-50000.0)
        assert t["offset_medio"] == pytest.approx(0.65)
        assert t["verdetto_complessivo"] == "MISTO"

    def test_sempre_efficace(self):
        a = _F["mh524_riepilogo"](
            [_p(), _p(pid="H2", qta=1000.0, dp=10.0, dreal=-10000.0)])
        assert a["totali"]["verdetto_complessivo"] == "SEMPRE_EFFICACE"
        assert a["totali"]["n_efficaci"] == 2
        assert a["totali"]["inefficacia_totale"] == pytest.approx(5000.0)

    def test_mai_efficace(self):
        a = _F["mh524_riepilogo"](
            [_p(pid="I1", qta=1000.0, dp=10.0, dreal=-5000.0),
             _p(pid="I2", qta=1000.0, dp=0.0, dreal=0.0)])
        t = a["totali"]
        assert t["verdetto_complessivo"] == "MAI_EFFICACE"
        assert t["n_efficaci"] == 0
        assert t["n_non_misurabili"] == 1
        # offset medio solo sul periodo misurabile
        assert t["offset_medio"] == pytest.approx(0.5)

    def test_wrapper_parita_misura(self):
        a = _F["mh524_riepilogo"]([_p()])
        v = _F["mh524_misura"](_p())
        assert a["righe"][0]["offset"] == pytest.approx(v["offset"])
        assert a["righe"][0]["esito"] == v["esito"]
        assert a["righe"][0]["inefficacia"] == pytest.approx(
            v["inefficacia"])

    def test_degeneri(self):
        with pytest.raises(ValueError):
            _F["mh524_riepilogo"]([])
        with pytest.raises(ValueError):
            _F["mh524_riepilogo"]("non una lista")
        with pytest.raises(ValueError):
            _F["mh524_riepilogo"]([_p(pid="A"), _p(pid="A")])


def test_registry_tab524():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(
        encoding="utf-8")
    line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
    titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
    assert len(titoli) == 913
    assert TITLE524 in titoli
    assert TITLE523 in titoli
    assert src.count(TITLE524) == 3
    assert ", tab524, tab525, tab526, tab527, tab528, tab529, tab530, tab531, tab532, tab533, tab534, tab535, tab536, tab537, tab538, tab539, tab540, tab541, tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
