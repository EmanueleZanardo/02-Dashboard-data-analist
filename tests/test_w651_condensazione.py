"""Test tab651 "🔥 Caldaia a condensazione: il retrofit paga?".

Demo calcolata a mano: caldaia esistente 88 % -> condensazione 97 %,
120.000 Smc/anno, prezzo 0,85 €/Smc, CAPEX 45.000 €, fattore CO2 1,96 kg/Smc,
tasso 6 %, vita 15 anni.
-> gas_nuovo = 120.000 x 88 / 97 = 108.865,97938144329 Smc/anno
-> risp_smc  = 11.134,020618556708 Smc/anno
-> risp_eur  = 11.134,020618556708 x 0,85 = 9.463,9175257732 €/anno
-> co2       = 11.134,020618556708 x 1,96 / 1.000 = 21,82268041237115 t/anno
-> flussi [-45.000, 9.463,9175257732 x 15]; VAN(6 %) = 46.915,9234097549 €
-> TIR 0,19594877113080555; payback anno 5 -> CONVIENTE
"""

import re
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh651_num", "mh651_nneg", "mh651_pos", "mh651_int_pos",
           "mh651_rendimento_pct", "mh651_gas_nuovo_smc",
           "mh651_risparmio_smc", "mh651_risparmio_eur",
           "mh651_co2_evitata_t", "mh651_flussi",
           "mh651_van", "mh651_tir", "mh651_payback", "mh651_verdetto",
           "mh651_demo", "mh651_demo_calcoli")

TITLE651 = "🔥 Caldaia a condensazione: il retrofit paga?"

GAS_NUOVO_DEMO = 108865.97938144329
RISP_SMC_DEMO = 11134.020618556708
RISP_EUR_DEMO = 9463.9175257732
CAPEX_DEMO = 45000.0
CO2_DEMO = 21.82268041237115
VAN_DEMO = 46915.9234097549
TIR_DEMO = 0.19594877113080555


class TestValidatori:
    def test_num_ok(self):
        assert _F["mh651_num"](3, "x") == 3.0

    def test_num_rifiuta_bool_str_nan_inf(self):
        import math
        for bad in (True, "3", math.nan, math.inf, None):
            with pytest.raises(ValueError):
                _F["mh651_num"](bad, "x")

    def test_nneg_pos(self):
        assert _F["mh651_nneg"](0, "x") == 0.0
        with pytest.raises(ValueError):
            _F["mh651_nneg"](-0.1, "x")

    def test_pos_rifiuta_zero(self):
        with pytest.raises(ValueError):
            _F["mh651_pos"](0, "x")
        assert _F["mh651_pos"](0.5, "x") == 0.5

    def test_int_pos(self):
        assert _F["mh651_int_pos"](15.0, "x") == 15
        with pytest.raises(ValueError):
            _F["mh651_int_pos"](15.5, "x")
        with pytest.raises(ValueError):
            _F["mh651_int_pos"](0, "x")

    def test_rendimento_ok_e_limiti(self):
        assert _F["mh651_rendimento_pct"](97.0, "x") == 97.0
        assert _F["mh651_rendimento_pct"](120.0, "x") == 120.0
        for bad in (0.0, -5.0, 120.1, 200.0):
            with pytest.raises(ValueError):
                _F["mh651_rendimento_pct"](bad, "x")


class TestGas:
    def test_gas_nuovo_demo(self):
        g = _F["mh651_gas_nuovo_smc"](120000.0, 88.0, 97.0)
        assert g == pytest.approx(GAS_NUOVO_DEMO)

    def test_gas_nuovo_stesso_rendimento(self):
        assert _F["mh651_gas_nuovo_smc"](1000.0, 90.0, 90.0) == pytest.approx(1000.0)

    def test_risparmio_demo(self):
        assert _F["mh651_risparmio_smc"](120000.0, GAS_NUOVO_DEMO) == pytest.approx(
            RISP_SMC_DEMO)

    def test_risparmio_negativo_se_nuova_peggiore(self):
        assert _F["mh651_risparmio_smc"](1000.0, 1100.0) == pytest.approx(-100.0)

    def test_risparmio_eur_demo(self):
        assert _F["mh651_risparmio_eur"](RISP_SMC_DEMO, 0.85) == pytest.approx(
            RISP_EUR_DEMO)


class TestCo2:
    def test_co2_demo(self):
        assert _F["mh651_co2_evitata_t"](RISP_SMC_DEMO, 1.96) == pytest.approx(
            CO2_DEMO)

    def test_co2_none_se_risparmio_nullo(self):
        assert _F["mh651_co2_evitata_t"](0.0, 1.96) is None
        assert _F["mh651_co2_evitata_t"](-50.0, 1.96) is None


class TestFinanza:
    def test_flussi_forma(self):
        fl = _F["mh651_flussi"](CAPEX_DEMO, RISP_EUR_DEMO, 15)
        assert fl[0] == pytest.approx(-CAPEX_DEMO)
        assert len(fl) == 16
        assert all(f == pytest.approx(RISP_EUR_DEMO) for f in fl[1:])

    def test_van_demo(self):
        fl = _F["mh651_flussi"](CAPEX_DEMO, RISP_EUR_DEMO, 15)
        assert _F["mh651_van"](fl, 6.0) == pytest.approx(VAN_DEMO, abs=1.0)

    def test_tir_demo(self):
        fl = _F["mh651_flussi"](CAPEX_DEMO, RISP_EUR_DEMO, 15)
        tir = _F["mh651_tir"](fl)
        assert tir == pytest.approx(TIR_DEMO, abs=1e-4)
        npv = sum(f / (1.0 + tir) ** t for t, f in enumerate(fl))
        assert npv == pytest.approx(0.0, abs=1e-6)

    def test_tir_none_senza_cambio_segno(self):
        assert _F["mh651_tir"]([1000.0, 100.0, 100.0]) is None
        assert _F["mh651_tir"]([-1000.0, -100.0, -100.0]) is None

    def test_payback_demo(self):
        fl = _F["mh651_flussi"](CAPEX_DEMO, RISP_EUR_DEMO, 15)
        assert _F["mh651_payback"](fl) == 5

    def test_payback_none_mai(self):
        assert _F["mh651_payback"]([-1000.0, 10.0, 10.0]) is None

    def test_verdetto_conviente(self):
        assert _F["mh651_verdetto"](RISP_EUR_DEMO, VAN_DEMO, CAPEX_DEMO,
                                    10.0) == "CONVIENTE"

    def test_verdetto_marginale(self):
        # VAN negativo entro il 10 % del CAPEX
        assert _F["mh651_verdetto"](1000.0, -3000.0, 45000.0,
                                    10.0) == "MARGINALE"

    def test_verdetto_non_conviente(self):
        assert _F["mh651_verdetto"](1000.0, -6000.0, 45000.0,
                                    10.0) == "NON_CONVIENTE"

    def test_verdetto_non_calcolabile(self):
        assert _F["mh651_verdetto"](0.0, 100.0, CAPEX_DEMO,
                                    10.0) == "NON_CALCOLABILE"
        assert _F["mh651_verdetto"](-50.0, None, CAPEX_DEMO,
                                    10.0) == "NON_CALCOLABILE"


class TestDemo:
    def test_demo_calcoli(self):
        c = _F["mh651_demo_calcoli"]()
        assert c["gas_nuovo_smc"] == pytest.approx(GAS_NUOVO_DEMO)
        assert c["risp_smc"] == pytest.approx(RISP_SMC_DEMO)
        assert c["risp_eur"] == pytest.approx(RISP_EUR_DEMO)
        assert c["capex"] == pytest.approx(CAPEX_DEMO)
        assert c["co2_t"] == pytest.approx(CO2_DEMO)
        assert c["van"] == pytest.approx(VAN_DEMO, abs=1.0)
        assert c["tir"] == pytest.approx(TIR_DEMO, abs=1e-4)
        assert c["payback"] == 5
        assert c["verdetto"] == "CONVIENTE"


class TestUI:
    def _app(self):
        return Path(__file__).resolve().parent.parent.joinpath(
            "app.py").read_text(encoding="utf-8")

    def test_label_presente(self):
        assert TITLE651 in self._app()

    def test_helpers_presenti(self):
        assert "# W651 (23/10/2026) - tab651" in self._app()

    def test_chain_bumpata(self):
        assert ", tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in self._app()

    def test_tab_count_651(self):
        src = self._app()
        line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
        titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
        assert len(titoli) == 913
        assert TITLE651 in titoli
        dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
        assert "tab651" in dvars
        withs = re.findall(r"    with (tab\d+):", src)
        assert "tab651" in withs

    def test_chiavi_st_univoche(self):
        keys = re.findall(r'key="(st651_[a-z0-9]+)"', self._app())
        assert len(keys) >= 10
        assert len(set(keys)) == len(keys)
        # nessuna collisione con le chiavi del ciclo precedente
        assert not any(k.startswith("st650_") for k in keys)

    def test_csv_filename(self):
        assert "caldaia_condensazione.csv" in self._app()

    def test_nessun_segreto_nella_sezione(self):
        src = self._app()
        sez = src.split("# W651 (23/10/2026)")[1].split("# W650 (23/10/2026)")[0]
        assert not re.search(r'(?i)(api_key|secret|password)\s*=\s*["\']',
                             sez)
