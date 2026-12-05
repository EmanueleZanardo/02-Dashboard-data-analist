"""Test tab508 '📝 Documentazione della copertura (IFRS 9)': registry + funzioni pure."""

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from appfuncs import load as _load

_F = _load("mh508_num", "mh508_data", "mh508_campo",
           "mh508_doc", "mh508_riepilogo")

TITLE508 = "📝 Documentazione della copertura (IFRS 9)"
TITLE507 = "🔭 Test prospettico di efficacia (scenari forward)"


def _completa(**kw):
    base = dict(relazione_id="HR-2026-001",
                data_designazione="2026-10-10",
                obiettivo_gestione_rischio="Stabilizzare margine Cal-27",
                elemento_coperto="Vendite baseload 50 MW Cal-27",
                strumento_copertura="Future baseload Cal-27 x50",
                natura_rischio="prezzo commodity",
                hedge_ratio=1.0,
                metodo_valutazione_efficacia="scenari forward 80-125%")
    base.update(kw)
    return _F["mh508_doc"](**base)


class TestW508Validatori:
    def test_num_ok(self):
        assert _F["mh508_num"](2, "x") == 2.0

    def test_num_ko(self):
        for bad in (True, "2", None, float("nan"), float("inf")):
            with pytest.raises(ValueError):
                _F["mh508_num"](bad, "x")

    def test_data_ok(self):
        assert str(_F["mh508_data"]("2026-10-10")) == "2026-10-10"
        assert _F["mh508_data"](None) is None
        assert _F["mh508_data"]("") is None

    def test_data_ko(self):
        for bad in ("10/10/2026", "2026-13-01", "2026-02-30", "ieri",
                    "2026-10-10 " * 3):
            with pytest.raises(ValueError):
                _F["mh508_data"](bad)
        with pytest.raises(ValueError):
            _F["mh508_data"]("2099-01-01")  # futura


class TestW508Campo:
    def test_testo_presente(self):
        c = _F["mh508_campo"]("natura_rischio", "prezzo commodity", True)
        assert c["presente"] and c["valore"] == "prezzo commodity"

    def test_testo_mancante(self):
        for v in (None, "", "   "):
            c = _F["mh508_campo"]("obiettivo_gestione_rischio", v, True)
            assert not c["presente"]

    def test_ratio_ok(self):
        c = _F["mh508_campo"]("hedge_ratio", 0.98, True)
        assert c["presente"] and c["valore"] == "0.9800"

    def test_ratio_ko(self):
        with pytest.raises(ValueError):
            _F["mh508_campo"]("hedge_ratio", 0, True)
        with pytest.raises(ValueError):
            _F["mh508_campo"]("hedge_ratio", "x", True)
        c = _F["mh508_campo"]("hedge_ratio", None, True)
        assert not c["presente"]

    def test_scenari_ok(self):
        c = _F["mh508_campo"]("n_scenari_allegati", 6, False)
        assert c["presente"] and c["valore"] == "6"
        c = _F["mh508_campo"]("n_scenari_allegati", None, False)
        assert not c["presente"]

    def test_scenari_ko(self):
        for bad in (-1, 1.5, True, "sei"):
            with pytest.raises(ValueError):
                _F["mh508_campo"]("n_scenari_allegati", bad, False)

    def test_campo_sconosciuto(self):
        with pytest.raises(ValueError):
            _F["mh508_campo"]("foo", "bar", True)


class TestW508Doc:
    def test_completa(self):
        r = _completa(periodicita_rivalutazione="mensile",
                      n_scenari_allegati=6)
        assert r["verdetto"] == "DOCUMENTAZIONE_COMPLETA"
        assert r["punteggio_critici"] == 1.0
        assert r["punteggio_totale"] == 1.0
        assert len(r["campi"]) == 10

    def test_parziale(self):
        r = _completa()
        assert r["verdetto"] == "DOCUMENTAZIONE_PARZIALE"
        assert r["mancanti_critici"] == 0
        assert r["mancanti_opzionali"] == 2
        assert r["punteggio_critici"] == 1.0

    def test_non_designabile(self):
        r = _completa(obiettivo_gestione_rischio="")
        assert r["verdetto"] == "NON_DESIGNABILE"
        assert r["mancanti_critici"] == 1

    def test_non_designabile_data(self):
        r = _completa(data_designazione=None)
        assert r["verdetto"] == "NON_DESIGNABILE"

    def test_demo_ciclo(self):
        r = _F["mh508_riepilogo"](
            "HR-2026-042", "2026-10-10",
            "Stabilizzare il margine sulle vendite baseload Cal-27",
            "Vendite baseload 50 MW Cal-27 zona DE",
            "Future baseload Cal-27 x 50 contratti",
            "Rischio prezzo commodity (power baseload)", 1.0,
            "Scenari forward, banda 80-125% (tab507)",
            periodicita_rivalutazione="Mensile", n_scenari_allegati=6)
        assert r["verdetto"] == "DOCUMENTAZIONE_COMPLETA"

    def test_degenere(self):
        with pytest.raises(ValueError):
            _completa(data_designazione="2099-12-31")
        with pytest.raises(ValueError):
            _completa(hedge_ratio=0)
        with pytest.raises(ValueError):
            _completa(data_designazione="10-10-2026")
        with pytest.raises(ValueError):
            _completa(n_scenari_allegati=-2)


def test_registry_tab508():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(encoding="utf-8")
    line = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
    titoli = re.findall(r'"([^"]+)"', line.split("st.tabs([", 1)[1])
    assert len(titoli) == 913
    assert TITLE508 in titoli
    assert src.count(TITLE508) == 3
    assert ", tab508, tab509, tab510, tab511, tab512, tab513, tab514, tab515, tab516, tab517, tab518, tab519, tab520, tab521, tab522, tab523, tab524, tab525, tab526, tab527, tab528, tab529, tab530, tab531, tab532, tab533, tab534, tab535, tab536, tab537, tab538, tab539, tab540, tab541, tab542, tab543, tab544, tab545, tab546, tab547, tab548, tab549, tab550, tab551, tab552, tab553, tab554, tab555, tab556, tab557, tab558, tab559, tab560, tab561, tab562, tab563, tab564, tab565, tab566, tab567, tab568, tab569, tab570, tab571, tab572, tab573, tab574, tab575, tab576, tab577, tab578, tab579, tab580, tab581, tab582, tab583, tab584, tab585, tab586, tab587, tab588, tab589, tab590, tab591, tab592, tab593, tab594, tab595, tab596, tab597, tab598, tab599, tab600, tab601, tab602, tab603, tab604, tab605, tab606, tab607, tab608, tab609, tab610, tab611, tab612, tab613, tab614, tab615, tab616, tab617, tab618, tab619, tab620, tab621, tab622, tab623, tab624, tab625, tab626, tab627, tab628, tab629, tab630, tab631, tab632, tab633, tab634, tab635, tab636, tab637, tab638, tab639, tab640, tab641, tab642, tab643, tab644, tab645, tab646, tab647, tab648, tab649, tab650, tab651, tab652, tab653, tab654, tab655, tab656, tab657, tab658, tab659, tab660, tab661, tab662, tab663, tab664, tab665, tab666, tab667, tab668, tab669, tab670, tab671, tab672, tab673, tab674, tab675, tab676, tab677, tab678, tab679, tab680, tab681, tab682, tab683, tab684, tab685, tab686, tab687, tab688, tab689, tab690, tab691, tab692, tab693, tab694, tab695, tab696, tab697, tab698, tab699, tab700, tab701, tab702, tab703, tab704, tab705, tab706, tab707, tab708, tab709, tab710, tab711, tab712, tab713, tab714, tab715, tab716, tab717, tab718, tab719, tab720, tab721, tab722, tab723, tab724, tab725, tab726, tab727, tab728, tab729, tab730, tab731, tab732, tab733, tab734, tab735, tab736, tab737, tab738, tab739, tab740, tab741, tab742, tab743, tab744, tab745, tab746, tab747, tab748, tab749, tab750, tab751, tab752, tab753, tab754, tab755, tab756, tab757, tab758, tab759, tab760, tab761, tab762, tab763, tab764, tab765, tab766, tab767, tab768, tab769, tab770, tab771, tab772, tab773, tab774, tab775, tab776, tab777, tab778, tab779, tab780, tab781, tab782, tab783, tab784, tab785, tab786, tab787, tab788, tab789, tab790, tab791, tab792, tab793, tab794, tab795, tab796, tab797, tab798, tab799, tab800, tab801, tab802, tab803, tab804, tab805, tab806, tab807, tab808, tab809, tab810, tab811, tab812, tab813, tab814, tab815, tab816, tab817, tab818, tab819, tab820, tab821, tab822, tab823, tab824, tab825, tab826, tab827, tab828, tab829, tab830, tab831, tab832, tab833, tab834, tab835, tab836, tab837, tab838, tab839, tab840, tab841, tab842, tab843, tab844, tab845, tab846, tab847, tab848, tab849, tab850, tab851, tab852, tab853, tab854, tab855, tab856, tab857, tab858, tab859, tab860, tab861, tab862, tab863, tab864, tab865, tab866, tab867, tab868, tab869, tab870, tab871, tab872, tab873, tab874, tab875, tab876, tab877, tab878, tab879, tab880, tab881, tab882, tab883, tab884, tab885, tab886, tab887, tab888, tab889, tab890, tab891, tab892, tab893, tab894, tab895, tab896, tab897, tab898, tab899, tab900, tab901, tab902, tab903, tab904, tab905, tab906, tab907, tab908, tab909, tab910, tab911, tab912, tab913 = st.tabs([" in src
    assert "    with tab508:" in src
    dvars = re.findall(r"tab\d+", line.split("= st.tabs", 1)[0])
    assert "tab508" in dvars
    withs = re.findall(r"    with (tab\d+):", src)
    assert "tab508" in withs
    assert len(withs) == len(dvars) == 913
    # ordine: tab508 dopo tab507
    _decl508 = [ln for ln in src.split("\n") if "= st.tabs([" in ln][0]
    assert _decl508.index(f'"{TITLE507}"') < _decl508.index(f'"{TITLE508}"')
    assert titoli[dvars.index("tab508")] == TITLE508


def test_chiavi_st508_uniche():
    src = Path(__file__).resolve().parent.parent.joinpath("app.py").read_text(encoding="utf-8")
    keys = re.findall(r'key="(st508_[^"]+)"', src) + re.findall(
        r'key=f"(st508_[^"]+)"', src)
    assert len(keys) == len(set(keys)) > 5
