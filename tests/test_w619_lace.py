"""Test tab619 "📐 LACE: il costo che la rete evita (il vero valore di un impianto)".

Demo calcolata a mano: FV utility-scale 100 MW, CF 14 % ->
energia annua 122.640 MWh; capex 800 eur/kW (80 Meur), opex fisso
15 eur/kW/anno, vita 25 anni, WACC 6 % -> CRF 0,07822671821227395 ->
LCOE 63,25943784231829 eur/MWh. Prezzo medio 85 eur/MWh x value
factor 0,9 = 76,5 di cattura; ELCC 15 % x 100 MW x 60.000 eur/MW/anno
/ 122.640 MWh = 7,338551859099804 eur/MWh di valore capacita' ->
LACE 83,83855185909981; netto +20,579114016781517 -> NETTO_POSITIVO.
"""

import re
from pathlib import Path

import pytest

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh619_num", "mh619_nneg", "mh619_pos", "mh619_frac01",
           "mh619_crf", "mh619_energia_annua", "mh619_lcoe",
           "mh619_prezzo_cattura", "mh619_valore_capacita_mwh",
           "mh619_lace", "mh619_valore_netto", "mh619_verdetto",
           "mh619_sensibilita", "mh619_demo")

TITLE619 = "📐 LACE: il costo che la rete evita (il vero valore di un impianto)"

DEMO = _F["mh619_demo"]()
ENERGIA = 122640.0
CRF_DEMO = 0.07822671821227395
LCOE_DEMO = 63.25943784231829
CATTURA_DEMO = 76.5
VALCAP_DEMO = 7.338551859099804
LACE_DEMO = 83.83855185909981
NETTO_DEMO = 20.579114016781517


class TestW619Validatori:
    def test_num(self):
        assert _F["mh619_num"](3, "x") == 3.0
        for bad in (True, "3", None, float("nan"), float("inf")):
            with pytest.raises(ValueError):
                _F["mh619_num"](bad, "x")

    def test_nneg(self):
        assert _F["mh619_nneg"](0, "x") == 0.0
        with pytest.raises(ValueError):
            _F["mh619_nneg"](-1.0, "x")

    def test_pos(self):
        with pytest.raises(ValueError):
            _F["mh619_pos"](0.0, "x")
        with pytest.raises(ValueError):
            _F["mh619_pos"](-2.0, "x")

    def test_frac01(self):
        assert _F["mh619_frac01"](1.0, "x") == 1.0
        assert _F["mh619_frac01"](0.0, "x") == 0.0
        with pytest.raises(ValueError):
            _F["mh619_frac01"](1.5, "x")


class TestW619Calcoli:
    def test_crf(self):
        assert _F["mh619_crf"](0.0, 10.0) == pytest.approx(0.1)
        assert _F["mh619_crf"](0.06, 25.0) == pytest.approx(CRF_DEMO)
        with pytest.raises(ValueError):
            _F["mh619_crf"](-0.01, 10.0)
        with pytest.raises(ValueError):
            _F["mh619_crf"](0.06, 0.0)

    def test_energia_annua(self):
        assert _F["mh619_energia_annua"](100.0, 0.14) == pytest.approx(ENERGIA)
        assert _F["mh619_energia_annua"](100.0, 0.0) == 0.0
        with pytest.raises(ValueError):
            _F["mh619_energia_annua"](100.0, 1.2)
        with pytest.raises(ValueError):
            _F["mh619_energia_annua"](0.0, 0.14)

    def test_lcoe_demo(self):
        d = DEMO
        lc = _F["mh619_lcoe"](d["potenza_mw"], d["cf"],
                              d["capex_eur_kw"],
                              d["opex_fisso_eur_kw_anno"],
                              d["opex_var_eur_mwh"], d["vita_anni"],
                              d["wacc"])
        assert lc == pytest.approx(LCOE_DEMO)

    def test_lcoe_errori(self):
        d = DEMO

        def lcoe(**kw):
            kw2 = dict(potenza_mw=d["potenza_mw"], cf=d["cf"],
                       capex_eur_kw=d["capex_eur_kw"],
                       opex_fisso_eur_kw_anno=d["opex_fisso_eur_kw_anno"],
                       opex_var_eur_mwh=d["opex_var_eur_mwh"],
                       vita_anni=d["vita_anni"], wacc=d["wacc"])
            kw2.update(kw)
            return _F["mh619_lcoe"](**kw2)

        # CF = 0 -> energia nulla -> errore esplicito
        with pytest.raises(ValueError):
            lcoe(cf=0.0)
        with pytest.raises(ValueError):
            lcoe(capex_eur_kw=-1.0)
        with pytest.raises(ValueError):
            lcoe(wacc=-0.01)
        # capex piu' alto -> LCOE piu' alto
        assert lcoe(capex_eur_kw=1200.0) > lcoe(capex_eur_kw=800.0)
        # CF piu' alto -> LCOE piu' basso
        assert lcoe(cf=0.20) < lcoe(cf=0.14)
        # opex variabile si somma 1:1
        assert lcoe(opex_var_eur_mwh=10.0) == \
            pytest.approx(lcoe() + 10.0)

    def test_prezzo_cattura(self):
        assert _F["mh619_prezzo_cattura"](85.0, 0.9) == CATTURA_DEMO
        assert _F["mh619_prezzo_cattura"](85.0, 0.0) == 0.0
        with pytest.raises(ValueError):
            _F["mh619_prezzo_cattura"](-1.0, 0.9)

    def test_valore_capacita(self):
        vc = _F["mh619_valore_capacita_mwh"](100.0, 0.15, 60000.0, ENERGIA)
        assert vc == pytest.approx(VALCAP_DEMO)
        # ELCC 0 -> nessun valore di capacita'
        assert _F["mh619_valore_capacita_mwh"](100.0, 0.0, 60000.0,
                                              ENERGIA) == 0.0
        # energia nulla -> errore (non divisione per zero)
        with pytest.raises(ValueError):
            _F["mh619_valore_capacita_mwh"](100.0, 0.15, 60000.0, 0.0)
        with pytest.raises(ValueError):
            _F["mh619_valore_capacita_mwh"](100.0, 1.5, 60000.0, ENERGIA)

    def test_lace_e_netto(self):
        la = _F["mh619_lace"](CATTURA_DEMO, VALCAP_DEMO)
        assert la == pytest.approx(LACE_DEMO)
        nt = _F["mh619_valore_netto"](la, LCOE_DEMO)
        assert nt == pytest.approx(NETTO_DEMO)
        assert nt > 0
        with pytest.raises(ValueError):
            _F["mh619_lace"](-1.0, VALCAP_DEMO)


class TestW619Verdetto:
    def test_demo_netto_positivo(self):
        v = _F["mh619_verdetto"](LACE_DEMO, LCOE_DEMO)
        assert v["verdetto"] == "NETTO_POSITIVO"
        assert v["netto"] == pytest.approx(NETTO_DEMO)
        assert "msg" in v and v["msg"]

    def test_distrugge_valore(self):
        v = _F["mh619_verdetto"](60.0, 80.0)
        assert v["verdetto"] == "DISTRUGGE_VALORE"
        assert v["netto"] == pytest.approx(-20.0)

    def test_marginale(self):
        v = _F["mh619_verdetto"](70.0, 72.0)
        assert v["verdetto"] == "MARGINALE"
        # bordi della soglia di materialita' (evita i bordi float)
        assert _F["mh619_verdetto"](75.0, 70.0)["verdetto"] == \
            "NETTO_POSITIVO"
        assert _F["mh619_verdetto"](65.0, 70.0)["verdetto"] == \
            "DISTRUGGE_VALORE"
        # soglia custom
        v2 = _F["mh619_verdetto"](70.0, 72.0, soglia=1.0)
        assert v2["verdetto"] == "DISTRUGGE_VALORE"
        with pytest.raises(ValueError):
            _F["mh619_verdetto"](70.0, 72.0, soglia=0.0)

    def test_verdetto_errori(self):
        with pytest.raises(ValueError):
            _F["mh619_verdetto"](-1.0, LCOE_DEMO)


class TestW619Demo:
    def test_demo_end_to_end(self):
        d = DEMO
        e = _F["mh619_energia_annua"](d["potenza_mw"], d["cf"])
        lc = _F["mh619_lcoe"](d["potenza_mw"], d["cf"],
                              d["capex_eur_kw"],
                              d["opex_fisso_eur_kw_anno"],
                              d["opex_var_eur_mwh"], d["vita_anni"],
                              d["wacc"])
        pc = _F["mh619_prezzo_cattura"](d["prezzo_medio"],
                                       d["value_factor"])
        vc = _F["mh619_valore_capacita_mwh"](d["potenza_mw"], d["elcc"],
                                            d["costo_cap_eur_mw_anno"], e)
        la = _F["mh619_lace"](pc, vc)
        nt = _F["mh619_valore_netto"](la, lc)
        v = _F["mh619_verdetto"](la, lc)
        assert e == pytest.approx(ENERGIA)
        assert lc == pytest.approx(LCOE_DEMO)
        assert pc == CATTURA_DEMO
        assert vc == pytest.approx(VALCAP_DEMO)
        assert la == pytest.approx(LACE_DEMO)
        assert nt == pytest.approx(NETTO_DEMO)
        assert v["verdetto"] == "NETTO_POSITIVO"


class TestW619Sensitivita:
    def _args(self):
        d = DEMO
        return (d["potenza_mw"], d["cf"], d["capex_eur_kw"],
                d["opex_fisso_eur_kw_anno"], d["opex_var_eur_mwh"],
                d["vita_anni"], d["wacc"], d["value_factor"], d["elcc"],
                d["costo_cap_eur_mw_anno"])

    def test_griglia(self):
        rows = _F["mh619_sensibilita"](*self._args(), [85.0])
        assert len(rows) == 1
        r = rows[0]
        assert r["prezzo_medio_eur_mwh"] == 85.0
        assert r["lace"] == pytest.approx(LACE_DEMO)
        assert r["lcoe"] == pytest.approx(LCOE_DEMO)
        assert r["valore_netto"] == pytest.approx(NETTO_DEMO)
        assert r["giudizio"] == "OK"

    def test_giudizio_cambia_col_prezzo(self):
        rows = _F["mh619_sensibilita"](*self._args(), [40.0, 85.0, 140.0])
        # a 40 eur/MWh il LACE crolla sotto il LCOE
        assert rows[0]["giudizio"] == "KO"
        assert rows[0]["lace"] < rows[0]["lcoe"]
        assert rows[1]["giudizio"] == "OK"
        assert rows[2]["giudizio"] == "OK"
        assert rows[2]["lace"] > rows[1]["lace"] > rows[0]["lace"]
        # il LCOE e' piatto: non dipende dal prezzo
        assert rows[0]["lcoe"] == rows[1]["lcoe"] == rows[2]["lcoe"]

    def test_lista_vuota(self):
        with pytest.raises(ValueError):
            _F["mh619_sensibilita"](*self._args(), [])


class TestW619Registry:
    def _src(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def _ui(self):
        return self._src().split("with tab619:")[1].split("# Footer")[0]

    def test_tab_count(self):
        m = re.search(r"= st\.tabs\(\[(.*?)\]\)", self._src(), re.S)
        titles = re.findall(r'"([^"]+)"', m.group(1))
        assert len(titles) == 913
        assert TITLE619 in titles
        assert TITLE619 in titles

    def test_chain(self):
        assert ", tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in self._src()
        assert "with tab619:" in self._src()

    def test_keys(self):
        keys = set(re.findall(r"st619_[a-z0-9_]+", self._ui()))
        attese = {"st619_pot", "st619_cf", "st619_ck", "st619_of",
                  "st619_ov", "st619_vita", "st619_wacc", "st619_pm",
                  "st619_vf", "st619_elcc", "st619_cc", "st619_tab",
                  "st619_graf", "st619_go", "st619_fig", "st619_csv"}
        assert keys == attese, f"chiavi extra/mancanti: {keys ^ attese}"
        # unicita' globale nel file
        tutte = re.findall(r"st619_[a-z0-9_]+", self._src())
        assert len(tutte) == len(set(tutte))

    def test_no_secrets(self):
        sec = self._src().split('# W619 (21/10/2026)')[1]
        sec = sec.split('# W618 (21/10/2026)')[0]
        for w in ("api_key", "apikey", "password", "passwd", "secret",
                  "token"):
            assert w not in sec.lower(), f"sospetto segreto: {w}"
