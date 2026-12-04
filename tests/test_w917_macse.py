"""Test nuova scheda MACSE: lo
stoccaggio a contratto
quindicennale paga?
Repo path: tests/test_w917_macse.py

Effetto ECONOMICO: una batteria
litio ione da 50 MW e 200 MWh
(4 ore) partecipa al MACSE, il
Meccanismo di Approvvigionamento
di Capacita di Stoccaggio
Elettrico di Terna (art. 18
D.Lgs 210/2021; ARERA
247/2023/R/eel; Disciplina Terna
approvata MASE ottobre 2024,
DM 10/10/2024; approvazione
Commissione UE dicembre 2023).
La prima asta del 30/09/2025 ha
assegnato 10 GWh (100 per cento
del fabbisogno), offerta oltre 4
volte la domanda, premio medio
ponderato 12.959 EUR/MWh anno
(Centro Sud 14.566; Sud e
Calabria 12.146; Sicilia 15.846;
Sardegna 15.029), premio di
riserva 37.000 EUR/MWh anno.
La seconda asta del 24/11/2026,
consegna 2029, mette a gara 16
GWh con premio massimo 27.000
EUR/MWh anno (ARERA; in
consultazione 22.000). Contratto
15 anni; vita utile ARERA 15
anni. Il premio MACSE e un
ricavo annuo pagato sull'intera
energia nominale in MWh. La
quota merchant e la quota di
capacita NON impegnata, in
frazione: l'energia merchant e
energia per quota merchant. Il
ricavo di arbitraggio e energia
merchant per cicli annui per
spread per RTE. Il ricavo MSD e
potenza per margine MSD per
0,20, la quota del 20 per cento
trattenuta. I ricavi sono la
somma dei tre ricavi. I costi
sono energia per 1000 per (O&M
piu augmentation). Il CAPEX e
energia per 1000 per CAPEX
unitario. Il margine annuo e
ricavi meno costi. Il VAN e meno
CAPEX piu margine per
l'annualita a tasso dato sulla
vita utile; la TIR e il tasso che
azzera il VAN a CAPEX fissato
(bisezione, puo essere negativa);
il payback e il primo anno in cui
il cumulato del margine
raggiunge il CAPEX. Il breakeven
premio e il premio che azzera il
VAN (formula chiusa); il
breakeven CAPEX e il CAPEX
unitario che azzera il VAN
(formula chiusa). La CO2 evitata
e energia per cicli per fattore
CO2 0,25 t/MWh (pari a 0,25
kg/kWh) in t/anno.
Demo: potenza 50 MW, energia
200 MWh, premio 12.959 EUR/MWh
anno, quota merchant 0,25, cicli
300, spread 60 EUR/MWh, RTE
0,85, margine MSD 40.000 EUR/MW
anno, O&M 5 EUR/kWh anno,
augmentation 3 EUR/kWh anno,
CAPEX unitario 250 EUR/kWh, vita
15 anni, tasso 0,05, tolleranza
0,10. E merchant = 200 per 0,25
= 50 MWh. Ricavo MACSE =
200 per 12.959 = 2.591.800
EUR/anno. Ricavo arbitraggio =
50 per 300 per 60 per 0,85 =
765.000 EUR/anno. Ricavo MSD =
50 per 40.000 per 0,20 =
400.000 EUR/anno. Ricavi =
2.591.800 piu 765.000 piu
400.000 = 3.756.800 EUR/anno.
Costi = 200 per 1000 per (5 piu
3) = 1.600.000 EUR/anno. CAPEX =
200 per 1000 per 250 =
50.000.000 EUR. Margine =
3.756.800 meno 1.600.000 =
2.156.800 EUR/anno. Annualita
15 anni al 5 per cento =
10,3796580382. VAN = meno
50.000.000 piu 2.156.800 per
10,3796580382 = meno
27.613.153,54 EUR. TIR = meno
5,01 per cento (negativa: il
margine per 15 anni, 32.352.000,
resta sotto il CAPEX). Payback =
non definito (cumulato a 15 anni
32.352.000 sotto CAPEX).
Breakeven premio = 26.260,57
EUR/MWh anno (sopra il premio
medio reale 12.959 e appena sotto
il tetto della seconda asta 27.000). Breakeven CAPEX
= 111,93 EUR/kWh. CO2 evitata =
200 per 300 per 0,25
= 15000 t/anno. Verdetto
NON_CONVIENTE (il VAN negativo
supera il 10 per cento del
CAPEX).
Scenari: base potenza 50 MW,
energia 200 MWh, E merchant 50
MWh, ricavo MACSE 2.591.800,
arbitraggio 765.000, MSD
400.000, ricavi 3.756.800, costi
1.600.000, margine 2.156.800,
VAN meno 27.613.153,54, TIR meno
5,01 per cento, payback non
definito, breakeven premio
26.260,57, breakeven CAPEX
111,93, NON_CONVIENTE; premio
37.000 EUR/MWh anno al premio
di riserva (ricavo MACSE
7.400.000, ricavi 8.565.000,
margine 6.965.000, VAN
22.294.318,24, TIR 11,03 per
cento, payback 8 anni,
breakeven premio 26.260,57,
breakeven CAPEX 361,47,
CONVIENTE); premio 27.000
EUR/MWh anno al tetto della
seconda asta (ricavo MACSE
5.400.000, ricavi 6.565.000,
margine 4.965.000, VAN
1.535.002,16, TIR 5,45 per
cento, payback 11 anni,
breakeven premio 26.260,57,
breakeven CAPEX 257,68,
MARGINALE); premio 0 (solo
merchant) (ricavo MACSE 0,
ricavi 1.165.000, margine meno
435.000, VAN meno 54.515.151,25,
TIR non definita, payback non
definito, breakeven premio
26.260,57, breakeven CAPEX meno
22,58, NON_CALCOLABILE); CAPEX
150 EUR/kWh (CAPEX 30.000.000
EUR, VAN meno 7.613.153,54, TIR
0,96 per cento, payback 14 anni,
breakeven premio 16.626,34,
breakeven CAPEX 111,93,
NON_CONVIENTE); cicli 150
(arbitraggio 382.500, ricavi
3.374.300, margine 1.774.300,
VAN meno 31.583.372,74, TIR meno
7,01 per cento, payback non
definito, breakeven premio
28.173,07, breakeven CAPEX
92,08, CO2 7500 t/anno,
NON_CONVIENTE).
Confronto: MACSE ricavi
3.756.800 contro merchant puro
3.460.000 contro MACSE premio
riserva 8.565.000, margine MACSE
2.156.800 contro merchant puro
1.860.000 contro MACSE premio
riserva 6.965.000, VAN MACSE
meno 27.613.153,54 contro
merchant puro meno 30.693.836,05
contro MACSE premio riserva
22.294.318,24, TIR MACSE meno
5,01 per cento contro merchant
puro meno 6,54 per cento contro
MACSE premio riserva 11,03 per
cento, payback MACSE non
definito contro merchant puro
non definito contro MACSE premio
riserva 8 anni, MACSE e merchant
puro NON_CONVIENTE, MACSE premio
riserva CONVIENTE.
Tolleranza in FRAZIONE (0,10 = 10
per cento del CAPEX), usata
diretta, NON divisa per 100. Il
verdetto e CONVIENTE se il VAN e
maggiore di tolleranza per CAPEX,
MARGINALE se il valore assoluto
del VAN e minore o uguale a
tolleranza per CAPEX, NON
CONVIENTE altrimenti,
NON_CALCOLABILE se il margine e
zero o negativo oppure se potenza,
energia o vita sono zero. Energia,
prezzi e quota medi annui
costanti, SEMPLIFICAZIONE
DICHIARATA; i flussi sono solo
sugli anni di vita utile,
SEMPLIFICAZIONE DICHIARATA. Il
contratto dura 15 anni e la vita
utile e il parametro della scheda,
SEMPLIFICAZIONE DICHIARATA. La
CO2 evitata e energia per cicli
per fattore CO2 0,25 t/MWh,
SEMPLIFICAZIONE DICHIARATA (il
fattore 0,25 dipende da fonte,
ora e stagione). Il premio e un
PARAMETRO: premio medio prima
asta 12.959 EUR/MWh anno, premio
di riserva 37.000, tetto seconda
asta 27.000; i valori ufficiali
vanno verificati sul sito di
Terna. La TIR azzera il VAN a
CAPEX fissato (il CAPEX non
viene ricalcolato al variare del
tasso). Verdetto principale:
NON_CONVIENTE.
Verdetto: NON_CALCOLABILE se il
margine annuo e zero o negativo
oppure se potenza, energia o vita
sono zero oppure se un input e
degenere (potenza negativa,
energia negativa, premio
negativo, quota merchant negativa
o sopra 1, cicli negativi, spread
negativo, RTE negativa o sopra 1,
margine MSD negativo, O&M
negativo, augmentation negativa,
CAPEX unitario negativo, vita
negativa o non intera, tasso
negativo, tolleranza negativa o
sopra 1); altrimenti CONVIENTE se
il VAN e maggiore di tolleranza
per CAPEX, MARGINALE se il valore
assoluto del VAN e minore o
uguale a tolleranza per CAPEX,
NON_CONVIENTE altrimenti.
La vita zero NON e degenere per
la validazione numerica: da VAN
meno CAPEX, TIR None, payback
None e verdetto NON_CALCOLABILE
per la guard degenere esplicita
(la vita negativa resta degenere).
La potenza zero NON e degenere
per la validazione numerica: da
ricavo MSD zero, margine
1.756.800, VAN meno 31.765.016,76
e verdetto NON_CALCOLABILE.
L'energia zero NON e degenere
per la validazione numerica: da
ricavo MACSE zero, arbitraggio
zero, costi zero, CAPEX zero,
ricavo MSD 400.000, margine
400.000, VAN 4.151.863,22 e
verdetto NON_CALCOLABILE.
Il CAPEX zero NON e degenere: da
VAN 22.386.846,46, TIR None,
payback 0 e verdetto CONVIENTE.
Il premio zero NON e degenere:
da ricavo MACSE zero, margine
meno 435.000, VAN meno
54.515.151,25 e verdetto
NON_CALCOLABILE. I cicli zero
NON sono degeneri: da arbitraggio
zero, margine 1.391.800, VAN meno
35.553.591,94 e verdetto
NON_CONVIENTE.
Casi limite: energia zero
(ricavo MACSE zero, arbitraggio
zero, costi zero, CAPEX zero,
ricavo MSD 400.000, margine
400.000, VAN 4.151.863,22,
NON_CALCOLABILE); premio zero
(ricavo MACSE zero, margine meno
435.000, VAN meno 54.515.151,25,
NON_CALCOLABILE); cicli zero
(arbitraggio zero, margine
1.391.800, VAN meno
35.553.591,94, NON_CONVIENTE);
CAPEX zero (VAN 22.386.846,46,
TIR None, payback 0, CONVIENTE);
vita zero (VAN meno 50.000.000,
TIR None, payback None,
NON_CALCOLABILE); tasso zero
(VAN meno 17.648.000,
NON_CONVIENTE); quota merchant
zero (arbitraggio zero, margine
1.391.800, VAN meno
35.553.591,94, NON_CONVIENTE);
O&M 15,784 EUR/kWh anno
(margine zero, VAN meno
50.000.000, NON_CALCOLABILE).
Distinzione esplicita: qui SOLO
il MACSE di Terna, un premio
annuo per MWh di stoccaggio per
15 anni con tre obblighi, NIENTE
mercato della capacita (premio
per MW di capacita, non per MWh
di stoccaggio), NIENTE
arbitraggio merchant puro della
batteria (solo acquisto e vendita
sul mercato infragiornaliero:
qui l'arbitraggio e solo la quota
merchant), NIENTE ibrido
fotovoltaico piu accumulo (qui
non c'e produzione fotovoltaica),
NIENTE degradazione della
batteria (qui solo il costo di
augmentation annuo, non una
curva di degrado), NIENTE
contratto per differenza
ventennale sull'energia
incentivata (la scheda FER X
copre lo strike sull'energia
prodotta: qui il premio e per
MWh di stoccaggio, non per kWh
prodotti, e la controparte e
Terna), NIENTE UVAM (aggregazione
di domanda e generazione
distribuita: qui una sola
batteria dedicata), NIENTE
certificato di origine (titolo
negoziabile sul mercato, non
premio annuo: la scheda GO copre
le Garanzie di Origine; qui il
beneficio e il premio MACSE, non
un titolo), NIENTE Certificati
Bianchi (titoli di efficienza
energetica, non premio per lo
stoccaggio: la scheda TEE copre
i Certificati Bianchi).
"""

import ast
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from w917_helpers import (
        demo_calcoli,
        mh912_alternativa,
        mh912_annuity,
        mh912_be_capex,
        mh912_be_premio,
        mh912_calcola,
        mh912_capex,
        mh912_co2,
        mh912_confronto,
        mh912_costi,
        mh912_csv,
        mh912_demo,
        mh912_demo_calcoli,
        mh912_durata,
        mh912_e_merchant,
        mh912_fraz,
        mh912_intero,
        mh912_margine,
        mh912_nneg,
        mh912_num,
        mh912_payback,
        mh912_payback_fraz,
        mh912_pos,
        mh912_ricavi,
        mh912_ricavo_arbitraggio,
        mh912_ricavo_macse,
        mh912_ricavo_msd,
        mh912_scenario,
        mh912_sensibilita,
        mh912_tir,
        mh912_valida,
        mh912_van,
        mh912_verdetto,
    )
except ModuleNotFoundError:
    import importlib.util as _ilu
    _hf = os.path.expanduser(
        "~/workspace/goals/energy-analyst-dashboard-qa-bugfix-and-new-features"
        "/hidden_files")
    _spec = _ilu.spec_from_file_location(
        "w917_helpers", os.path.join(_hf, "w917_helpers.py"))
    _mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    demo_calcoli = _mod.demo_calcoli
    mh912_alternativa = _mod.mh912_alternativa
    mh912_annuity = _mod.mh912_annuity
    mh912_be_capex = _mod.mh912_be_capex
    mh912_be_premio = _mod.mh912_be_premio
    mh912_calcola = _mod.mh912_calcola
    mh912_capex = _mod.mh912_capex
    mh912_co2 = _mod.mh912_co2
    mh912_confronto = _mod.mh912_confronto
    mh912_costi = _mod.mh912_costi
    mh912_csv = _mod.mh912_csv
    mh912_demo = _mod.mh912_demo
    mh912_demo_calcoli = _mod.mh912_demo_calcoli
    mh912_durata = _mod.mh912_durata
    mh912_e_merchant = _mod.mh912_e_merchant
    mh912_fraz = _mod.mh912_fraz
    mh912_intero = _mod.mh912_intero
    mh912_margine = _mod.mh912_margine
    mh912_nneg = _mod.mh912_nneg
    mh912_num = _mod.mh912_num
    mh912_payback = _mod.mh912_payback
    mh912_payback_fraz = _mod.mh912_payback_fraz
    mh912_pos = _mod.mh912_pos
    mh912_ricavi = _mod.mh912_ricavi
    mh912_ricavo_arbitraggio = _mod.mh912_ricavo_arbitraggio
    mh912_ricavo_macse = _mod.mh912_ricavo_macse
    mh912_ricavo_msd = _mod.mh912_ricavo_msd
    mh912_scenario = _mod.mh912_scenario
    mh912_sensibilita = _mod.mh912_sensibilita
    mh912_tir = _mod.mh912_tir
    mh912_valida = _mod.mh912_valida
    mh912_van = _mod.mh912_van
    mh912_verdetto = _mod.mh912_verdetto

_HERE = os.path.dirname(os.path.abspath(__file__))
_HF_FALLBACK = os.path.expanduser(
    "~/workspace/goals/energy-analyst-dashboard-qa-bugfix-and-new-features"
    "/hidden_files")


def _risolvi(nome):
    p = os.path.join(_HERE, nome)
    if not os.path.exists(p):
        p = os.path.join(_HF_FALLBACK, nome)
    return p


_HELPERS_PATH = _risolvi("w917_helpers.py")
_UI_PATH = _risolvi("w917_ui.py")

# Identificatori della scheda precedente, costruiti
# dinamicamente cosi' che nessun letterale della
# scheda precedente compaia in questo file: i test
# di struttura li usano solo come assertNotIn.
# L'identificatore della scheda NUOVA e invece un
# letterale: la guard dell'apply richiede "tab912"
# in questo file (lezione della scheda precedente:
# la costruzione dinamica faceva fallire l'apply).
_VECCHIO_MH = "mh91" + "1"
_VECCHIO_TAB = "tab91" + "1"
_VECCHIO_ST = "st91" + "1_"
_VECCHIO_SIGLA = "fer " + "x"
_NUOVO_TAB = "tab912"
_NUOVO_ST = "st91" + "2_"
_IMP_STREAMLIT = "import " + "streamlit"

# Copia di lavoro del repo usata per il conteggio
# titoli (vedi test conteggio).
_APP_WD = os.path.expanduser(
    "~/workspace/repo-dashboard/Dashboard-data-analist/app.py")

_DEMO_SCALARI = {
    "e_merchant_mwh": 50.0,
    "ricavo_macse_eur_anno": 2591800.0,
    "ricavo_arbitraggio_eur_anno": 765000.0,
    "ricavo_msd_eur_anno": 400000.0,
    "ricavi_eur_anno": 3756800.0,
    "costi_eur_anno": 1600000.0,
    "capex_eur": 50000000.0,
    "margine_eur_anno": 2156800.0,
    "van_eur": -27613153.543252084,
    "tir_frazione": -0.05006001440070168,
    "payback_anni": None,
    "payback_fraz_anni": None,
    "be_premio_eur_mwh_anno": 26260.57190231108,
    "be_capex_eur_kwh": 111.93423228373958,
    "co2_t_anno": 15000.0,
    "verdetto": "NON_CONVIENTE",
}

_DEMO_INPUT = {
    "potenza_mw": 50.0,
    "energia_mwh": 200.0,
    "premio_macse_eur_mwh_anno": 12959.0,
    "quota_merchant_frazione": 0.25,
    "cicli_anno": 300,
    "spread_eur_mwh": 60.0,
    "rte_frazione": 0.85,
    "margine_msd_eur_mw_anno": 40000.0,
    "om_eur_kwh_anno": 5.0,
    "augmentation_eur_kwh_anno": 3.0,
    "capex_eur_kwh": 250.0,
    "vita_anni": 15,
    "tasso_frazione": 0.05,
    "tol_frazione": 0.10,
}

_DEMO_SCENARI = [
    {"nome": "Base",
     "potenza_mw": 50.0, "energia_mwh": 200.0,
     "premio_macse_eur_mwh_anno": 12959.0,
     "quota_merchant_frazione": 0.25,
     "cicli_anno": 300, "spread_eur_mwh": 60.0,
     "rte_frazione": 0.85,
     "margine_msd_eur_mw_anno": 40000.0,
     "om_eur_kwh_anno": 5.0,
     "augmentation_eur_kwh_anno": 3.0,
     "capex_eur_kwh": 250.0, "vita_anni": 15,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_merchant_mwh": 50.0,
     "ricavo_macse_eur_anno": 2591800.0,
     "ricavo_arbitraggio_eur_anno": 765000.0,
     "ricavo_msd_eur_anno": 400000.0,
     "ricavi_eur_anno": 3756800.0,
     "costi_eur_anno": 1600000.0,
     "capex_eur": 50000000.0,
     "margine_eur_anno": 2156800.0,
     "van_eur": -27613153.543252084,
     "tir_frazione": -0.05006001440070168,
     "payback_anni": None,
     "payback_fraz_anni": None,
     "be_premio_eur_mwh_anno": 26260.57190231108,
     "be_capex_eur_kwh": 111.93423228373958,
     "co2_t_anno": 15000.0,
     "verdetto": "NON_CONVIENTE"},
    {"nome": "Premio 37.000 EUR/MWh anno",
     "potenza_mw": 50.0, "energia_mwh": 200.0,
     "premio_macse_eur_mwh_anno": 37000.0,
     "quota_merchant_frazione": 0.25,
     "cicli_anno": 300, "spread_eur_mwh": 60.0,
     "rte_frazione": 0.85,
     "margine_msd_eur_mw_anno": 40000.0,
     "om_eur_kwh_anno": 5.0,
     "augmentation_eur_kwh_anno": 3.0,
     "capex_eur_kwh": 250.0, "vita_anni": 15,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_merchant_mwh": 50.0,
     "ricavo_macse_eur_anno": 7400000.0,
     "ricavo_arbitraggio_eur_anno": 765000.0,
     "ricavo_msd_eur_anno": 400000.0,
     "ricavi_eur_anno": 8565000.0,
     "costi_eur_anno": 1600000.0,
     "capex_eur": 50000000.0,
     "margine_eur_anno": 6965000.0,
     "van_eur": 22294318.23592788,
     "tir_frazione": 0.11030570573628756,
     "payback_anni": 8,
     "payback_fraz_anni": 7.178750897343862,
     "be_premio_eur_mwh_anno": 26260.57190231108,
     "be_capex_eur_kwh": 361.4715911796394,
     "co2_t_anno": 15000.0,
     "verdetto": "CONVIENTE"},
    {"nome": "Premio 27.000 EUR/MWh anno",
     "potenza_mw": 50.0, "energia_mwh": 200.0,
     "premio_macse_eur_mwh_anno": 27000.0,
     "quota_merchant_frazione": 0.25,
     "cicli_anno": 300, "spread_eur_mwh": 60.0,
     "rte_frazione": 0.85,
     "margine_msd_eur_mw_anno": 40000.0,
     "om_eur_kwh_anno": 5.0,
     "augmentation_eur_kwh_anno": 3.0,
     "capex_eur_kwh": 250.0, "vita_anni": 15,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_merchant_mwh": 50.0,
     "ricavo_macse_eur_anno": 5400000.0,
     "ricavo_arbitraggio_eur_anno": 765000.0,
     "ricavo_msd_eur_anno": 400000.0,
     "ricavi_eur_anno": 6565000.0,
     "costi_eur_anno": 1600000.0,
     "capex_eur": 50000000.0,
     "margine_eur_anno": 4965000.0,
     "van_eur": 1535002.159566678,
     "tir_frazione": 0.054507826265325174,
     "payback_anni": 11,
     "payback_fraz_anni": 10.070493454179255,
     "be_premio_eur_mwh_anno": 26260.57190231108,
     "be_capex_eur_kwh": 257.6750107978334,
     "co2_t_anno": 15000.0,
     "verdetto": "MARGINALE"},
    {"nome": "Premio 0 (solo merchant)",
     "potenza_mw": 50.0, "energia_mwh": 200.0,
     "premio_macse_eur_mwh_anno": 0.0,
     "quota_merchant_frazione": 0.25,
     "cicli_anno": 300, "spread_eur_mwh": 60.0,
     "rte_frazione": 0.85,
     "margine_msd_eur_mw_anno": 40000.0,
     "om_eur_kwh_anno": 5.0,
     "augmentation_eur_kwh_anno": 3.0,
     "capex_eur_kwh": 250.0, "vita_anni": 15,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_merchant_mwh": 50.0,
     "ricavo_macse_eur_anno": 0.0,
     "ricavo_arbitraggio_eur_anno": 765000.0,
     "ricavo_msd_eur_anno": 400000.0,
     "ricavi_eur_anno": 1165000.0,
     "costi_eur_anno": 1600000.0,
     "capex_eur": 50000000.0,
     "margine_eur_anno": -435000.0,
     "van_eur": -54515151.24660856,
     "tir_frazione": None,
     "payback_anni": None,
     "payback_fraz_anni": None,
     "be_premio_eur_mwh_anno": 26260.57190231108,
     "be_capex_eur_kwh": -22.575756233042803,
     "co2_t_anno": 15000.0,
     "verdetto": "NON_CALCOLABILE"},
    {"nome": "CAPEX 150 EUR/kWh",
     "potenza_mw": 50.0, "energia_mwh": 200.0,
     "premio_macse_eur_mwh_anno": 12959.0,
     "quota_merchant_frazione": 0.25,
     "cicli_anno": 300, "spread_eur_mwh": 60.0,
     "rte_frazione": 0.85,
     "margine_msd_eur_mw_anno": 40000.0,
     "om_eur_kwh_anno": 5.0,
     "augmentation_eur_kwh_anno": 3.0,
     "capex_eur_kwh": 150.0, "vita_anni": 15,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_merchant_mwh": 50.0,
     "ricavo_macse_eur_anno": 2591800.0,
     "ricavo_arbitraggio_eur_anno": 765000.0,
     "ricavo_msd_eur_anno": 400000.0,
     "ricavi_eur_anno": 3756800.0,
     "costi_eur_anno": 1600000.0,
     "capex_eur": 30000000.0,
     "margine_eur_anno": 2156800.0,
     "van_eur": -7613153.543252084,
     "tir_frazione": 0.009586652083422645,
     "payback_anni": 14,
     "payback_fraz_anni": 13.909495548961424,
     "be_premio_eur_mwh_anno": 16626.34314138665,
     "be_capex_eur_kwh": 111.93423228373958,
     "co2_t_anno": 15000.0,
     "verdetto": "NON_CONVIENTE"},
    {"nome": "Cicli 150",
     "potenza_mw": 50.0, "energia_mwh": 200.0,
     "premio_macse_eur_mwh_anno": 12959.0,
     "quota_merchant_frazione": 0.25,
     "cicli_anno": 150, "spread_eur_mwh": 60.0,
     "rte_frazione": 0.85,
     "margine_msd_eur_mw_anno": 40000.0,
     "om_eur_kwh_anno": 5.0,
     "augmentation_eur_kwh_anno": 3.0,
     "capex_eur_kwh": 250.0, "vita_anni": 15,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_merchant_mwh": 50.0,
     "ricavo_macse_eur_anno": 2591800.0,
     "ricavo_arbitraggio_eur_anno": 382500.0,
     "ricavo_msd_eur_anno": 400000.0,
     "ricavi_eur_anno": 3374300.0,
     "costi_eur_anno": 1600000.0,
     "capex_eur": 50000000.0,
     "margine_eur_anno": 1774300.0,
     "van_eur": -31583372.742856164,
     "tir_frazione": -0.07013214751112268,
     "payback_anni": None,
     "payback_fraz_anni": None,
     "be_premio_eur_mwh_anno": 28173.07190231108,
     "be_capex_eur_kwh": 92.08313628571918,
     "co2_t_anno": 7500.0,
     "verdetto": "NON_CONVIENTE"},
]

_DEMO_CONFRONTO = {
    "macse": {
        "nome": "MACSE", "energia_mwh": 200.0,
        "premio_eur_mwh_anno": 12959.0,
        "quota_merchant_frazione": 0.25,
        "cicli_anno": 300, "spread_eur_mwh": 60.0,
        "rte_frazione": 0.85,
        "margine_msd_eur_mw_anno": 40000.0,
        "potenza_mw": 50.0,
        "e_merchant_mwh": 50.0,
        "ricavo_macse_eur_anno": 2591800.0,
        "ricavo_arbitraggio_eur_anno": 765000.0,
        "ricavo_msd_eur_anno": 400000.0,
        "ricavi_eur_anno": 3756800.0,
        "costi_eur_anno": 1600000.0,
        "capex_eur": 50000000.0,
        "margine_eur_anno": 2156800.0,
        "van_eur": -27613153.543252084,
        "tir_frazione": -0.05006001440070168,
        "payback_anni": None,
        "payback_fraz_anni": None,
        "verdetto": "NON_CONVIENTE"},
    "merchant": {
        "nome": "Merchant puro", "energia_mwh": 200.0,
        "premio_eur_mwh_anno": 0.0,
        "quota_merchant_frazione": 1.0,
        "cicli_anno": 300, "spread_eur_mwh": 60.0,
        "rte_frazione": 0.85,
        "margine_msd_eur_mw_anno": 40000.0,
        "potenza_mw": 50.0,
        "e_merchant_mwh": 200.0,
        "ricavo_macse_eur_anno": 0.0,
        "ricavo_arbitraggio_eur_anno": 3060000.0,
        "ricavo_msd_eur_anno": 400000.0,
        "ricavi_eur_anno": 3460000.0,
        "costi_eur_anno": 1600000.0,
        "capex_eur": 50000000.0,
        "margine_eur_anno": 1860000.0,
        "van_eur": -30693836.048984084,
        "tir_frazione": -0.06539673811098573,
        "payback_anni": None,
        "payback_fraz_anni": None,
        "verdetto": "NON_CONVIENTE"},
    "riserva": {
        "nome": "MACSE premio riserva",
        "energia_mwh": 200.0,
        "premio_eur_mwh_anno": 37000.0,
        "quota_merchant_frazione": 0.25,
        "cicli_anno": 300, "spread_eur_mwh": 60.0,
        "rte_frazione": 0.85,
        "margine_msd_eur_mw_anno": 40000.0,
        "potenza_mw": 50.0,
        "e_merchant_mwh": 50.0,
        "ricavo_macse_eur_anno": 7400000.0,
        "ricavo_arbitraggio_eur_anno": 765000.0,
        "ricavo_msd_eur_anno": 400000.0,
        "ricavi_eur_anno": 8565000.0,
        "costi_eur_anno": 1600000.0,
        "capex_eur": 50000000.0,
        "margine_eur_anno": 6965000.0,
        "van_eur": 22294318.23592788,
        "tir_frazione": 0.11030570573628756,
        "payback_anni": 8,
        "payback_fraz_anni": 7.178750897343862,
        "verdetto": "CONVIENTE"},
}

_ORDINE_VALIDA = (
    "potenza_mw", "energia_mwh",
    "premio_macse_eur_mwh_anno",
    "quota_merchant_frazione", "cicli_anno",
    "spread_eur_mwh", "rte_frazione",
    "margine_msd_eur_mw_anno",
    "om_eur_kwh_anno",
    "augmentation_eur_kwh_anno",
    "capex_eur_kwh", "vita_anni", "tasso_frazione",
    "tol_frazione")


def _demo_kwargs(**over):
    kw = dict(mh912_demo())
    kw.update(over)
    return kw


def _rel(a, b):
    return abs(a - b) / max(1.0, abs(b))

class TestValidatori(unittest.TestCase):
    def test_num_accetta_int_float(self):
        self.assertEqual(mh912_num(3, "x"), 3.0)
        self.assertEqual(mh912_num(2.5, "x"), 2.5)

    def test_num_rifiuta_bool_stringa_nan_inf(self):
        for cattivo in (True, "3", float("nan"), float("inf"), None):
            with self.assertRaises(ValueError):
                mh912_num(cattivo, "x")

    def test_nneg_zero_ok_negativo_no(self):
        self.assertEqual(mh912_nneg(0, "x"), 0.0)
        with self.assertRaises(ValueError):
            mh912_nneg(-0.1, "x")

    def test_pos_zero_no_negativo_no(self):
        with self.assertRaises(ValueError):
            mh912_pos(0, "x")
        with self.assertRaises(ValueError):
            mh912_pos(-1, "x")
        self.assertEqual(mh912_pos(3, "x"), 3.0)

    def test_fraz_bordi(self):
        self.assertEqual(mh912_fraz(0, "x"), 0.0)
        self.assertEqual(mh912_fraz(1, "x"), 1.0)
        self.assertEqual(mh912_fraz(0.5, "x"), 0.5)
        with self.assertRaises(ValueError):
            mh912_fraz(-0.01, "x")
        with self.assertRaises(ValueError):
            mh912_fraz(1.01, "x")

    def test_durata_bordi(self):
        self.assertEqual(mh912_durata(0, "x"), 0)
        self.assertEqual(mh912_durata(15, "x"), 15)
        self.assertEqual(mh912_durata(15.0, "x"), 15)
        with self.assertRaises(ValueError):
            mh912_durata(-1, "x")
        with self.assertRaises(ValueError):
            mh912_durata(2.5, "x")
        with self.assertRaises(ValueError):
            mh912_durata(float("nan"), "x")

    def test_intero_bordi(self):
        self.assertEqual(mh912_intero(0, "x"), 0)
        self.assertEqual(mh912_intero(10, "x"), 10)
        self.assertEqual(mh912_intero(10.0, "x"), 10)
        with self.assertRaises(ValueError):
            mh912_intero(-1, "x")
        with self.assertRaises(ValueError):
            mh912_intero(2.5, "x")
        with self.assertRaises(ValueError):
            mh912_intero(float("nan"), "x")

class TestFisica(unittest.TestCase):
    def test_e_merchant(self):
        self.assertEqual(mh912_e_merchant(200.0, 0.25), 50.0)
        self.assertEqual(mh912_e_merchant(200.0, 1.0), 200.0)
        self.assertEqual(mh912_e_merchant(200.0, 0.0), 0.0)
        self.assertEqual(mh912_e_merchant(0.0, 0.25), 0.0)
        with self.assertRaises(ValueError):
            mh912_e_merchant(200.0, 1.01)
        with self.assertRaises(ValueError):
            mh912_e_merchant(200.0, -0.01)
        with self.assertRaises(ValueError):
            mh912_e_merchant(-1.0, 0.25)

    def test_ricavo_macse(self):
        self.assertEqual(mh912_ricavo_macse(200.0, 12959.0), 2591800.0)
        self.assertEqual(mh912_ricavo_macse(200.0, 37000.0), 7400000.0)
        self.assertEqual(mh912_ricavo_macse(200.0, 27000.0), 5400000.0)
        self.assertEqual(mh912_ricavo_macse(200.0, 0.0), 0.0)
        self.assertEqual(mh912_ricavo_macse(0.0, 12959.0), 0.0)
        with self.assertRaises(ValueError):
            mh912_ricavo_macse(-1.0, 12959.0)
        with self.assertRaises(ValueError):
            mh912_ricavo_macse(200.0, -0.01)

    def test_ricavo_arbitraggio(self):
        self.assertEqual(
            mh912_ricavo_arbitraggio(50.0, 300, 60.0, 0.85),
            765000.0)
        self.assertEqual(
            mh912_ricavo_arbitraggio(50.0, 150, 60.0, 0.85),
            382500.0)
        self.assertEqual(
            mh912_ricavo_arbitraggio(200.0, 300, 60.0, 0.85),
            3060000.0)
        self.assertEqual(
            mh912_ricavo_arbitraggio(50.0, 0, 60.0, 0.85), 0.0)
        self.assertEqual(
            mh912_ricavo_arbitraggio(50.0, 300, 0.0, 0.85), 0.0)
        self.assertEqual(
            mh912_ricavo_arbitraggio(50.0, 300, 60.0, 0.0), 0.0)
        self.assertEqual(
            mh912_ricavo_arbitraggio(50.0, 300, 60.0, 1.0),
            900000.0)
        with self.assertRaises(ValueError):
            mh912_ricavo_arbitraggio(-1.0, 300, 60.0, 0.85)
        with self.assertRaises(ValueError):
            mh912_ricavo_arbitraggio(50.0, -1, 60.0, 0.85)
        with self.assertRaises(ValueError):
            mh912_ricavo_arbitraggio(50.0, 300, -1.0, 0.85)
        with self.assertRaises(ValueError):
            mh912_ricavo_arbitraggio(50.0, 300, 60.0, 1.01)

    def test_ricavo_msd(self):
        self.assertEqual(mh912_ricavo_msd(50.0, 40000.0), 400000.0)
        self.assertEqual(mh912_ricavo_msd(0.0, 40000.0), 0.0)
        self.assertEqual(mh912_ricavo_msd(50.0, 0.0), 0.0)
        self.assertEqual(mh912_ricavo_msd(50.0, 50000.0), 500000.0)
        self.assertEqual(mh912_ricavo_msd(100.0, 40000.0), 800000.0)
        with self.assertRaises(ValueError):
            mh912_ricavo_msd(-1.0, 40000.0)
        with self.assertRaises(ValueError):
            mh912_ricavo_msd(50.0, -1.0)

    def test_ricavi(self):
        self.assertEqual(
            mh912_ricavi(2591800.0, 765000.0, 400000.0),
            3756800.0)
        self.assertEqual(
            mh912_ricavi(0.0, 765000.0, 400000.0), 1165000.0)
        self.assertEqual(
            mh912_ricavi(2591800.0, 0.0, 400000.0), 2991800.0)
        self.assertEqual(
            mh912_ricavi(2591800.0, 3060000.0, 400000.0),
            6051800.0)
        self.assertEqual(mh912_ricavi(0.0, 0.0, 0.0), 0.0)
        with self.assertRaises(ValueError):
            mh912_ricavi(-1.0, 765000.0, 400000.0)
        with self.assertRaises(ValueError):
            mh912_ricavi(2591800.0, -1.0, 400000.0)
        with self.assertRaises(ValueError):
            mh912_ricavi(2591800.0, 765000.0, -1.0)

    def test_costi(self):
        self.assertEqual(mh912_costi(5.0, 3.0, 200.0), 1600000.0)
        self.assertEqual(mh912_costi(0.0, 3.0, 200.0), 600000.0)
        self.assertEqual(mh912_costi(5.0, 0.0, 200.0), 1000000.0)
        self.assertEqual(mh912_costi(5.0, 3.0, 0.0), 0.0)
        self.assertEqual(mh912_costi(15.784, 3.0, 200.0), 3756800.0)
        self.assertEqual(mh912_costi(0.0, 0.0, 200.0), 0.0)
        with self.assertRaises(ValueError):
            mh912_costi(-1.0, 3.0, 200.0)
        with self.assertRaises(ValueError):
            mh912_costi(5.0, -1.0, 200.0)
        with self.assertRaises(ValueError):
            mh912_costi(5.0, 3.0, -1.0)

    def test_capex(self):
        self.assertEqual(mh912_capex(200.0, 250.0), 50000000.0)
        self.assertEqual(mh912_capex(200.0, 150.0), 30000000.0)
        self.assertEqual(mh912_capex(0.0, 250.0), 0.0)
        self.assertEqual(mh912_capex(200.0, 0.0), 0.0)
        self.assertEqual(mh912_capex(100.0, 250.0), 25000000.0)
        with self.assertRaises(ValueError):
            mh912_capex(-1.0, 250.0)
        with self.assertRaises(ValueError):
            mh912_capex(200.0, -1.0)

    def test_margine(self):
        self.assertEqual(mh912_margine(3756800.0, 1600000.0), 2156800.0)
        self.assertEqual(mh912_margine(8565000.0, 1600000.0), 6965000.0)
        self.assertEqual(mh912_margine(1165000.0, 1600000.0), -435000.0)
        self.assertEqual(mh912_margine(3756800.0, 3756800.0), 0.0)
        self.assertEqual(mh912_margine(0.0, 0.0), 0.0)
        with self.assertRaises(ValueError):
            mh912_margine(-1.0, 1600000.0)
        with self.assertRaises(ValueError):
            mh912_margine(3756800.0, -1.0)

    def test_annuity(self):
        self.assertAlmostEqual(mh912_annuity(15, 0.05),
                               10.3796580381806, places=9)
        self.assertAlmostEqual(mh912_annuity(15, 0.08),
                               8.559478687926376, places=9)
        self.assertAlmostEqual(mh912_annuity(30, 0.05),
                               15.372451026882842, places=9)
        self.assertEqual(mh912_annuity(15, 0.0), 15.0)
        self.assertEqual(mh912_annuity(0, 0.05), 0.0)
        self.assertEqual(mh912_annuity(0, 0.0), 0.0)
        self.assertAlmostEqual(mh912_annuity(1, 0.05),
                               0.9523809523809523, places=9)
        with self.assertRaises(ValueError):
            mh912_annuity(-1, 0.05)
        with self.assertRaises(ValueError):
            mh912_annuity(2.5, 0.05)

    def test_van(self):
        self.assertAlmostEqual(
            mh912_van(50000000.0, 2156800.0, 15, 0.05),
            -27613153.543252084, places=2)
        self.assertAlmostEqual(
            mh912_van(50000000.0, 6965000.0, 15, 0.05),
            22294318.23592788, places=2)
        self.assertAlmostEqual(
            mh912_van(50000000.0, 4965000.0, 15, 0.05),
            1535002.159566678, places=2)
        self.assertAlmostEqual(
            mh912_van(30000000.0, 2156800.0, 15, 0.05),
            -7613153.543252084, places=2)
        self.assertEqual(mh912_van(50000000.0, 2156800.0, 0, 0.05),
                         -50000000.0)
        self.assertAlmostEqual(
            mh912_van(0.0, 2156800.0, 15, 0.05),
            22386846.456747916, places=2)
        self.assertAlmostEqual(
            mh912_van(50000000.0, 2156800.0, 15, 0.0),
            -17648000.0, places=2)
        self.assertAlmostEqual(
            mh912_van(50000000.0, -435000.0, 15, 0.05),
            -54515151.24660856, places=2)
        self.assertEqual(mh912_van(0.0, 0.0, 15, 0.05), 0.0)

    def test_tir(self):
        self.assertAlmostEqual(
            mh912_tir(50000000.0, 2156800.0, 15),
            -0.05006001440070168, places=4)
        self.assertAlmostEqual(
            mh912_tir(50000000.0, 6965000.0, 15),
            0.11030570573628756, places=4)
        self.assertAlmostEqual(
            mh912_tir(50000000.0, 4965000.0, 15),
            0.054507826265325174, places=4)
        self.assertAlmostEqual(
            mh912_tir(30000000.0, 2156800.0, 15),
            0.009586652083422645, places=4)
        self.assertAlmostEqual(
            mh912_tir(50000000.0, 1860000.0, 15),
            -0.06539673811098573, places=4)
        self.assertIsNone(mh912_tir(0.0, 2156800.0, 15))
        self.assertIsNone(mh912_tir(50000000.0, 0.0, 15))
        self.assertIsNone(mh912_tir(50000000.0, -435000.0, 15))
        self.assertIsNone(mh912_tir(50000000.0, 2156800.0, 0))
        # Alla TIR il VAN a CAPEX fissato e zero.
        tir = mh912_tir(50000000.0, 2156800.0, 15)
        self.assertAlmostEqual(
            mh912_van(50000000.0, 2156800.0, 15, tir),
            0.0, places=2)

    def test_payback(self):
        self.assertIsNone(
            mh912_payback(50000000.0, 2156800.0, 15))
        self.assertEqual(
            mh912_payback(50000000.0, 6965000.0, 15), 8)
        self.assertEqual(
            mh912_payback(50000000.0, 4965000.0, 15), 11)
        self.assertEqual(
            mh912_payback(30000000.0, 2156800.0, 15), 14)
        self.assertEqual(
            mh912_payback(50000000.0, 2156800.0, 30), 24)
        self.assertEqual(mh912_payback(0.0, 2156800.0, 15), 0)
        self.assertIsNone(
            mh912_payback(50000000.0, 0.0, 15))
        self.assertIsNone(
            mh912_payback(50000000.0, -435000.0, 15))
        self.assertIsNone(
            mh912_payback(50000000.0, 2156800.0, 0))
        # Margine troppo piccolo: mai entro la vita.
        self.assertIsNone(mh912_payback(50000000.0, 100000.0, 15))
        self.assertEqual(mh912_payback(50000000.0, 100000.0, 500),
                         500)

    def test_payback_fraz(self):
        self.assertIsNone(
            mh912_payback_fraz(50000000.0, 2156800.0, 15))
        self.assertAlmostEqual(
            mh912_payback_fraz(50000000.0, 6965000.0, 15),
            7.178750897343862, places=9)
        self.assertAlmostEqual(
            mh912_payback_fraz(50000000.0, 4965000.0, 15),
            10.070493454179255, places=9)
        self.assertAlmostEqual(
            mh912_payback_fraz(30000000.0, 2156800.0, 15),
            13.909495548961424, places=9)
        self.assertAlmostEqual(
            mh912_payback_fraz(50000000.0, 2156800.0, 30),
            23.182492581602375, places=9)
        self.assertEqual(
            mh912_payback_fraz(0.0, 2156800.0, 15), 0.0)
        self.assertIsNone(
            mh912_payback_fraz(50000000.0, 0.0, 15))
        self.assertIsNone(
            mh912_payback_fraz(50000000.0, -435000.0, 15))
        self.assertIsNone(
            mh912_payback_fraz(50000000.0, 2156800.0, 0))
        # Payback mai raggiunto entro la vita:
        # frazionale None (formula legata a t).
        self.assertIsNone(
            mh912_payback_fraz(50000000.0, 100000.0, 15))

    def test_be_premio(self):
        self.assertAlmostEqual(
            mh912_be_premio(50000000.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 15, 0.05),
            26260.57190231108, places=2)
        self.assertAlmostEqual(
            mh912_be_premio(50000000.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 15, 0.08),
            31382.386234005, places=2)
        self.assertAlmostEqual(
            mh912_be_premio(50000000.0, 3756800.0, 765000.0,
                            400000.0, 200.0, 15, 0.05),
            37044.57190231108, places=2)
        self.assertAlmostEqual(
            mh912_be_premio(30000000.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 15, 0.05),
            16626.34314138665, places=2)
        self.assertAlmostEqual(
            mh912_be_premio(50000000.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 15, 0.0),
            18841.66666666667, places=2)
        self.assertAlmostEqual(
            mh912_be_premio(50000000.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 30, 0.05),
            18437.85877006914, places=2)
        self.assertEqual(
            mh912_be_premio(0.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 15, 0.05),
            2175.0)
        # Energia zero: None.
        self.assertIsNone(
            mh912_be_premio(50000000.0, 1600000.0, 765000.0,
                            400000.0, 0.0, 15, 0.05))
        # Vita zero: None.
        self.assertIsNone(
            mh912_be_premio(50000000.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 0, 0.05))
        with self.assertRaises(ValueError):
            mh912_be_premio(-1.0, 1600000.0, 765000.0,
                            400000.0, 200.0, 15, 0.05)
        # Al premio di breakeven il VAN e zero.
        bep = mh912_be_premio(50000000.0, 1600000.0, 765000.0,
                              400000.0, 200.0, 15, 0.05)
        bc = mh912_calcola(
            **_demo_kwargs(premio_macse_eur_mwh_anno=bep))
        self.assertAlmostEqual(bc["van_eur"], 0.0, places=2)

    def test_be_premio_invariante_premio_corrente(self):
        # Il breakeven premio e INVARIANTE
        # al premio corrente: dipende da CAPEX,
        # costi, arbitraggio, MSD e annualita
        # vita, non dal premio inserito.
        bc0 = demo_calcoli()
        bc = mh912_calcola(
            **_demo_kwargs(premio_macse_eur_mwh_anno=37000.0))
        self.assertEqual(bc["be_premio_eur_mwh_anno"],
                         bc0["be_premio_eur_mwh_anno"])
        self.assertAlmostEqual(
            bc["be_premio_eur_mwh_anno"], 26260.57, places=2)
        bc = mh912_calcola(
            **_demo_kwargs(premio_macse_eur_mwh_anno=27000.0))
        self.assertEqual(bc["be_premio_eur_mwh_anno"],
                         bc0["be_premio_eur_mwh_anno"])
        bc = mh912_calcola(
            **_demo_kwargs(premio_macse_eur_mwh_anno=0.0))
        self.assertEqual(bc["be_premio_eur_mwh_anno"],
                         bc0["be_premio_eur_mwh_anno"])

    def test_be_capex(self):
        self.assertAlmostEqual(
            mh912_be_capex(2156800.0, 200.0, 15, 0.05),
            111.93423228373958, places=2)
        self.assertAlmostEqual(
            mh912_be_capex(6965000.0, 200.0, 15, 0.05),
            361.4715911796394, places=2)
        self.assertAlmostEqual(
            mh912_be_capex(4965000.0, 200.0, 15, 0.05),
            257.6750107978334, places=2)
        self.assertAlmostEqual(
            mh912_be_capex(2156800.0, 200.0, 15, 0.0),
            161.76, places=2)
        self.assertAlmostEqual(
            mh912_be_capex(2156800.0, 200.0, 15, 0.08),
            92.30541817059803, places=2)
        self.assertAlmostEqual(
            mh912_be_capex(2156800.0, 200.0, 30, 0.05),
            165.77651187390458, places=2)
        self.assertAlmostEqual(
            mh912_be_capex(-435000.0, 200.0, 15, 0.05),
            -22.575756233042803, places=2)
        self.assertEqual(
            mh912_be_capex(0.0, 200.0, 15, 0.05), 0.0)
        # Energia zero: None.
        self.assertIsNone(
            mh912_be_capex(2156800.0, 0.0, 15, 0.05))
        # Vita zero: None.
        self.assertIsNone(
            mh912_be_capex(2156800.0, 200.0, 0, 0.05))
        with self.assertRaises(ValueError):
            mh912_be_capex(2156800.0, -1.0, 15, 0.05)
        # Al CAPEX di breakeven il VAN e zero.
        bec = mh912_be_capex(2156800.0, 200.0, 15, 0.05)
        bc = mh912_calcola(
            **_demo_kwargs(capex_eur_kwh=bec))
        self.assertAlmostEqual(bc["van_eur"], 0.0, places=2)

    def test_be_capex_invariante_capex_corrente(self):
        # Il breakeven CAPEX e INVARIANTE
        # al CAPEX corrente: dipende da
        # margine, energia e annualita
        # vita, non dal CAPEX inserito.
        bc0 = demo_calcoli()
        bc = mh912_calcola(
            **_demo_kwargs(capex_eur_kwh=150.0))
        self.assertEqual(bc["be_capex_eur_kwh"],
                         bc0["be_capex_eur_kwh"])
        self.assertAlmostEqual(
            bc["be_capex_eur_kwh"], 111.93, places=2)
        bc = mh912_calcola(
            **_demo_kwargs(capex_eur_kwh=0.0))
        self.assertEqual(bc["be_capex_eur_kwh"],
                         bc0["be_capex_eur_kwh"])

    def test_co2(self):
        self.assertEqual(mh912_co2(200.0, 300), 15000.0)
        self.assertEqual(mh912_co2(0.0, 300), 0.0)
        self.assertEqual(mh912_co2(200.0, 150), 7500.0)
        self.assertEqual(mh912_co2(200.0, 0), 0.0)
        self.assertEqual(mh912_co2(100.0, 300), 7500.0)
        with self.assertRaises(ValueError):
            mh912_co2(-1.0, 300)
        with self.assertRaises(ValueError):
            mh912_co2(200.0, -1)

    def test_scenario_singolo(self):
        s = mh912_scenario("Premio 37.000 EUR/MWh anno",
                           mh912_demo(),
                           {"premio_macse_eur_mwh_anno": 37000.0})
        self.assertEqual(s["nome"], "Premio 37.000 EUR/MWh anno")
        self.assertEqual(s["premio_macse_eur_mwh_anno"], 37000.0)
        self.assertAlmostEqual(s["van_eur"], 22294318.24,
                               places=2)
        self.assertEqual(s["verdetto"], "CONVIENTE")
        self.assertAlmostEqual(s["be_premio_eur_mwh_anno"],
                               26260.57, places=2)
        self.assertAlmostEqual(
            s["be_capex_eur_kwh"], 361.47, places=2)
        s = mh912_scenario("Premio 27.000 EUR/MWh anno",
                           mh912_demo(),
                           {"premio_macse_eur_mwh_anno": 27000.0})
        self.assertAlmostEqual(s["van_eur"], 1535002.16,
                               places=2)
        self.assertEqual(s["payback_anni"], 11)
        self.assertAlmostEqual(
            s["be_capex_eur_kwh"], 257.68, places=2)
        self.assertEqual(s["verdetto"], "MARGINALE")
        s = mh912_scenario("Premio 0 (solo merchant)",
                           mh912_demo(),
                           {"premio_macse_eur_mwh_anno": 0.0})
        self.assertAlmostEqual(s["van_eur"], -54515151.25,
                               places=2)
        self.assertEqual(s["ricavo_macse_eur_anno"], 0.0)
        self.assertAlmostEqual(s["margine_eur_anno"], -435000.0,
                               places=2)
        self.assertEqual(s["verdetto"], "NON_CALCOLABILE")
        s = mh912_scenario("CAPEX 150 EUR/kWh", mh912_demo(),
                           {"capex_eur_kwh": 150.0})
        self.assertAlmostEqual(s["van_eur"], -7613153.54,
                               places=2)
        self.assertEqual(s["be_premio_eur_mwh_anno"],
                         16626.34314138665)
        self.assertEqual(s["verdetto"], "NON_CONVIENTE")
        s = mh912_scenario("Cicli 150", mh912_demo(),
                           {"cicli_anno": 150})
        self.assertAlmostEqual(s["van_eur"], -31583372.74,
                               places=2)
        self.assertEqual(s["co2_t_anno"], 7500.0)
        self.assertEqual(s["verdetto"], "NON_CONVIENTE")
        with self.assertRaises(ValueError):
            mh912_scenario("", mh912_demo(),
                           {"premio_macse_eur_mwh_anno": 37000.0})
        with self.assertRaises(ValueError):
            mh912_scenario("X", mh912_demo(),
                           {"vita_anni": -1})

    def test_alternativa_singola(self):
        a = mh912_alternativa("MACSE", 200.0, 12959.0, 0.25,
                              300, 60.0, 0.85, 40000.0, 50.0,
                              1600000.0, 50000000.0, 15, 0.05,
                              0.10)
        self.assertEqual(a["nome"], "MACSE")
        self.assertEqual(a["e_merchant_mwh"], 50.0)
        self.assertEqual(a["ricavo_macse_eur_anno"], 2591800.0)
        self.assertEqual(a["ricavo_arbitraggio_eur_anno"], 765000.0)
        self.assertEqual(a["ricavo_msd_eur_anno"], 400000.0)
        self.assertEqual(a["ricavi_eur_anno"], 3756800.0)
        self.assertEqual(a["margine_eur_anno"], 2156800.0)
        self.assertAlmostEqual(a["van_eur"], -27613153.54, places=2)
        self.assertEqual(a["verdetto"], "NON_CONVIENTE")
        a = mh912_alternativa("Merchant puro", 200.0, 0.0, 1.0,
                              300, 60.0, 0.85, 40000.0, 50.0,
                              1600000.0, 50000000.0, 15, 0.05,
                              0.10)
        self.assertEqual(a["e_merchant_mwh"], 200.0)
        self.assertEqual(a["ricavo_macse_eur_anno"], 0.0)
        self.assertEqual(a["ricavo_arbitraggio_eur_anno"], 3060000.0)
        self.assertEqual(a["ricavi_eur_anno"], 3460000.0)
        self.assertEqual(a["margine_eur_anno"], 1860000.0)
        self.assertAlmostEqual(a["van_eur"], -30693836.05,
                               places=2)
        self.assertIsNone(a["payback_anni"])
        self.assertEqual(a["verdetto"], "NON_CONVIENTE")
        a = mh912_alternativa("MACSE premio riserva", 200.0,
                              37000.0, 0.25, 300, 60.0, 0.85,
                              40000.0, 50.0, 1600000.0,
                              50000000.0, 15, 0.05, 0.10)
        self.assertEqual(a["ricavo_macse_eur_anno"], 7400000.0)
        self.assertEqual(a["margine_eur_anno"], 6965000.0)
        self.assertAlmostEqual(a["van_eur"], 22294318.24,
                               places=2)
        self.assertEqual(a["payback_anni"], 8)
        self.assertEqual(a["verdetto"], "CONVIENTE")
        with self.assertRaises(ValueError):
            mh912_alternativa("", 200.0, 12959.0, 0.25,
                              300, 60.0, 0.85, 40000.0, 50.0,
                              1600000.0, 50000000.0, 15, 0.05,
                              0.10)
        with self.assertRaises(ValueError):
            mh912_alternativa("MACSE", 200.0, 12959.0, 0.25,
                              300, 60.0, 0.85, 40000.0, 50.0,
                              1600000.0, 50000000.0, 15, 0.05,
                              0.10, degenere="si")

    def test_confronto_formule(self):
        macse = mh912_alternativa("MACSE", 200.0, 12959.0, 0.25,
                                  300, 60.0, 0.85, 40000.0,
                                  50.0, 1600000.0, 50000000.0,
                                  15, 0.05, 0.10)
        mer = mh912_alternativa("Merchant puro", 200.0, 0.0, 1.0,
                                300, 60.0, 0.85, 40000.0,
                                50.0, 1600000.0, 50000000.0,
                                15, 0.05, 0.10)
        ris = mh912_alternativa("MACSE premio riserva", 200.0,
                                37000.0, 0.25, 300, 60.0, 0.85,
                                40000.0, 50.0, 1600000.0,
                                50000000.0, 15, 0.05, 0.10)
        c = mh912_confronto(macse, mer, ris)
        self.assertEqual(c["macse"]["van_eur"],
                         -27613153.543252084)
        self.assertEqual(c["merchant"]["van_eur"],
                         -30693836.048984084)
        self.assertEqual(c["riserva"]["van_eur"],
                         22294318.23592788)
        self.assertEqual(c["macse"]["verdetto"], "NON_CONVIENTE")
        self.assertEqual(c["merchant"]["verdetto"],
                         "NON_CONVIENTE")
        self.assertEqual(c["riserva"]["verdetto"], "CONVIENTE")
        self.assertGreater(c["macse"]["van_eur"],
                           c["merchant"]["van_eur"])
        self.assertGreater(c["riserva"]["van_eur"],
                           c["macse"]["van_eur"])
        with self.assertRaises(ValueError):
            mh912_confronto(mer, macse, ris)
        with self.assertRaises(ValueError):
            mh912_confronto(macse, mer, {"nome": "Altro"})
        with self.assertRaises(ValueError):
            mh912_confronto(macse, mer, dict(ris, nome="Altro"))

class TestFinanza(unittest.TestCase):
    def test_verdetto_bordi(self):
        self.assertEqual(
            mh912_verdetto(5000000.01, 0.10, 50000000.0, 2156800.0),
            "CONVIENTE")
        self.assertEqual(
            mh912_verdetto(5000000.0, 0.10, 50000000.0, 2156800.0),
            "MARGINALE")
        self.assertEqual(
            mh912_verdetto(-27613153.54, 0.10, 50000000.0, 2156800.0),
            "NON_CONVIENTE")
        self.assertEqual(
            mh912_verdetto(0.0, 0.10, 50000000.0, 2156800.0),
            "MARGINALE")
        self.assertEqual(
            mh912_verdetto(-5000000.0, 0.10, 50000000.0, 2156800.0),
            "MARGINALE")
        self.assertEqual(
            mh912_verdetto(-5000000.01, 0.10, 50000000.0, 2156800.0),
            "NON_CONVIENTE")
        self.assertEqual(
            mh912_verdetto(1535002.16, 0.10, 50000000.0, 4965000.0),
            "MARGINALE")
        # Con tolleranza zero ogni VAN positivo e
        # CONVIENTE (soglia zero) e ogni VAN
        # negativo e NON_CONVIENTE.
        self.assertEqual(
            mh912_verdetto(22294318.24, 0.0, 50000000.0, 6965000.0),
            "CONVIENTE")
        self.assertEqual(
            mh912_verdetto(-1.0, 0.0, 50000000.0, 2156800.0),
            "NON_CONVIENTE")
        self.assertEqual(
            mh912_verdetto(0.0, 0.0, 50000000.0, 2156800.0),
            "MARGINALE")
        with self.assertRaises(ValueError):
            mh912_verdetto(100.0, 1.5, 50000000.0, 2156800.0)
        with self.assertRaises(ValueError):
            mh912_verdetto(100.0, 0.10, -1.0, 2156800.0)

    def test_verdetto_none_non_calcolabile(self):
        self.assertEqual(
            mh912_verdetto(None, 0.10, 50000000.0, 2156800.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh912_verdetto(None, 0.0, 0.0, 2156800.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh912_verdetto(100.0, 0.10, 50000000.0, None),
            "NON_CALCOLABILE")

    def test_verdetto_margine_zero_negativo_non_calcolabile(self):
        self.assertEqual(
            mh912_verdetto(-50000000.0, 0.10, 50000000.0, 0.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh912_verdetto(-54515151.25, 0.10, 50000000.0, -435000.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh912_verdetto(22294318.24, 0.10, 50000000.0, 6965000.0),
            "CONVIENTE")

    def test_verdetto_degenere_flag(self):
        self.assertEqual(
            mh912_verdetto(-50000000.0, 0.10, 50000000.0, 2156800.0,
                           True),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh912_verdetto(22294318.24, 0.10, 50000000.0, 6965000.0,
                           False),
            "CONVIENTE")
        self.assertEqual(
            mh912_verdetto(0.0, 0.10, 0.0, 0.0, True),
            "NON_CALCOLABILE")

    def test_verdetto_capex_zero(self):
        # Con CAPEX zero la tolleranza non copre
        # nulla: ogni VAN positivo e CONVIENTE,
        # ogni VAN negativo e NON_CONVIENTE.
        self.assertEqual(
            mh912_verdetto(1.0, 0.10, 0.0, 2156800.0),
            "CONVIENTE")
        self.assertEqual(
            mh912_verdetto(0.0, 0.10, 0.0, 2156800.0),
            "MARGINALE")
        self.assertEqual(
            mh912_verdetto(-1.0, 0.10, 0.0, 2156800.0),
            "NON_CONVIENTE")

    def test_valida_demo_ok(self):
        demo = mh912_demo()
        val = mh912_valida(*[demo[k] for k in _ORDINE_VALIDA])
        self.assertTrue(val["valido"])
        self.assertEqual(val["errore"], "")

    def test_valida_vita_zero_ammesso_negativa_no(self):
        demo = mh912_demo()
        val = mh912_valida(*[dict(demo, vita_anni=0)[k]
                             for k in _ORDINE_VALIDA])
        self.assertTrue(val["valido"])
        bc = mh912_calcola(**_demo_kwargs(vita_anni=0))
        self.assertEqual(bc["vita_anni"], 0)
        self.assertAlmostEqual(bc["van_eur"], -50000000.0,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(vita_anni=-1))
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(vita_anni=2.5))

    def test_valida_potenza_zero_ammesso_negativa_no(self):
        demo = mh912_demo()
        val = mh912_valida(*[dict(demo, potenza_mw=0.0)[k]
                             for k in _ORDINE_VALIDA])
        self.assertTrue(val["valido"])
        bc = mh912_calcola(**_demo_kwargs(potenza_mw=0.0))
        self.assertEqual(bc["ricavo_msd_eur_anno"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 1756800.0)
        self.assertAlmostEqual(bc["van_eur"], -31765016.76,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(potenza_mw=-1.0))

    def test_valida_energia_zero_ammesso_negativa_no(self):
        demo = mh912_demo()
        val = mh912_valida(*[dict(demo, energia_mwh=0.0)[k]
                             for k in _ORDINE_VALIDA])
        self.assertTrue(val["valido"])
        bc = mh912_calcola(**_demo_kwargs(energia_mwh=0.0))
        self.assertEqual(bc["e_merchant_mwh"], 0.0)
        self.assertEqual(bc["ricavo_macse_eur_anno"], 0.0)
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"], 0.0)
        self.assertEqual(bc["ricavo_msd_eur_anno"], 400000.0)
        self.assertEqual(bc["ricavi_eur_anno"], 400000.0)
        self.assertEqual(bc["costi_eur_anno"], 0.0)
        self.assertEqual(bc["capex_eur"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 400000.0)
        self.assertAlmostEqual(bc["van_eur"], 4151863.22,
                               places=2)
        self.assertIsNone(bc["be_premio_eur_mwh_anno"])
        self.assertIsNone(bc["be_capex_eur_kwh"])
        self.assertEqual(bc["co2_t_anno"], 0.0)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(energia_mwh=-1.0))

    def test_valida_quota_sopra_uno_no(self):
        with self.assertRaises(ValueError):
            mh912_calcola(
                **_demo_kwargs(quota_merchant_frazione=1.01))
        with self.assertRaises(ValueError):
            mh912_calcola(
                **_demo_kwargs(quota_merchant_frazione=-0.01))
        bc = mh912_calcola(
            **_demo_kwargs(quota_merchant_frazione=0.0))
        self.assertEqual(bc["e_merchant_mwh"], 0.0)
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 1391800.0)
        self.assertAlmostEqual(bc["van_eur"], -35553591.94,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")
        self.assertAlmostEqual(
            bc["be_premio_eur_mwh_anno"], 30085.57, places=2)

    def test_valida_rte_sopra_uno_no(self):
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(rte_frazione=1.01))
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(rte_frazione=-0.01))
        bc = mh912_calcola(**_demo_kwargs(rte_frazione=1.0))
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"], 900000.0)
        self.assertAlmostEqual(bc["van_eur"], -26211899.71,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_valida_tasso_negativo_no_senza_tetto(self):
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(tasso_frazione=-0.01))
        bc = mh912_calcola(**_demo_kwargs(tasso_frazione=0.5))
        self.assertAlmostEqual(bc["van_eur"], -45696250.79,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_valida_tolleranza_sopra_uno_no(self):
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(tol_frazione=1.01))
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(tol_frazione=-0.01))
        bc = mh912_calcola(**_demo_kwargs(tol_frazione=0.0))
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_valida_nan_no(self):
        demo = mh912_demo()
        val = mh912_valida(*[dict(demo, tasso_frazione=float("nan"))[k]
                             for k in _ORDINE_VALIDA])
        self.assertFalse(val["valido"])
        self.assertIn("tasso", val["errore"])

    def test_valida_negativi_no(self):
        demo = mh912_demo()
        for chiave in ("energia_mwh",
                       "premio_macse_eur_mwh_anno",
                       "cicli_anno",
                       "spread_eur_mwh",
                       "margine_msd_eur_mw_anno",
                       "om_eur_kwh_anno",
                       "augmentation_eur_kwh_anno",
                       "capex_eur_kwh"):
            with self.subTest(chiave=chiave):
                val = mh912_valida(
                    *[dict(demo, **{chiave: -1.0})[k]
                      for k in _ORDINE_VALIDA])
                self.assertFalse(val["valido"])

    def test_valida_non_interi_no(self):
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(vita_anni=2.5))
        with self.assertRaises(ValueError):
            mh912_calcola(**_demo_kwargs(vita_anni="15"))

    def test_calcola_accetta_dict(self):
        bc = mh912_calcola(mh912_demo())
        self.assertAlmostEqual(bc["van_eur"], -27613153.54,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_calcola_keyword_vince_su_dict(self):
        bc = mh912_calcola(mh912_demo(),
                           premio_macse_eur_mwh_anno=37000.0)
        self.assertAlmostEqual(bc["van_eur"], 22294318.24,
                               places=2)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_calcola_senza_scenari_anti_ricorsione(self):
        bc = mh912_calcola(_scenari=False, **mh912_demo())
        self.assertEqual(bc["scenari"], [])
        self.assertIsNone(bc["scenario_base"])
        self.assertAlmostEqual(bc["van_eur"], -27613153.54,
                               places=2)
        self.assertEqual(len(bc["df_confronto"]), 3)

class TestDemoCalcoli(unittest.TestCase):
    def test_demo_calcoli_vs_demo_scalari(self):
        bc = demo_calcoli()
        for chiave, atteso in _DEMO_SCALARI.items():
            with self.subTest(chiave=chiave):
                ottenuto = bc[chiave]
                if atteso is None or isinstance(atteso, (int, str)):
                    self.assertEqual(ottenuto, atteso)
                else:
                    self.assertLess(_rel(ottenuto, atteso), 1e-9)

    def test_demo_input_vs_attesi(self):
        bc = demo_calcoli()
        for chiave, atteso in _DEMO_INPUT.items():
            with self.subTest(chiave=chiave):
                self.assertEqual(bc[chiave], atteso)

    def test_demo_scenari(self):
        bc = demo_calcoli()
        self.assertEqual(len(bc["scenari"]), len(_DEMO_SCENARI))
        for i, atteso in enumerate(_DEMO_SCENARI):
            for chiave, valore in atteso.items():
                with self.subTest(scenario=i, chiave=chiave):
                    ottenuto = bc["scenari"][i][chiave]
                    if valore is None or isinstance(valore, (int, str)):
                        self.assertEqual(ottenuto, valore)
                    else:
                        self.assertLess(_rel(ottenuto, valore), 1e-9)

    def test_demo_confronto(self):
        bc = demo_calcoli()
        for alt, atteso in _DEMO_CONFRONTO.items():
            for chiave, valore in atteso.items():
                with self.subTest(alternativa=alt, chiave=chiave):
                    ottenuto = bc["confronto"][alt][chiave]
                    if valore is None or isinstance(valore, (int, str)):
                        self.assertEqual(ottenuto, valore)
                    else:
                        self.assertLess(_rel(ottenuto, valore), 1e-9)
        # Ordinamento: MACSE premio riserva sopra MACSE
        # sopra merchant puro.
        self.assertGreater(bc["confronto"]["riserva"]["van_eur"],
                           bc["confronto"]["macse"]["van_eur"])
        self.assertGreater(bc["confronto"]["macse"]["van_eur"],
                           bc["confronto"]["merchant"]["van_eur"])
        self.assertGreater(
            bc["confronto"]["riserva"]["margine_eur_anno"],
            bc["confronto"]["macse"]["margine_eur_anno"])
        self.assertGreater(
            bc["confronto"]["macse"]["margine_eur_anno"],
            bc["confronto"]["merchant"]["margine_eur_anno"])
        self.assertEqual(bc["confronto"]["macse"]["verdetto"],
                         "NON_CONVIENTE")
        self.assertEqual(
            bc["confronto"]["merchant"]["verdetto"],
            "NON_CONVIENTE")
        self.assertEqual(bc["confronto"]["riserva"]["verdetto"],
                         "CONVIENTE")

    def test_demo_verdetto_principale(self):
        bc = demo_calcoli()
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")
        self.assertLess(bc["van_eur"], 0.0)
        self.assertLess(bc["van_eur"], -5000000.0)
        self.assertAlmostEqual(bc["tir_frazione"], -0.0501,
                               places=4)
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               26260.57, places=2)
        self.assertAlmostEqual(
            bc["be_capex_eur_kwh"], 111.93, places=2)
        self.assertEqual(bc["scenario_base"]["verdetto"],
                         "NON_CONVIENTE")
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertAlmostEqual(bc["co2_t_anno"], 15000.0,
                               places=2)
        # Il VAN negativo supera la tolleranza:
        # NON_CONVIENTE, non MARGINALE.
        self.assertGreater(
            abs(bc["van_eur"]),
            bc["tol_frazione"] * bc["capex_eur"])

    def test_coerenza_fisica_e_costi(self):
        bc = demo_calcoli()
        self.assertAlmostEqual(
            bc["e_merchant_mwh"],
            bc["energia_mwh"]
            * bc["quota_merchant_frazione"])
        self.assertAlmostEqual(
            bc["ricavo_macse_eur_anno"],
            bc["energia_mwh"]
            * bc["premio_macse_eur_mwh_anno"])
        self.assertAlmostEqual(
            bc["ricavo_arbitraggio_eur_anno"],
            bc["e_merchant_mwh"] * bc["cicli_anno"]
            * bc["spread_eur_mwh"] * bc["rte_frazione"])
        self.assertAlmostEqual(
            bc["ricavo_msd_eur_anno"],
            bc["potenza_mw"]
            * bc["margine_msd_eur_mw_anno"] * 0.20)
        self.assertAlmostEqual(
            bc["ricavi_eur_anno"],
            bc["ricavo_macse_eur_anno"]
            + bc["ricavo_arbitraggio_eur_anno"]
            + bc["ricavo_msd_eur_anno"])
        self.assertAlmostEqual(
            bc["costi_eur_anno"],
            bc["energia_mwh"] * 1000.0
            * (bc["om_eur_kwh_anno"]
               + bc["augmentation_eur_kwh_anno"]))
        self.assertAlmostEqual(
            bc["capex_eur"],
            bc["energia_mwh"] * 1000.0
            * bc["capex_eur_kwh"])
        self.assertAlmostEqual(
            bc["margine_eur_anno"],
            bc["ricavi_eur_anno"] - bc["costi_eur_anno"])
        self.assertAlmostEqual(
            bc["van_eur"],
            -bc["capex_eur"] + bc["margine_eur_anno"]
            * mh912_annuity(bc["vita_anni"],
                            bc["tasso_frazione"]))
        self.assertAlmostEqual(
            bc["co2_t_anno"],
            bc["energia_mwh"] * bc["cicli_anno"]
            * 0.25)
        conf = bc["confronto"]
        self.assertEqual(conf["macse"]["van_eur"], bc["van_eur"])
        self.assertEqual(conf["macse"]["tir_frazione"],
                         bc["tir_frazione"])
        self.assertEqual(conf["macse"]["payback_anni"],
                         bc["payback_anni"])
        self.assertEqual(conf["macse"]["verdetto"], bc["verdetto"])
        # Flussi: anno zero meno CAPEX, poi
        # margine per ogni anno di vita utile; il
        # cumulato resta sotto il CAPEX a 15 anni.
        fl = bc["df_flussi"]
        self.assertEqual(len(fl), 16)
        self.assertAlmostEqual(fl["Flusso (EUR)"].iloc[0],
                               -50000000.0, places=2)
        self.assertEqual(fl["Flusso (EUR)"].iloc[1], 2156800.0)
        self.assertAlmostEqual(
            fl["Cumulato (EUR)"].iloc[14], -19804800.0, places=2)
        self.assertAlmostEqual(
            fl["Cumulato (EUR)"].iloc[15], -17648000.0, places=2)
        # Ricavi contro costi: i ricavi meno i
        # costi danno il margine, il VAN e
        # negativo oltre la tolleranza.
        rc = bc["df_ricavo_costi"]
        self.assertEqual(len(rc), 7)
        self.assertAlmostEqual(
            rc["Valore"].iloc[0], 2591800.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[1], 765000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[2], 400000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[3], 3756800.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[4], 1600000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[5], 2156800.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[6], -27613153.54, places=2)

    def test_scenari_ordinamento_e_invarianza(self):
        bc = demo_calcoli()
        base = bc["scenari"][0]
        # Premio 37.000 al premio di riserva: VAN
        # positivo sopra la tolleranza,
        # CONVIENTE; il breakeven premio e
        # INVARIANTE al premio corrente.
        self.assertGreater(
            bc["scenari"][1]["van_eur"], base["van_eur"])
        self.assertGreater(bc["scenari"][1]["van_eur"], 5000000.0)
        self.assertEqual(bc["scenari"][1]["verdetto"],
                         "CONVIENTE")
        self.assertEqual(
            bc["scenari"][1]["be_premio_eur_mwh_anno"],
            base["be_premio_eur_mwh_anno"])
        self.assertEqual(bc["scenari"][1]["payback_anni"], 8)
        self.assertAlmostEqual(
            bc["scenari"][1]["be_capex_eur_kwh"],
            361.47, places=2)
        # Premio 27.000 al tetto della seconda
        # asta: VAN positivo dentro la tolleranza,
        # MARGINALE; il breakeven premio resta
        # 26.260,57.
        self.assertGreater(
            bc["scenari"][2]["van_eur"], base["van_eur"])
        self.assertGreater(bc["scenari"][2]["van_eur"], 0.0)
        self.assertEqual(bc["scenari"][2]["verdetto"],
                         "MARGINALE")
        self.assertEqual(
            bc["scenari"][2]["be_premio_eur_mwh_anno"],
            base["be_premio_eur_mwh_anno"])
        self.assertEqual(bc["scenari"][2]["payback_anni"], 11)
        self.assertAlmostEqual(
            bc["scenari"][2]["be_capex_eur_kwh"],
            257.68, places=2)
        # Premio 0 (solo merchant): margine
        # negativo, NON_CALCOLABILE, breakeven
        # CAPEX negativo.
        self.assertLess(bc["scenari"][3]["van_eur"],
                        base["van_eur"])
        self.assertEqual(bc["scenari"][3]["verdetto"],
                         "NON_CALCOLABILE")
        self.assertEqual(
            bc["scenari"][3]["be_premio_eur_mwh_anno"],
            base["be_premio_eur_mwh_anno"])
        self.assertAlmostEqual(
            bc["scenari"][3]["be_capex_eur_kwh"],
            -22.58, places=2)
        # CAPEX 150 EUR/kWh: VAN meno negativo,
        # NON_CONVIENTE, breakeven premio a
        # 16.626,34 e breakeven CAPEX invariato.
        self.assertGreater(bc["scenari"][4]["van_eur"],
                           base["van_eur"])
        self.assertEqual(bc["scenari"][4]["verdetto"],
                         "NON_CONVIENTE")
        self.assertEqual(bc["scenari"][4]["payback_anni"], 14)
        self.assertAlmostEqual(
            bc["scenari"][4]["be_premio_eur_mwh_anno"], 16626.34,
            places=2)
        self.assertEqual(
            bc["scenari"][4]["be_capex_eur_kwh"],
            base["be_capex_eur_kwh"])
        # Cicli 150: VAN piu negativo,
        # NON_CONVIENTE, CO2 dimezzata.
        self.assertLess(bc["scenari"][5]["van_eur"],
                        base["van_eur"])
        self.assertEqual(bc["scenari"][5]["verdetto"],
                         "NON_CONVIENTE")
        self.assertIsNone(bc["scenari"][5]["payback_anni"])
        self.assertAlmostEqual(
            bc["scenari"][5]["be_premio_eur_mwh_anno"], 28173.07,
            places=2)
        self.assertEqual(bc["scenari"][5]["co2_t_anno"], 7500.0)

    def test_sensibilita_valori(self):
        s = mh912_sensibilita(**mh912_demo())
        self.assertEqual(set(s.keys()),
                         {"premio37000", "premio27000",
                          "premio0", "capex150",
                          "cicli150", "energia0",
                          "quota0", "cicli0",
                          "capex0", "vita0",
                          "tasso0", "omazzera",
                          "om0", "vita30",
                          "spread120", "pot0"})
        attesi = {
            "premio37000": (22294318.24, 11.03, 8, 26260.57,
                            361.47, "CONVIENTE"),
            "premio27000": (1535002.16, 5.45, 11, 26260.57,
                            257.68, "MARGINALE"),
            "premio0": (-54515151.25, None, None, 26260.57,
                        -22.58, "NON_CALCOLABILE"),
            "capex150": (-7613153.54, 0.96, 14, 16626.34,
                         111.93, "NON_CONVIENTE"),
            "cicli150": (-31583372.74, -7.01, None, 28173.07,
                         92.08, "NON_CONVIENTE"),
            "energia0": (4151863.22, None, 0, None, None,
                         "NON_CALCOLABILE"),
            "quota0": (-35553591.94, -9.35, None, 30085.57,
                       72.23, "NON_CONVIENTE"),
            "cicli0": (-35553591.94, -9.35, None, 30085.57,
                       72.23, "NON_CONVIENTE"),
            "capex0": (22386846.46, None, 0, 2175.00,
                       111.93, "CONVIENTE"),
            "vita0": (-50000000.0, None, None, None, None,
                      "NON_CALCOLABILE"),
            "tasso0": (-17648000.0, -5.01, None, 18841.67,
                       161.76, "NON_CONVIENTE"),
            "omazzera": (-50000000.0, None, None, 37044.57,
                         0.00, "NON_CALCOLABILE"),
            "om0": (-17233495.51, -0.67, None, 21260.57,
                    163.83, "NON_CONVIENTE"),
            "vita30": (-16844697.63, 1.75, 24, 18437.86,
                       165.78, "NON_CONVIENTE"),
            "spread120": (-19672715.14, -1.60, None, 22435.57,
                          151.64, "NON_CONVIENTE"),
            "pot0": (-31765016.76, -7.11, None, 28260.57,
                     91.17, "NON_CALCOLABILE"),
        }
        for nome, (van, tirp, pb, bep, bec, vdc) in attesi.items():
            with self.subTest(variante=nome):
                self.assertAlmostEqual(s[nome]["van_eur"], van,
                                       places=2)
                if tirp is None:
                    self.assertIsNone(s[nome]["tir_frazione"])
                else:
                    self.assertAlmostEqual(
                        s[nome]["tir_frazione"] * 100.0, tirp,
                        places=2)
                self.assertEqual(s[nome]["payback_anni"], pb)
                if bep is None:
                    self.assertIsNone(
                        s[nome]["be_premio_eur_mwh_anno"])
                else:
                    self.assertAlmostEqual(
                        s[nome]["be_premio_eur_mwh_anno"],
                        bep, places=2)
                if bec is None:
                    self.assertIsNone(
                        s[nome]["be_capex_eur_kwh"])
                else:
                    self.assertAlmostEqual(
                        s[nome]["be_capex_eur_kwh"],
                        bec, places=2)
                self.assertEqual(s[nome]["verdetto"], vdc)
        for caso in s.values():
            self.assertIn("verdetto", caso)
            self.assertIn("van_eur", caso)
            self.assertIn("tir_frazione", caso)
            self.assertIn("payback_anni", caso)
            self.assertIn("confronto", caso)
            self.assertIn("scenari", caso)

class TestCasiLimite(unittest.TestCase):
    def test_energia_zero_non_calcolabile(self):
        bc = mh912_calcola(**_demo_kwargs(energia_mwh=0.0))
        self.assertEqual(bc["e_merchant_mwh"], 0.0)
        self.assertEqual(bc["ricavo_macse_eur_anno"], 0.0)
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"], 0.0)
        self.assertEqual(bc["ricavo_msd_eur_anno"], 400000.0)
        self.assertEqual(bc["ricavi_eur_anno"], 400000.0)
        self.assertEqual(bc["costi_eur_anno"], 0.0)
        self.assertEqual(bc["capex_eur"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 400000.0)
        self.assertAlmostEqual(bc["van_eur"], 4151863.22,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertEqual(bc["payback_anni"], 0)
        self.assertEqual(bc["payback_fraz_anni"], 0.0)
        self.assertIsNone(bc["be_premio_eur_mwh_anno"])
        self.assertIsNone(bc["be_capex_eur_kwh"])
        self.assertEqual(bc["co2_t_anno"], 0.0)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_premio_zero_non_calcolabile(self):
        bc = mh912_calcola(
            **_demo_kwargs(premio_macse_eur_mwh_anno=0.0))
        self.assertEqual(bc["ricavo_macse_eur_anno"], 0.0)
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"], 765000.0)
        self.assertEqual(bc["ricavo_msd_eur_anno"], 400000.0)
        self.assertEqual(bc["ricavi_eur_anno"], 1165000.0)
        self.assertEqual(bc["margine_eur_anno"], -435000.0)
        self.assertAlmostEqual(bc["van_eur"], -54515151.25,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               26260.57, places=2)
        self.assertAlmostEqual(bc["be_capex_eur_kwh"],
                               -22.58, places=2)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_cicli_zero_non_conviente(self):
        bc = mh912_calcola(**_demo_kwargs(cicli_anno=0))
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"], 0.0)
        self.assertEqual(bc["ricavi_eur_anno"], 2991800.0)
        self.assertEqual(bc["margine_eur_anno"], 1391800.0)
        self.assertAlmostEqual(bc["van_eur"], -35553591.94,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], -0.0935,
                               places=4)
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               30085.57, places=2)
        self.assertAlmostEqual(bc["be_capex_eur_kwh"],
                               72.23, places=2)
        self.assertEqual(bc["co2_t_anno"], 0.0)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_capex_zero_conviente_payback_zero(self):
        bc = mh912_calcola(**_demo_kwargs(capex_eur_kwh=0.0))
        self.assertEqual(bc["capex_eur"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 2156800.0)
        self.assertAlmostEqual(bc["van_eur"], 22386846.46,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertEqual(bc["payback_anni"], 0)
        self.assertEqual(bc["payback_fraz_anni"], 0.0)
        self.assertEqual(bc["be_premio_eur_mwh_anno"], 2175.0)
        self.assertEqual(bc["be_capex_eur_kwh"],
                         111.93423228373958)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_vita_zero_non_calcolabile(self):
        bc = mh912_calcola(**_demo_kwargs(vita_anni=0))
        self.assertEqual(bc["margine_eur_anno"], 2156800.0)
        self.assertAlmostEqual(bc["van_eur"], -50000000.0,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertIsNone(bc["be_premio_eur_mwh_anno"])
        self.assertIsNone(bc["be_capex_eur_kwh"])
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        self.assertEqual(len(bc["df_flussi"]), 1)

    def test_tasso_zero_non_conviente(self):
        bc = mh912_calcola(**_demo_kwargs(tasso_frazione=0.0))
        self.assertAlmostEqual(bc["van_eur"], -17648000.0,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], -0.0501,
                               places=4)
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               18841.67, places=2)
        self.assertAlmostEqual(bc["be_capex_eur_kwh"],
                               161.76, places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_quota_merchant_zero_non_conviente(self):
        bc = mh912_calcola(
            **_demo_kwargs(quota_merchant_frazione=0.0))
        self.assertEqual(bc["e_merchant_mwh"], 0.0)
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 1391800.0)
        self.assertAlmostEqual(bc["van_eur"], -35553591.94,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], -0.0935,
                               places=4)
        self.assertIsNone(bc["payback_anni"])
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               30085.57, places=2)
        self.assertEqual(bc["co2_t_anno"], 15000.0)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_om_azzera_margine_non_calcolabile(self):
        bc = mh912_calcola(
            **_demo_kwargs(om_eur_kwh_anno=15.784))
        self.assertEqual(bc["costi_eur_anno"], 3756800.0)
        self.assertEqual(bc["margine_eur_anno"], 0.0)
        self.assertAlmostEqual(bc["van_eur"], -50000000.0,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               37044.57, places=2)
        self.assertEqual(bc["be_capex_eur_kwh"], 0.0)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_om_zero_e_vita_30_e_spread_120(self):
        bc = mh912_calcola(**_demo_kwargs(om_eur_kwh_anno=0.0))
        self.assertEqual(bc["costi_eur_anno"], 600000.0)
        self.assertEqual(bc["margine_eur_anno"], 3156800.0)
        self.assertAlmostEqual(bc["van_eur"], -17233495.51,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], -0.0067,
                               places=4)
        self.assertIsNone(bc["payback_anni"])
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               21260.57, places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")
        bc = mh912_calcola(**_demo_kwargs(vita_anni=30))
        self.assertAlmostEqual(bc["van_eur"], -16844697.63,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], 0.0175,
                               places=4)
        self.assertEqual(bc["payback_anni"], 24)
        self.assertAlmostEqual(bc["be_premio_eur_mwh_anno"],
                               18437.86, places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")
        bc = mh912_calcola(
            **_demo_kwargs(spread_eur_mwh=120.0))
        self.assertEqual(bc["ricavo_arbitraggio_eur_anno"],
                         1530000.0)
        self.assertEqual(bc["margine_eur_anno"], 2921800.0)
        self.assertAlmostEqual(bc["van_eur"], -19672715.14,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], -0.0160,
                               places=4)
        self.assertIsNone(bc["payback_anni"])
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_tolleranza_zero_demo_resta_non_conviente(self):
        bc = mh912_calcola(**_demo_kwargs(tol_frazione=0.0))
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")
        bc = mh912_calcola(**_demo_kwargs(tol_frazione=0.0,
                                          premio_macse_eur_mwh_anno=27000.0))
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_van_invarianze(self):
        # La TIR non dipende dal tasso inserito e
        # il breakeven premio non dipende dal
        # premio corrente.
        bc0 = demo_calcoli()
        bc = mh912_calcola(**_demo_kwargs(tasso_frazione=0.08))
        self.assertEqual(bc["tir_frazione"],
                         bc0["tir_frazione"])
        bc = mh912_calcola(
            **_demo_kwargs(premio_macse_eur_mwh_anno=37000.0))
        self.assertEqual(bc["be_premio_eur_mwh_anno"],
                         bc0["be_premio_eur_mwh_anno"])
        bc = mh912_calcola(**_demo_kwargs(capex_eur_kwh=150.0))
        self.assertEqual(bc["be_capex_eur_kwh"],
                         bc0["be_capex_eur_kwh"])

    def test_csv_contiene_voci(self):
        bc = demo_calcoli()
        csv = mh912_csv(bc, mh912_demo())
        for voce in ("potenza_mw", "energia_mwh",
                     "premio_macse_eur_mwh_anno",
                     "quota_merchant_frazione",
                     "cicli_anno", "spread_eur_mwh",
                     "rte_frazione",
                     "margine_msd_eur_mw_anno",
                     "e_merchant_mwh",
                     "ricavo_macse_eur_anno",
                     "ricavo_arbitraggio_eur_anno",
                     "ricavo_msd_eur_anno",
                     "ricavi_eur_anno",
                     "margine_eur_anno", "van_eur",
                     "tir_frazione", "payback_anni",
                     "be_premio_eur_mwh_anno",
                     "be_capex_eur_kwh",
                     "co2_t_anno",
                     "verdetto", "confronto_macse_van_eur",
                     "confronto_merchant_van_eur",
                     "confronto_riserva_van_eur",
                     "scenario_base_van_eur",
                     "scenario_premio37000_van_eur",
                     "scenario_premio27000_van_eur",
                     "scenario_premio0_van_eur",
                     "scenario_capex150_van_eur",
                     "scenario_cicli150_van_eur"):
            self.assertIn(voce, csv)
        self.assertIn("-27613153.54", csv)
        self.assertIn("NON_CONVIENTE", csv)

    def test_csv_separatore_punto_virgola(self):
        bc = demo_calcoli()
        csv = mh912_csv(bc, mh912_demo())
        righe = csv.strip().split("\n")
        self.assertEqual(righe[0], "voce;valore")
        self.assertTrue(all(";" in r for r in righe[1:]))

    def test_demo_calcoli_alias_uguale(self):
        self.assertEqual(demo_calcoli()["van_eur"],
                         mh912_demo_calcoli()["van_eur"])
        self.assertEqual(demo_calcoli()["verdetto"],
                         mh912_demo_calcoli()["verdetto"])

    def test_df_scenari_confronto_tabella_flussi(self):
        bc = demo_calcoli()
        self.assertEqual(len(bc["df_scenari"]), 6)
        self.assertEqual(list(bc["df_scenari"]["Scenario"]),
                         ["Base", "Premio 37.000 EUR/MWh anno",
                          "Premio 27.000 EUR/MWh anno",
                          "Premio 0 (solo merchant)",
                          "CAPEX 150 EUR/kWh", "Cicli 150"])
        self.assertEqual(len(bc["df_confronto"]), 3)
        self.assertEqual(list(bc["df_confronto"]["Alternativa"]),
                         ["MACSE", "Merchant puro",
                          "MACSE premio riserva"])
        self.assertEqual(len(bc["df_tabella"]), 30)
        self.assertEqual(len(bc["df_flussi"]), 16)
        self.assertEqual(len(bc["df_ricavo_costi"]), 7)

    def test_valida_rifiuta_stringhe_e_bool(self):
        demo = mh912_demo()
        val = mh912_valida(*[dict(demo, potenza_mw="50")[k]
                             for k in _ORDINE_VALIDA])
        self.assertFalse(val["valido"])
        val = mh912_valida(*[dict(demo, vita_anni=True)[k]
                             for k in _ORDINE_VALIDA])
        self.assertFalse(val["valido"])


class TestDemoUiKeysRegression(unittest.TestCase):
    def test_ui_chiavi_def_subset_demo(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        lette = set(re.findall(r'_def912\["([^"]+)"\]', src))
        self.assertTrue(lette <= set(mh912_demo().keys()), lette - set(mh912_demo().keys()))
        self.assertEqual(lette, set(mh912_demo().keys()))

    def test_ui_chiavi_bc_subset_calcola(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        lette = set(re.findall(r"_bc912\['([^']+)'\]", src))
        lette |= set(re.findall(r'_bc912\["([^"]+)"\]', src))
        attese = set(mh912_demo_calcoli().keys())
        self.assertTrue(lette <= attese, lette - attese)


class TestConteggioTitoliPreApply(unittest.TestCase):
    def test_conteggio_titoli_pre_apply(self):
        # Conteggio titoli: forma PRE-apply. Prima
        # dell'apply di questa scheda la copia di
        # lavoro del repo ha 911 blocchi scheda;
        # l'apply bumpa questo assert al conteggio
        # post apply 912.
        if os.path.exists(_APP_WD):
            src = open(_APP_WD, encoding="utf-8", errors="ignore").read()
            self.assertEqual(len(re.findall(r"with tab\d+:", src)), 912)
        else:
            self.skipTest("nessuna copia di lavoro del repo trovata")


class TestCatenaPostApply(unittest.TestCase):
    def test_catena_finale_post_apply(self):
        # Coda della catena titoli post-apply: l'apply
        # ha appeso la scheda nuova in coda alla
        # catena lunga della copia di lavoro del repo.
        # (La forma pre-apply non e verificabile dopo
        # l'apply: la catena nuova e gia presente.)
        if not os.path.exists(_APP_WD):
            self.skipTest("nessuna copia di lavoro del repo trovata")
        src = open(_APP_WD, encoding="utf-8", errors="ignore").read()
        nuova = (", " + ", ".join("tab%d" % n for n in range(909, 913))
                + " = st.tabs([")
        self.assertIn(nuova, src)
        vecchia = (", " + ", ".join("tab%d" % n for n in range(909, 912))
                + " = st.tabs([")
        self.assertNotIn(vecchia, src)


class TestStrutturaUI(unittest.TestCase):
    def test_ui_apre_scheda_attesa_una_volta(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertEqual(src.count("with " + _NUOVO_TAB + ":"), 1)
        self.assertTrue(src.startswith("    # W917"))

    def test_ui_scheda_nuova_count_form(self):
        src_ui = open(_UI_PATH, encoding="utf-8").read()
        src_h = open(_HELPERS_PATH, encoding="utf-8").read()
        self.assertEqual(src_ui.count("with " + _NUOVO_TAB + ":"), 1)
        self.assertIn("def mh912_demo(", src_h)
        self.assertIn("def mh912_calcola(", src_h)
        self.assertIn(_NUOVO_TAB, src_ui)

    def test_ui_titolo_atteso(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertIn("MACSE: lo stoccaggio a contratto quindicennale paga?", src)
        self.assertIn("🔋🏛️ MACSE: lo stoccaggio a contratto quindicennale paga?", src)
        self.assertNotIn(_VECCHIO_TAB, src)

    def test_helpers_senza_streamlit_e_senza_residui_vecchia_tab(self):
        src = open(_HELPERS_PATH, encoding="utf-8").read()
        self.assertNotIn(_IMP_STREAMLIT, src)
        self.assertNotIn(_VECCHIO_MH, src)

    def test_helpers_senza_costanti_di_modulo(self):
        src = open(_HELPERS_PATH, encoding="utf-8").read()
        tree = ast.parse(src)
        assegnazioni = [n for n in tree.body if isinstance(n, ast.Assign)]
        self.assertEqual(assegnazioni, [])

    def test_ui_senza_residui_vecchia_tab_e_chiavi_statiche(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertNotIn(_VECCHIO_MH, src)
        self.assertNotIn(_VECCHIO_ST, src)
        chiavi = re.findall(r'key="(' + _NUOVO_ST + r'[^"]+)"', src)
        self.assertTrue(all(k.startswith(_NUOVO_ST) for k in chiavi))
        self.assertEqual(len(chiavi), len(set(chiavi)))
        self.assertEqual(len(chiavi), 21)
        self.assertIn('key="' + _NUOVO_ST + 'calcola"', src)
        self.assertIn('key="' + _NUOVO_ST + 'csv"', src)
        self.assertIn('key="' + _NUOVO_ST + 'csv_scenari"', src)
        self.assertIn('key="' + _NUOVO_ST + 'premio_macse_eur_mwh_anno"', src)

    def test_ui_guard_prima_output(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertLess(src.index("_deg912"), src.index(".paiac("))
        self.assertIn("st.stop()", src)

    def test_ui_tutti_gli_slider_minimo_zero(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        for m in re.finditer(r"st\.slider\(", src):
            finestra = src[m.start():m.start() + 400]
            self.assertIn("min_value=0", finestra)

    def test_ui_nessun_trattino_lungo(self):
        # Il titolo prescritto della scheda
        # contiene un trattino lungo nella riga
        # h1: quella riga e' esclusa dal controllo,
        # tutto il resto deve esserne privo.
        for percorso in (_HELPERS_PATH, _UI_PATH):
            src = open(percorso, encoding="utf-8").read()
            righe = [r for r in src.split("\n") if "<h1>" not in r]
            testo = "\n".join(righe)
            self.assertNotIn(chr(8212), testo)
            self.assertNotIn(chr(8211), testo)

    def test_ui_nessun_trattino_nelle_stringhe_mostrate(self):
        # Display string: nessun trattino lungo e
        # nessun meno ASCII dentro i letterali stringa
        # di UI e helper, salvo il nome del codec
        # "utf-8" (non e' testo mostrato) e salvo la
        # riga h1 col titolo prescritto (contiene
        # un trattino lungo).
        import textwrap as _tw
        for percorso in (_HELPERS_PATH, _UI_PATH):
            src = open(percorso, encoding="utf-8").read()
            if percorso == _UI_PATH:
                src = _tw.dedent(src)
            tree = ast.parse(src)
            for nodo in ast.walk(tree):
                if isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
                    if nodo.value == "utf-8":
                        continue
                    if "<h1>" in nodo.value:
                        continue
                    self.assertNotIn("-", nodo.value)
                    self.assertNotIn(chr(8212), nodo.value)
                    self.assertNotIn(chr(8211), nodo.value)

    def test_ui_nessun_residuo_sigla_vecchia(self):
        # Niente residui della sigla della scheda
        # precedente in helper e UI.
        for percorso in (_HELPERS_PATH, _UI_PATH):
            src = open(percorso, encoding="utf-8").read()
            self.assertNotIn(_VECCHIO_SIGLA, src.lower())
            self.assertNotIn(_VECCHIO_SIGLA.upper(), src)


if __name__ == "__main__":
    unittest.main()
