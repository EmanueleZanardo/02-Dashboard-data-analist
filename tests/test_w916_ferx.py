"""Test nuova scheda FER X: il
contratto per differenza
ventennale paga?
Repo path: tests/test_w916_ferx.py

Effetto ECONOMICO: un impianto
fotovoltaico da 5 MWp in asta
FER X sopra 1 MW immette in rete
tutta l'energia prodotta in
kWh/anno, potenza in kWp per
produzione specifica in
kWh/kWp/anno, senza autoconsumo.
Con il FER X (Decreto FER X
definitivo, DM MASE 18/06/2026
n. 194, in vigore 07/08/2026,
fino al 31/12/2030; 37,15 GW
totali di cui 10 GW accesso
diretto fino a 1 MW e 27,15 GW
aste) il GSE riconosce per 20
anni un contratto per differenza
bidirezionale: il ricavo FER X
e energia incentivata per prezzo
di esercizio in EUR/kWh e NON
dipende dal prezzo di mercato
(e il punto del CfD). Il
conguaglio GSE e energia
incentivata per (strike meno
prezzo di mercato): positivo se
il GSE integra, negativo se il
GSE incassa. Il ricavo merchant
e energia incentivata per prezzo
di mercato. L'energia incentivata
e energia immessa per quota
incentivata in frazione. I costi
annui sono O&M per kWp: il
margine annuo e ricavo FER X
meno costi. Il CAPEX e CAPEX
unitario per potenza. Il VAN e
meno CAPEX piu margine per
l'annualita a tasso dato sulla
vita utile; la TIR e il tasso che
azzera il VAN a CAPEX fissato
(bisezione); il payback e il
primo anno in cui il cumulato
del margine raggiunge il CAPEX.
Il breakeven strike e lo strike
che azzera il VAN (formula
chiusa, espresso anche in
EUR/MWh); il breakeven produzione
specifica e la produzione
specifica che azzera il VAN
(formula chiusa). La CO2 evitata
e kWh annui incentivati per
fattore CO2 diviso 1000 in t/anno.
Demo: potenza 5000 kWp,
produzione specifica 1200
kWh/kWp/anno, strike 0,080
EUR/kWh, prezzo di mercato 0,070
EUR/kWh, quota incentivata 1,0,
O&M 15 EUR/kWp/anno, CAPEX
unitario 800 EUR/kWp, vita 20
anni, tasso 0,05, tolleranza
0,10. E immessa = 5000 per 1200
= 6.000.000 kWh/anno. E
incentivata = 6.000.000 per 1,0
= 6.000.000 kWh/anno. CAPEX =
800 per 5000 = 4.000.000 EUR.
Ricavo FER X = 6.000.000 per
0,080 = 480.000 EUR/anno.
Conguaglio GSE = 6.000.000 per
(0,080 meno 0,070) = 60.000
EUR/anno. Ricavo merchant =
6.000.000 per 0,070 = 420.000
EUR/anno. Costi = 15 per 5000 =
75.000 EUR/anno. Margine =
480.000 meno 75.000 = 405.000
EUR/anno. Annualita 20 anni al 5
per cento = 12,4622103425. VAN =
meno 4.000.000 piu 405.000 per
12,4622103425 = 1.047.195,19 EUR.
TIR = 7,92 per cento. Payback =
10 anni (cumulato anno 9 =
3.645.000 sotto CAPEX, anno 10 =
4.050.000 sopra CAPEX; frazionale
9,88 anni). Breakeven strike =
0,0660 EUR/kWh (66,00 EUR/MWh,
sopra il pavimento 65 EUR/MWh).
Breakeven produzione specifica =
989,93 kWh/kWp/anno. CO2 evitata
= 6.000.000 per 0,25 diviso 1000
= 1.500 t/anno. Verdetto
CONVIENTE (il VAN 1.047.195,19
resta sopra il 10 per cento del
CAPEX, quindi CONVIENTE per la
regola del brief).
Scenari: base potenza 5000 kWp,
E immessa 6.000.000 kWh, E
incentivata 6.000.000 kWh,
ricavo FER X 480.000, conguaglio
60.000, ricavo merchant 420.000,
costi 75.000, margine 405.000,
VAN 1.047.195,19, TIR 7,92 per
cento, payback 10 anni,
breakeven strike 0,0660,
breakeven produzione specifica
989,93, CONVIENTE; strike 0,065
EUR/kWh al pavimento (ricavo
FER X 390.000, conguaglio meno
30.000, margine 315.000, VAN
meno 74.403,74, TIR 4,78 per
cento, payback 13 anni,
breakeven strike 0,0660,
breakeven produzione specifica
1.218,37, MARGINALE); strike
0,095 EUR/kWh al tetto (ricavo
FER X 570.000, conguaglio
150.000, margine 495.000, VAN
2.168.794,12, TIR 10,78 per
cento, payback 9 anni, breakeven
strike 0,0660, breakeven
produzione specifica 833,62,
CONVIENTE); prezzo di mercato
0,090 EUR/kWh sopra lo strike
(ricavo FER X IDENTICO 480.000,
conguaglio meno 60.000, ricavo
merchant 540.000, margine
405.000, VAN IDENTICO
1.047.195,19, TIR 7,92 per cento,
payback 10 anni, CONVIENTE:
dimostra il CfD bidirezionale);
CAPEX 1000 EUR/kWp (CAPEX
5.000.000 EUR, VAN 47.195,19,
TIR 5,11 per cento, payback 13
anni, breakeven strike 0,0794,
breakeven produzione specifica
1.190,53, MARGINALE); tasso 8 per
cento (VAN meno 23.650,30, TIR
7,92 per cento, payback 10 anni,
breakeven strike 0,0804,
breakeven produzione specifica
1.206,02, MARGINALE).
Confronto: FER X ricavo 480.000
contro PPA fisico 450.000 contro
merchant 420.000, margine FER X
405.000 contro PPA 375.000
contro merchant 345.000, VAN
FER X 1.047.195,19 contro PPA
673.328,88 contro merchant
299.462,57, TIR FER X 7,92 per
cento contro PPA 6,91 per cento
contro merchant 5,87 per cento,
payback FER X 10 anni contro PPA
11 anni contro merchant 12 anni,
FER X e PPA CONVIENTE, merchant
MARGINALE.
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
produzione specifica o vita sono
zero. Produzione, prezzi e quota
medi annui costanti,
SEMPLIFICAZIONE DICHIARATA; i
flussi sono solo sugli anni di
vita utile, SEMPLIFICAZIONE
DICHIARATA. Il CfD dura 20 anni
e la vita utile e il parametro
della scheda, SEMPLIFICAZIONE
DICHIARATA. La CO2 evitata e kWh
per fattore CO2 diviso 1000,
SEMPLIFICAZIONE DICHIARATA (il
fattore 0,25 dipende da fonte,
ora e stagione). Lo strike e un
PARAMETRO: per il FV sopra 1 MW
il prezzo di esercizio e 80
EUR/MWh, con tetto 95 e
pavimento 65, piu 27 EUR/MWh per
la sostituzione amianto e piu 10
EUR/MWh per specchi d'acqua; il
prezzo per l'accesso diretto fino
a 1 MW e fissato da ARERA ed e
in attesa. La TIR azzera il VAN
a CAPEX fissato (il CAPEX non
viene ricalcolato al variare del
tasso). Verdetto principale:
CONVIENTE.
Verdetto: NON_CALCOLABILE se il
margine annuo e zero o negativo
oppure se potenza, produzione
specifica o vita sono zero oppure
se un input e degenere (potenza
negativa, produzione specifica
negativa, strike negativo, prezzo
di mercato negativo, quota
incentivata negativa o sopra 1,
O&M negativo, CAPEX unitario
negativo, vita negativa o non
intera, tasso negativo, tolleranza
negativa o sopra 1); altrimenti
CONVIENTE se il VAN e maggiore
di tolleranza per CAPEX,
MARGINALE se il valore assoluto
del VAN e minore o uguale a
tolleranza per CAPEX,
NON_CONVIENTE altrimenti.
La vita zero NON e degenere per
la validazione numerica: da VAN
meno CAPEX, TIR None, payback
None e verdetto NON_CALCOLABILE
per la guard degenere esplicita
(la vita negativa resta degenere).
La potenza zero NON e degenere
per la validazione numerica: da
energia zero, ricavo zero,
margine zero, CAPEX zero, VAN
zero e verdetto NON_CALCOLABILE.
Il CAPEX zero NON e degenere: da
VAN 5.047.195,19, TIR None,
payback 0 e verdetto CONVIENTE.
Lo strike zero NON e degenere:
da ricavo zero, margine meno
75.000, VAN meno 4.934.665,78 e
verdetto NON_CALCOLABILE. Il
prezzo di mercato zero NON e
degenere: il ricavo FER X resta
480.000, il VAN e 1.047.195,19 e
il verdetto e CONVIENTE.
Casi limite: potenza zero
(energia zero, margine zero,
CAPEX zero, VAN zero,
NON_CALCOLABILE); strike zero
(ricavo zero, margine meno
75.000, VAN meno 4.934.665,78,
NON_CALCOLABILE); prezzo di
mercato zero (ricavo FER X
480.000, VAN 1.047.195,19,
CONVIENTE, identico alla base);
CAPEX zero (VAN 5.047.195,19,
TIR None, payback 0, CONVIENTE);
vita zero (VAN meno 4.000.000,
TIR None, payback None,
NON_CALCOLABILE); tasso zero
(VAN 4.100.000, CONVIENTE);
produzione specifica zero
(margine meno 75.000, VAN meno
4.934.665,78, NON_CALCOLABILE);
O&M 96 EUR/kWp/anno (margine
zero, VAN meno 4.000.000,
NON_CALCOLABILE).
Distinzione esplicita: qui SOLO
il FER X del GSE, un contratto
per differenza bidirezionale di
20 anni sull'energia incentivata,
NIENTE incentivo in conto
capitale (contributo una tantum
sul CAPEX, non un ricavo annuo
per kWh), NIENTE prezzo massimo
tra zonale e minimo garantito
(la scheda RID copre il ritiro
dedicato: qui il ricavo NON
dipende dal prezzo di mercato),
NIENTE scambio sul posto
(compensazione tra energia
immessa e prelevata, non vendita
dell'energia incentivata: qui si
vende tutta l'energia
incentivata), NIENTE tariffa
premio per l'energia condivisa
(la scheda CER copre la
condivisione virtuale e la
tariffa premio: qui il beneficio
e lo strike ventennale, non un
premio), NIENTE vendita a prezzo
fisso bilaterale senza GSE (la
scheda del PPA fisico e solo un
termine di paragone, non il
meccanismo di questa scheda),
NIENTE VPPA (contratto virtuale
senza consegna fisica, non un
CfD del GSE), NIENTE certificato
di origine (titolo negoziabile
sul mercato, non prezzo di
esercizio: la scheda GO copre le
Garanzie di Origine; qui il
beneficio e il ricavo allo strike,
non un titolo), NIENTE Conto
Termico (contributo per il
calore, non per l'elettricita:
la scheda del Conto Termico copre
il calore; qui si misura
elettricita immessa, non calore),
NIENTE detrazione fiscale (sconto
in dichiarazione dei redditi, non
ricavo del GSE: la scheda
Ecobonus copre lo sconto fiscale;
qui il beneficio e il ricavo di
vendita, non una detrazione).
"""

import ast
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from w916_helpers import (
        demo_calcoli,
        mh911_alternativa,
        mh911_annuity,
        mh911_be_produzione,
        mh911_be_strike,
        mh911_be_strike_mwh,
        mh911_calcola,
        mh911_capex,
        mh911_co2,
        mh911_confronto,
        mh911_conguaglio,
        mh911_costi,
        mh911_csv,
        mh911_demo,
        mh911_demo_calcoli,
        mh911_durata,
        mh911_e_immessa,
        mh911_e_incentivata,
        mh911_fraz,
        mh911_intero,
        mh911_margine,
        mh911_nneg,
        mh911_num,
        mh911_payback,
        mh911_payback_fraz,
        mh911_pos,
        mh911_ricavo_ferx,
        mh911_ricavo_merchant,
        mh911_scenario,
        mh911_sensibilita,
        mh911_tir,
        mh911_valida,
        mh911_van,
        mh911_verdetto,
    )
except ModuleNotFoundError:
    import importlib.util as _ilu
    _hf = os.path.expanduser(
        "~/workspace/goals/energy-analyst-dashboard-qa-bugfix-and-new-features"
        "/hidden_files")
    _spec = _ilu.spec_from_file_location(
        "w916_helpers", os.path.join(_hf, "w916_helpers.py"))
    _mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    demo_calcoli = _mod.demo_calcoli
    mh911_alternativa = _mod.mh911_alternativa
    mh911_annuity = _mod.mh911_annuity
    mh911_be_produzione = _mod.mh911_be_produzione
    mh911_be_strike = _mod.mh911_be_strike
    mh911_be_strike_mwh = _mod.mh911_be_strike_mwh
    mh911_calcola = _mod.mh911_calcola
    mh911_capex = _mod.mh911_capex
    mh911_co2 = _mod.mh911_co2
    mh911_confronto = _mod.mh911_confronto
    mh911_conguaglio = _mod.mh911_conguaglio
    mh911_costi = _mod.mh911_costi
    mh911_csv = _mod.mh911_csv
    mh911_demo = _mod.mh911_demo
    mh911_demo_calcoli = _mod.mh911_demo_calcoli
    mh911_durata = _mod.mh911_durata
    mh911_e_immessa = _mod.mh911_e_immessa
    mh911_e_incentivata = _mod.mh911_e_incentivata
    mh911_fraz = _mod.mh911_fraz
    mh911_intero = _mod.mh911_intero
    mh911_margine = _mod.mh911_margine
    mh911_nneg = _mod.mh911_nneg
    mh911_num = _mod.mh911_num
    mh911_payback = _mod.mh911_payback
    mh911_payback_fraz = _mod.mh911_payback_fraz
    mh911_pos = _mod.mh911_pos
    mh911_ricavo_ferx = _mod.mh911_ricavo_ferx
    mh911_ricavo_merchant = _mod.mh911_ricavo_merchant
    mh911_scenario = _mod.mh911_scenario
    mh911_sensibilita = _mod.mh911_sensibilita
    mh911_tir = _mod.mh911_tir
    mh911_valida = _mod.mh911_valida
    mh911_van = _mod.mh911_van
    mh911_verdetto = _mod.mh911_verdetto

_HERE = os.path.dirname(os.path.abspath(__file__))
_HF_FALLBACK = os.path.expanduser(
    "~/workspace/goals/energy-analyst-dashboard-qa-bugfix-and-new-features"
    "/hidden_files")


def _risolvi(nome):
    p = os.path.join(_HERE, nome)
    if not os.path.exists(p):
        p = os.path.join(_HF_FALLBACK, nome)
    return p


_HELPERS_PATH = _risolvi("w916_helpers.py")
_UI_PATH = _risolvi("w916_ui.py")

# Identificatori della scheda precedente, costruiti
# dinamicamente cosi' che nessun letterale della
# scheda precedente compaia in questo file: i test
# di struttura li usano solo come assertNotIn.
# L'identificatore della scheda NUOVA e invece un
# letterale: la guard dell'apply richiede "tab911"
# in questo file (lezione della scheda precedente:
# la costruzione dinamica faceva fallire l'apply).
_VECCHIO_MH = "mh91" + "0"
_VECCHIO_TAB = "tab91" + "0"
_VECCHIO_ST = "st91" + "0_"
_VECCHIO_SIGLA = "ritiro " + "dedicato"
_NUOVO_TAB = "tab911"
_NUOVO_ST = "st91" + "1_"
_IMP_STREAMLIT = "import " + "streamlit"

# Copia di lavoro del repo usata per il conteggio
# titoli (vedi test conteggio).
_APP_WD = os.path.expanduser(
    "~/workspace/repo-dashboard/Dashboard-data-analist/app.py")

_DEMO_SCALARI = {
    "e_immessa_kwh": 6000000.0,
    "e_incentivata_kwh": 6000000.0,
    "capex_eur": 4000000.0,
    "ricavo_ferx_eur_anno": 480000.0,
    "conguaglio_eur_anno": 60000.0,
    "ricavo_merchant_eur_anno": 420000.0,
    "costi_eur_anno": 75000.0,
    "margine_eur_anno": 405000.0,
    "van_eur": 1047195.1887286967,
    "tir_frazione": 0.07920448906418254,
    "payback_anni": 10,
    "payback_fraz_anni": 9.876543209876543,
    "be_strike_eur_kwh": 0.06599505812712753,
    "be_strike_eur_mwh": 65.99505812712752,
    "be_produzione_kwh_kwp_anno": 989.9258719069127,
    "co2_t_anno": 1500.0,
    "verdetto": "CONVIENTE",
}

_DEMO_INPUT = {
    "potenza_kwp": 5000.0,
    "produzione_specifica": 1200.0,
    "strike_eur_kwh": 0.080,
    "prezzo_mercato_eur_kwh": 0.070,
    "quota_incentivata_frazione": 1.0,
    "om_eur_kwp_anno": 15.0,
    "capex_eur_kwp": 800.0,
    "vita_anni": 20,
    "tasso_frazione": 0.05,
    "tol_frazione": 0.10,
}

_DEMO_SCENARI = [
    {"nome": "Base",
     "potenza_kwp": 5000.0, "produzione_specifica": 1200.0,
     "strike_eur_kwh": 0.080,
     "prezzo_mercato_eur_kwh": 0.070,
     "quota_incentivata_frazione": 1.0,
     "om_eur_kwp_anno": 15.0,
     "capex_eur_kwp": 800.0, "vita_anni": 20,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_immessa_kwh": 6000000.0,
     "e_incentivata_kwh": 6000000.0,
     "capex_eur": 4000000.0,
     "ricavo_ferx_eur_anno": 480000.0,
     "conguaglio_eur_anno": 60000.0,
     "ricavo_merchant_eur_anno": 420000.0,
     "costi_eur_anno": 75000.0, "margine_eur_anno": 405000.0,
     "van_eur": 1047195.1887286967,
     "tir_frazione": 0.07920448906418254,
     "payback_anni": 10,
     "payback_fraz_anni": 9.876543209876543,
     "be_strike_eur_kwh": 0.06599505812712753,
     "be_strike_eur_mwh": 65.99505812712752,
     "be_produzione_kwh_kwp_anno": 989.9258719069127,
     "co2_t_anno": 1500.0,
     "verdetto": "CONVIENTE"},
    {"nome": "Strike 0,065 EUR/kWh",
     "potenza_kwp": 5000.0, "produzione_specifica": 1200.0,
     "strike_eur_kwh": 0.065,
     "prezzo_mercato_eur_kwh": 0.070,
     "quota_incentivata_frazione": 1.0,
     "om_eur_kwp_anno": 15.0,
     "capex_eur_kwp": 800.0, "vita_anni": 20,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_immessa_kwh": 6000000.0,
     "e_incentivata_kwh": 6000000.0,
     "capex_eur": 4000000.0,
     "ricavo_ferx_eur_anno": 390000.0,
     "conguaglio_eur_anno": -30000.0,
     "ricavo_merchant_eur_anno": 420000.0,
     "costi_eur_anno": 75000.0, "margine_eur_anno": 315000.0,
     "van_eur": -74403.74209990259,
     "tir_frazione": 0.04779616363776758,
     "payback_anni": 13,
     "payback_fraz_anni": 12.698412698412698,
     "be_strike_eur_kwh": 0.06599505812712753,
     "be_strike_eur_mwh": 65.99505812712752,
     "be_produzione_kwh_kwp_anno": 1218.370303885431,
     "co2_t_anno": 1500.0,
     "verdetto": "MARGINALE"},
    {"nome": "Strike 0,095 EUR/kWh",
     "potenza_kwp": 5000.0, "produzione_specifica": 1200.0,
     "strike_eur_kwh": 0.095,
     "prezzo_mercato_eur_kwh": 0.070,
     "quota_incentivata_frazione": 1.0,
     "om_eur_kwp_anno": 15.0,
     "capex_eur_kwp": 800.0, "vita_anni": 20,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_immessa_kwh": 6000000.0,
     "e_incentivata_kwh": 6000000.0,
     "capex_eur": 4000000.0,
     "ricavo_ferx_eur_anno": 570000.0,
     "conguaglio_eur_anno": 150000.0,
     "ricavo_merchant_eur_anno": 420000.0,
     "costi_eur_anno": 75000.0, "margine_eur_anno": 495000.0,
     "van_eur": 2168794.119557296,
     "tir_frazione": 0.10777121837762346,
     "payback_anni": 9,
     "payback_fraz_anni": 8.080808080808081,
     "be_strike_eur_kwh": 0.06599505812712753,
     "be_strike_eur_mwh": 65.99505812712752,
     "be_produzione_kwh_kwp_anno": 833.6217868689793,
     "co2_t_anno": 1500.0,
     "verdetto": "CONVIENTE"},
    {"nome": "Prezzo mercato 0,090 EUR/kWh",
     "potenza_kwp": 5000.0, "produzione_specifica": 1200.0,
     "strike_eur_kwh": 0.080,
     "prezzo_mercato_eur_kwh": 0.090,
     "quota_incentivata_frazione": 1.0,
     "om_eur_kwp_anno": 15.0,
     "capex_eur_kwp": 800.0, "vita_anni": 20,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_immessa_kwh": 6000000.0,
     "e_incentivata_kwh": 6000000.0,
     "capex_eur": 4000000.0,
     "ricavo_ferx_eur_anno": 480000.0,
     "conguaglio_eur_anno": -60000.0,
     "ricavo_merchant_eur_anno": 540000.0,
     "costi_eur_anno": 75000.0, "margine_eur_anno": 405000.0,
     "van_eur": 1047195.1887286967,
     "tir_frazione": 0.07920448906418254,
     "payback_anni": 10,
     "payback_fraz_anni": 9.876543209876543,
     "be_strike_eur_kwh": 0.06599505812712753,
     "be_strike_eur_mwh": 65.99505812712752,
     "be_produzione_kwh_kwp_anno": 989.9258719069127,
     "co2_t_anno": 1500.0,
     "verdetto": "CONVIENTE"},
    {"nome": "CAPEX 1000 EUR/kWp",
     "potenza_kwp": 5000.0, "produzione_specifica": 1200.0,
     "strike_eur_kwh": 0.080,
     "prezzo_mercato_eur_kwh": 0.070,
     "quota_incentivata_frazione": 1.0,
     "om_eur_kwp_anno": 15.0,
     "capex_eur_kwp": 1000.0, "vita_anni": 20,
     "tasso_frazione": 0.05, "tol_frazione": 0.10,
     "e_immessa_kwh": 6000000.0,
     "e_incentivata_kwh": 6000000.0,
     "capex_eur": 5000000.0,
     "ricavo_ferx_eur_anno": 480000.0,
     "conguaglio_eur_anno": 60000.0,
     "ricavo_merchant_eur_anno": 420000.0,
     "costi_eur_anno": 75000.0, "margine_eur_anno": 405000.0,
     "van_eur": 47195.18872869667,
     "tir_frazione": 0.051110678812886765,
     "payback_anni": 13,
     "payback_fraz_anni": 12.345679012345679,
     "be_strike_eur_kwh": 0.0793688226589094,
     "be_strike_eur_mwh": 79.36882265890941,
     "be_produzione_kwh_kwp_anno": 1190.532339883641,
     "co2_t_anno": 1500.0,
     "verdetto": "MARGINALE"},
    {"nome": "Tasso 8 %",
     "potenza_kwp": 5000.0, "produzione_specifica": 1200.0,
     "strike_eur_kwh": 0.080,
     "prezzo_mercato_eur_kwh": 0.070,
     "quota_incentivata_frazione": 1.0,
     "om_eur_kwp_anno": 15.0,
     "capex_eur_kwp": 800.0, "vita_anni": 20,
     "tasso_frazione": 0.08, "tol_frazione": 0.10,
     "e_immessa_kwh": 6000000.0,
     "e_incentivata_kwh": 6000000.0,
     "capex_eur": 4000000.0,
     "ricavo_ferx_eur_anno": 480000.0,
     "conguaglio_eur_anno": 60000.0,
     "ricavo_merchant_eur_anno": 420000.0,
     "costi_eur_anno": 75000.0, "margine_eur_anno": 405000.0,
     "van_eur": -23650.29998303624,
     "tir_frazione": 0.07920448906418254,
     "payback_anni": 10,
     "payback_fraz_anni": 9.876543209876543,
     "be_strike_eur_kwh": 0.08040147254876706,
     "be_strike_eur_mwh": 80.40147254876706,
     "be_produzione_kwh_kwp_anno": 1206.022088231506,
     "co2_t_anno": 1500.0,
     "verdetto": "MARGINALE"},
]

_DEMO_CONFRONTO = {
    "ferx": {
        "nome": "FER X", "e_incentivata_kwh": 6000000.0,
        "prezzo_unitario_eur_kwh": 0.080,
        "conguaglio_eur_anno": 60000.0,
        "ricavo_eur_anno": 480000.0,
        "costi_eur_anno": 75000.0, "capex_eur": 4000000.0,
        "margine_eur_anno": 405000.0,
        "van_eur": 1047195.1887286967,
        "tir_frazione": 0.07920448906418254,
        "payback_anni": 10,
        "payback_fraz_anni": 9.876543209876543,
        "verdetto": "CONVIENTE"},
    "ppa": {
        "nome": "PPA fisico", "e_incentivata_kwh": 6000000.0,
        "prezzo_unitario_eur_kwh": 0.075,
        "conguaglio_eur_anno": None,
        "ricavo_eur_anno": 450000.0,
        "costi_eur_anno": 75000.0, "capex_eur": 4000000.0,
        "margine_eur_anno": 375000.0,
        "van_eur": 673328.8784524966,
        "tir_frazione": 0.06912233610347801,
        "payback_anni": 11,
        "payback_fraz_anni": 10.666666666666666,
        "verdetto": "CONVIENTE"},
    "merchant": {
        "nome": "Merchant", "e_incentivata_kwh": 6000000.0,
        "prezzo_unitario_eur_kwh": 0.070,
        "conguaglio_eur_anno": None,
        "ricavo_eur_anno": 420000.0,
        "costi_eur_anno": 75000.0, "capex_eur": 4000000.0,
        "margine_eur_anno": 345000.0,
        "van_eur": 299462.5681762975,
        "tir_frazione": 0.058676268195307954,
        "payback_anni": 12,
        "payback_fraz_anni": 11.594202898550723,
        "verdetto": "MARGINALE"},
}

_ORDINE_VALIDA = (
    "potenza_kwp", "produzione_specifica",
    "strike_eur_kwh", "prezzo_mercato_eur_kwh",
    "quota_incentivata_frazione", "om_eur_kwp_anno",
    "capex_eur_kwp", "vita_anni", "tasso_frazione",
    "tol_frazione")


def _demo_kwargs(**over):
    kw = dict(mh911_demo())
    kw.update(over)
    return kw


def _rel(a, b):
    return abs(a - b) / max(1.0, abs(b))

class TestValidatori(unittest.TestCase):
    def test_num_accetta_int_float(self):
        self.assertEqual(mh911_num(3, "x"), 3.0)
        self.assertEqual(mh911_num(2.5, "x"), 2.5)

    def test_num_rifiuta_bool_stringa_nan_inf(self):
        for cattivo in (True, "3", float("nan"), float("inf"), None):
            with self.assertRaises(ValueError):
                mh911_num(cattivo, "x")

    def test_nneg_zero_ok_negativo_no(self):
        self.assertEqual(mh911_nneg(0, "x"), 0.0)
        with self.assertRaises(ValueError):
            mh911_nneg(-0.1, "x")

    def test_pos_zero_no_negativo_no(self):
        with self.assertRaises(ValueError):
            mh911_pos(0, "x")
        with self.assertRaises(ValueError):
            mh911_pos(-1, "x")
        self.assertEqual(mh911_pos(3, "x"), 3.0)

    def test_fraz_bordi(self):
        self.assertEqual(mh911_fraz(0, "x"), 0.0)
        self.assertEqual(mh911_fraz(1, "x"), 1.0)
        self.assertEqual(mh911_fraz(0.5, "x"), 0.5)
        with self.assertRaises(ValueError):
            mh911_fraz(-0.01, "x")
        with self.assertRaises(ValueError):
            mh911_fraz(1.01, "x")

    def test_durata_bordi(self):
        self.assertEqual(mh911_durata(0, "x"), 0)
        self.assertEqual(mh911_durata(20, "x"), 20)
        self.assertEqual(mh911_durata(20.0, "x"), 20)
        with self.assertRaises(ValueError):
            mh911_durata(-1, "x")
        with self.assertRaises(ValueError):
            mh911_durata(2.5, "x")
        with self.assertRaises(ValueError):
            mh911_durata(float("nan"), "x")

    def test_intero_bordi(self):
        self.assertEqual(mh911_intero(0, "x"), 0)
        self.assertEqual(mh911_intero(10, "x"), 10)
        self.assertEqual(mh911_intero(10.0, "x"), 10)
        with self.assertRaises(ValueError):
            mh911_intero(-1, "x")
        with self.assertRaises(ValueError):
            mh911_intero(2.5, "x")
        with self.assertRaises(ValueError):
            mh911_intero(float("nan"), "x")


class TestFisica(unittest.TestCase):
    def test_e_immessa(self):
        self.assertEqual(mh911_e_immessa(5000.0, 1200.0), 6000000.0)
        self.assertEqual(mh911_e_immessa(0.0, 1200.0), 0.0)
        self.assertEqual(mh911_e_immessa(5000.0, 0.0), 0.0)
        self.assertEqual(mh911_e_immessa(5000.0, 1500.0), 7500000.0)
        self.assertEqual(mh911_e_immessa(1000.0, 1200.0), 1200000.0)
        with self.assertRaises(ValueError):
            mh911_e_immessa(-1.0, 1200.0)
        with self.assertRaises(ValueError):
            mh911_e_immessa(5000.0, -1.0)

    def test_e_incentivata(self):
        self.assertEqual(mh911_e_incentivata(6000000.0, 1.0), 6000000.0)
        self.assertEqual(mh911_e_incentivata(6000000.0, 0.5), 3000000.0)
        self.assertEqual(mh911_e_incentivata(6000000.0, 0.0), 0.0)
        self.assertEqual(mh911_e_incentivata(0.0, 1.0), 0.0)
        with self.assertRaises(ValueError):
            mh911_e_incentivata(6000000.0, 1.01)
        with self.assertRaises(ValueError):
            mh911_e_incentivata(6000000.0, -0.01)
        with self.assertRaises(ValueError):
            mh911_e_incentivata(-1.0, 1.0)

    def test_capex(self):
        self.assertEqual(mh911_capex(5000.0, 800.0), 4000000.0)
        self.assertEqual(mh911_capex(5000.0, 1000.0), 5000000.0)
        self.assertEqual(mh911_capex(0.0, 800.0), 0.0)
        self.assertEqual(mh911_capex(5000.0, 0.0), 0.0)
        self.assertEqual(mh911_capex(1000.0, 800.0), 800000.0)
        with self.assertRaises(ValueError):
            mh911_capex(-1.0, 800.0)
        with self.assertRaises(ValueError):
            mh911_capex(5000.0, -1.0)

    def test_ricavo_ferx(self):
        self.assertEqual(mh911_ricavo_ferx(6000000.0, 0.080), 480000.0)
        self.assertEqual(mh911_ricavo_ferx(6000000.0, 0.065), 390000.0)
        self.assertEqual(mh911_ricavo_ferx(6000000.0, 0.095), 570000.0)
        self.assertEqual(mh911_ricavo_ferx(6000000.0, 0.0), 0.0)
        self.assertEqual(mh911_ricavo_ferx(0.0, 0.080), 0.0)
        with self.assertRaises(ValueError):
            mh911_ricavo_ferx(-1.0, 0.080)
        with self.assertRaises(ValueError):
            mh911_ricavo_ferx(6000000.0, -0.01)

    def test_conguaglio(self):
        self.assertAlmostEqual(
            mh911_conguaglio(6000000.0, 0.080, 0.070), 60000.0, places=2)
        self.assertAlmostEqual(
            mh911_conguaglio(6000000.0, 0.080, 0.090), -60000.0)
        self.assertAlmostEqual(
            mh911_conguaglio(6000000.0, 0.080, 0.0), 480000.0, places=2)
        self.assertAlmostEqual(
            mh911_conguaglio(6000000.0, 0.0, 0.070), -420000.0)
        self.assertAlmostEqual(
            mh911_conguaglio(6000000.0, 0.065, 0.070), -30000.0)
        self.assertAlmostEqual(
            mh911_conguaglio(6000000.0, 0.095, 0.070), 150000.0)
        self.assertEqual(mh911_conguaglio(0.0, 0.080, 0.070), 0.0)
        with self.assertRaises(ValueError):
            mh911_conguaglio(-1.0, 0.080, 0.070)
        with self.assertRaises(ValueError):
            mh911_conguaglio(6000000.0, -0.01, 0.070)
        with self.assertRaises(ValueError):
            mh911_conguaglio(6000000.0, 0.080, -0.01)

    def test_ricavo_merchant(self):
        self.assertAlmostEqual(
            mh911_ricavo_merchant(6000000.0, 0.070), 420000.0, places=2)
        self.assertAlmostEqual(
            mh911_ricavo_merchant(6000000.0, 0.090), 540000.0, places=2)
        self.assertEqual(mh911_ricavo_merchant(6000000.0, 0.0), 0.0)
        self.assertEqual(mh911_ricavo_merchant(0.0, 0.070), 0.0)
        with self.assertRaises(ValueError):
            mh911_ricavo_merchant(-1.0, 0.070)
        with self.assertRaises(ValueError):
            mh911_ricavo_merchant(6000000.0, -0.01)

    def test_costi(self):
        self.assertEqual(mh911_costi(15.0, 5000.0), 75000.0)
        self.assertEqual(mh911_costi(0.0, 5000.0), 0.0)
        self.assertEqual(mh911_costi(96.0, 5000.0), 480000.0)
        self.assertEqual(mh911_costi(15.0, 0.0), 0.0)
        self.assertEqual(mh911_costi(15.0, 1000.0), 15000.0)
        self.assertEqual(mh911_costi(50.0, 5000.0), 250000.0)
        with self.assertRaises(ValueError):
            mh911_costi(-1.0, 5000.0)
        with self.assertRaises(ValueError):
            mh911_costi(15.0, -1.0)

    def test_margine(self):
        self.assertEqual(mh911_margine(480000.0, 75000.0), 405000.0)
        self.assertEqual(mh911_margine(390000.0, 75000.0), 315000.0)
        self.assertEqual(mh911_margine(570000.0, 75000.0), 495000.0)
        self.assertEqual(mh911_margine(0.0, 75000.0), -75000.0)
        self.assertEqual(mh911_margine(480000.0, 480000.0), 0.0)
        self.assertEqual(mh911_margine(0.0, 0.0), 0.0)
        with self.assertRaises(ValueError):
            mh911_margine(-1.0, 75000.0)
        with self.assertRaises(ValueError):
            mh911_margine(480000.0, -1.0)

    def test_annuity(self):
        self.assertAlmostEqual(mh911_annuity(20, 0.05),
                               12.462210342539992, places=9)
        self.assertAlmostEqual(mh911_annuity(20, 0.08),
                               9.818147407449294, places=9)
        self.assertAlmostEqual(mh911_annuity(30, 0.05),
                               15.372451026418378, places=9)
        self.assertEqual(mh911_annuity(20, 0.0), 20.0)
        self.assertEqual(mh911_annuity(0, 0.05), 0.0)
        self.assertEqual(mh911_annuity(0, 0.0), 0.0)
        self.assertAlmostEqual(mh911_annuity(1, 0.05),
                               0.9523809523809523, places=9)
        with self.assertRaises(ValueError):
            mh911_annuity(-1, 0.05)
        with self.assertRaises(ValueError):
            mh911_annuity(2.5, 0.05)

    def test_van(self):
        self.assertAlmostEqual(
            mh911_van(4000000.0, 405000.0, 20, 0.05),
            1047195.1887286967, places=2)
        self.assertAlmostEqual(
            mh911_van(4000000.0, 315000.0, 20, 0.05),
            -74403.74209990259, places=2)
        self.assertAlmostEqual(
            mh911_van(4000000.0, 495000.0, 20, 0.05),
            2168794.119557296, places=2)
        self.assertAlmostEqual(
            mh911_van(5000000.0, 405000.0, 20, 0.05),
            47195.18872869667, places=2)
        self.assertEqual(mh911_van(4000000.0, 405000.0, 0, 0.05),
                         -4000000.0)
        self.assertAlmostEqual(
            mh911_van(0.0, 405000.0, 20, 0.05),
            5047195.188728697, places=2)
        self.assertAlmostEqual(
            mh911_van(4000000.0, 405000.0, 20, 0.0),
            4100000.0, places=2)
        self.assertAlmostEqual(
            mh911_van(4000000.0, -75000.0, 20, 0.05),
            -4934665.7756905, places=2)
        self.assertEqual(mh911_van(0.0, 0.0, 20, 0.05), 0.0)

    def test_tir(self):
        self.assertAlmostEqual(
            mh911_tir(4000000.0, 405000.0, 20),
            0.07920448906418254, places=4)
        self.assertAlmostEqual(
            mh911_tir(4000000.0, 315000.0, 20),
            0.04779616363776758, places=4)
        self.assertAlmostEqual(
            mh911_tir(4000000.0, 495000.0, 20),
            0.10777121837762346, places=4)
        self.assertAlmostEqual(
            mh911_tir(5000000.0, 405000.0, 20),
            0.051110678812886765, places=4)
        self.assertAlmostEqual(
            mh911_tir(4000000.0, 375000.0, 20),
            0.06912233610347801, places=4)
        self.assertAlmostEqual(
            mh911_tir(4000000.0, 345000.0, 20),
            0.058676268195307954, places=4)
        self.assertIsNone(mh911_tir(0.0, 405000.0, 20))
        self.assertIsNone(mh911_tir(4000000.0, 0.0, 20))
        self.assertIsNone(mh911_tir(4000000.0, -75000.0, 20))
        self.assertIsNone(mh911_tir(4000000.0, 405000.0, 0))
        # Alla TIR il VAN a CAPEX fissato e zero.
        tir = mh911_tir(4000000.0, 405000.0, 20)
        self.assertAlmostEqual(
            mh911_van(4000000.0, 405000.0, 20, tir),
            0.0, places=2)

    def test_payback(self):
        self.assertEqual(
            mh911_payback(4000000.0, 405000.0, 20), 10)
        self.assertEqual(
            mh911_payback(4000000.0, 315000.0, 20), 13)
        self.assertEqual(
            mh911_payback(4000000.0, 495000.0, 20), 9)
        self.assertEqual(
            mh911_payback(5000000.0, 405000.0, 20), 13)
        self.assertEqual(
            mh911_payback(4000000.0, 375000.0, 20), 11)
        self.assertEqual(
            mh911_payback(4000000.0, 345000.0, 20), 12)
        self.assertEqual(mh911_payback(0.0, 405000.0, 20), 0)
        self.assertIsNone(
            mh911_payback(4000000.0, 0.0, 20))
        self.assertIsNone(
            mh911_payback(4000000.0, -75000.0, 20))
        self.assertIsNone(
            mh911_payback(4000000.0, 405000.0, 0))
        # Margine troppo piccolo: mai entro la vita.
        self.assertIsNone(mh911_payback(4000000.0, 10000.0, 20))
        self.assertEqual(mh911_payback(4000000.0, 10000.0, 500),
                         400)

    def test_payback_fraz(self):
        self.assertAlmostEqual(
            mh911_payback_fraz(4000000.0, 405000.0, 20),
            9.876543209876543, places=9)
        self.assertAlmostEqual(
            mh911_payback_fraz(4000000.0, 315000.0, 20),
            12.698412698412698, places=9)
        self.assertAlmostEqual(
            mh911_payback_fraz(4000000.0, 495000.0, 20),
            8.080808080808081, places=9)
        self.assertAlmostEqual(
            mh911_payback_fraz(5000000.0, 405000.0, 20),
            12.345679012345679, places=9)
        self.assertAlmostEqual(
            mh911_payback_fraz(4000000.0, 375000.0, 20),
            10.666666666666666, places=9)
        self.assertAlmostEqual(
            mh911_payback_fraz(4000000.0, 345000.0, 20),
            11.594202898550723, places=9)
        self.assertEqual(
            mh911_payback_fraz(0.0, 405000.0, 20), 0.0)
        self.assertIsNone(
            mh911_payback_fraz(4000000.0, 0.0, 20))
        self.assertIsNone(
            mh911_payback_fraz(4000000.0, -75000.0, 20))
        self.assertIsNone(
            mh911_payback_fraz(4000000.0, 405000.0, 0))
        # Payback mai raggiunto entro la vita:
        # frazionale None (formula legata a t).
        self.assertIsNone(
            mh911_payback_fraz(4000000.0, 10000.0, 20))

    def test_be_strike(self):
        self.assertAlmostEqual(
            mh911_be_strike(4000000.0, 75000.0, 6000000.0,
                            20, 0.05),
            0.06599505812712753, places=4)
        self.assertAlmostEqual(
            mh911_be_strike(4000000.0, 75000.0, 6000000.0,
                            20, 0.08),
            0.08040147254876706, places=4)
        self.assertAlmostEqual(
            mh911_be_strike(4000000.0, 480000.0, 6000000.0,
                            20, 0.05),
            0.1334950581271275, places=4)
        self.assertAlmostEqual(
            mh911_be_strike(5000000.0, 75000.0, 6000000.0,
                            20, 0.05),
            0.0793688226589094, places=4)
        self.assertAlmostEqual(
            mh911_be_strike(4000000.0, 75000.0, 6000000.0,
                            20, 0.0),
            0.04583333333333333, places=4)
        self.assertAlmostEqual(
            mh911_be_strike(4000000.0, 75000.0, 6000000.0,
                            30, 0.05),
            0.05586762338685105, places=4)
        self.assertEqual(
            mh911_be_strike(0.0, 75000.0, 6000000.0,
                            20, 0.05),
            0.0125)
        # E incentivata zero: None.
        self.assertIsNone(
            mh911_be_strike(4000000.0, 75000.0, 0.0,
                            20, 0.05))
        # Vita zero: None.
        self.assertIsNone(
            mh911_be_strike(4000000.0, 75000.0, 6000000.0,
                            0, 0.05))
        with self.assertRaises(ValueError):
            mh911_be_strike(-1.0, 75000.0, 6000000.0,
                            20, 0.05)
        # Allo strike di breakeven il VAN e zero.
        bes = mh911_be_strike(4000000.0, 75000.0, 6000000.0,
                              20, 0.05)
        bc = mh911_calcola(
            **_demo_kwargs(strike_eur_kwh=bes))
        self.assertAlmostEqual(bc["van_eur"], 0.0, places=2)

    def test_be_strike_invariante_strike_e_mercato(self):
        # Il breakeven strike e INVARIANTE
        # allo strike corrente e al prezzo di
        # mercato corrente: il ricavo FER X
        # non dipende dal mercato.
        bc0 = demo_calcoli()
        bc = mh911_calcola(
            **_demo_kwargs(strike_eur_kwh=0.065))
        self.assertEqual(bc["be_strike_eur_kwh"],
                         bc0["be_strike_eur_kwh"])
        self.assertAlmostEqual(
            bc["be_strike_eur_kwh"], 0.0660, places=4)
        bc = mh911_calcola(
            **_demo_kwargs(strike_eur_kwh=0.095))
        self.assertEqual(bc["be_strike_eur_kwh"],
                         bc0["be_strike_eur_kwh"])
        bc = mh911_calcola(
            **_demo_kwargs(prezzo_mercato_eur_kwh=0.09))
        self.assertEqual(bc["be_strike_eur_kwh"],
                         bc0["be_strike_eur_kwh"])
        self.assertEqual(bc["van_eur"], bc0["van_eur"])
        self.assertEqual(bc["ricavo_ferx_eur_anno"],
                         bc0["ricavo_ferx_eur_anno"])

    def test_be_strike_mwh(self):
        self.assertAlmostEqual(
            mh911_be_strike_mwh(0.06599505812712753),
            65.99505812712752, places=2)
        self.assertAlmostEqual(
            mh911_be_strike_mwh(0.08040147254876706),
            80.40147254876706, places=2)
        self.assertEqual(mh911_be_strike_mwh(0.0), 0.0)
        self.assertIsNone(mh911_be_strike_mwh(None))
        with self.assertRaises(ValueError):
            mh911_be_strike_mwh(-0.01)

    def test_be_produzione(self):
        self.assertAlmostEqual(
            mh911_be_produzione(4000000.0, 75000.0, 0.080,
                                5000.0, 20, 0.05),
            989.9258719069127, places=2)
        self.assertAlmostEqual(
            mh911_be_produzione(4000000.0, 75000.0, 0.065,
                                5000.0, 20, 0.05),
            1218.370303885431, places=2)
        self.assertAlmostEqual(
            mh911_be_produzione(4000000.0, 75000.0, 0.095,
                                5000.0, 20, 0.05),
            833.6217868689793, places=2)
        self.assertAlmostEqual(
            mh911_be_produzione(5000000.0, 75000.0, 0.080,
                                5000.0, 20, 0.05),
            1190.532339883641, places=2)
        self.assertAlmostEqual(
            mh911_be_produzione(4000000.0, 75000.0, 0.080,
                                5000.0, 20, 0.08),
            1206.022088231506, places=2)
        self.assertAlmostEqual(
            mh911_be_produzione(4000000.0, 75000.0, 0.080,
                                5000.0, 20, 0.0),
            687.5, places=2)
        self.assertAlmostEqual(
            mh911_be_produzione(0.0, 75000.0, 0.080,
                                5000.0, 20, 0.05),
            187.5, places=2)
        self.assertAlmostEqual(
            mh911_be_produzione(4000000.0, 480000.0, 0.080,
                                5000.0, 20, 0.05),
            2002.4258719069128, places=2)
        # Strike zero: None.
        self.assertIsNone(
            mh911_be_produzione(4000000.0, 75000.0, 0.0,
                                5000.0, 20, 0.05))
        # Potenza zero: None.
        self.assertIsNone(
            mh911_be_produzione(4000000.0, 75000.0, 0.080,
                                0.0, 20, 0.05))
        # Vita zero: None.
        self.assertIsNone(
            mh911_be_produzione(4000000.0, 75000.0, 0.080,
                                5000.0, 0, 0.05))
        with self.assertRaises(ValueError):
            mh911_be_produzione(-1.0, 75000.0, 0.080,
                                5000.0, 20, 0.05)
        # Alla produzione di breakeven il VAN e zero.
        bep = mh911_be_produzione(4000000.0, 75000.0, 0.080,
                                  5000.0, 20, 0.05)
        bc = mh911_calcola(
            **_demo_kwargs(produzione_specifica=bep))
        self.assertAlmostEqual(bc["van_eur"], 0.0, places=2)

    def test_be_produzione_invariante_produzione_corrente(self):
        # Il breakeven produzione specifica e
        # INVARIANTE alla produzione specifica
        # corrente.
        bc0 = demo_calcoli()
        bc = mh911_calcola(
            **_demo_kwargs(produzione_specifica=1500.0))
        self.assertEqual(bc["be_produzione_kwh_kwp_anno"],
                         bc0["be_produzione_kwh_kwp_anno"])
        self.assertAlmostEqual(
            bc["be_produzione_kwh_kwp_anno"], 989.93,
            places=2)

    def test_co2(self):
        self.assertEqual(mh911_co2(6000000.0), 1500.0)
        self.assertEqual(mh911_co2(0.0), 0.0)
        self.assertEqual(mh911_co2(7500000.0), 1875.0)
        self.assertEqual(mh911_co2(1200000.0), 300.0)
        self.assertEqual(mh911_co2(1000.0), 0.25)
        with self.assertRaises(ValueError):
            mh911_co2(-1.0)

    def test_scenario_singolo(self):
        s = mh911_scenario("Strike 0,065 EUR/kWh",
                           mh911_demo(),
                           {"strike_eur_kwh": 0.065})
        self.assertEqual(s["nome"], "Strike 0,065 EUR/kWh")
        self.assertEqual(s["strike_eur_kwh"], 0.065)
        self.assertAlmostEqual(s["van_eur"], -74403.74,
                               places=2)
        self.assertEqual(s["verdetto"], "MARGINALE")
        self.assertAlmostEqual(s["be_strike_eur_kwh"],
                               0.0660, places=4)
        self.assertAlmostEqual(
            s["be_produzione_kwh_kwp_anno"], 1218.37,
            places=2)
        s = mh911_scenario("Strike 0,095 EUR/kWh",
                           mh911_demo(),
                           {"strike_eur_kwh": 0.095})
        self.assertAlmostEqual(s["van_eur"], 2168794.12,
                               places=2)
        self.assertEqual(s["payback_anni"], 9)
        self.assertAlmostEqual(
            s["be_produzione_kwh_kwp_anno"], 833.62,
            places=2)
        self.assertEqual(s["verdetto"], "CONVIENTE")
        s = mh911_scenario("Prezzo mercato 0,090 EUR/kWh",
                           mh911_demo(),
                           {"prezzo_mercato_eur_kwh": 0.09})
        self.assertAlmostEqual(s["van_eur"], 1047195.19,
                               places=2)
        self.assertEqual(s["ricavo_ferx_eur_anno"], 480000.0)
        self.assertAlmostEqual(s["conguaglio_eur_anno"], -60000.0,
                               places=2)
        self.assertEqual(s["ricavo_merchant_eur_anno"], 540000.0)
        self.assertEqual(s["verdetto"], "CONVIENTE")
        s = mh911_scenario("CAPEX 1000 EUR/kWp", mh911_demo(),
                           {"capex_eur_kwp": 1000.0})
        self.assertAlmostEqual(s["van_eur"], 47195.19,
                               places=2)
        self.assertEqual(s["be_strike_eur_kwh"], 0.0793688226589094)
        self.assertEqual(s["verdetto"], "MARGINALE")
        s = mh911_scenario("Tasso 8 %", mh911_demo(),
                           {"tasso_frazione": 0.08})
        self.assertAlmostEqual(s["van_eur"], -23650.30,
                               places=2)
        self.assertEqual(s["verdetto"], "MARGINALE")
        with self.assertRaises(ValueError):
            mh911_scenario("", mh911_demo(),
                           {"strike_eur_kwh": 0.065})
        with self.assertRaises(ValueError):
            mh911_scenario("X", mh911_demo(),
                           {"vita_anni": -1})

    def test_alternativa_singola(self):
        a = mh911_alternativa("FER X", 6000000.0, 0.080,
                              75000.0, 4000000.0, 20, 0.05, 0.10,
                              False, 0.070)
        self.assertEqual(a["nome"], "FER X")
        self.assertEqual(a["ricavo_eur_anno"], 480000.0)
        self.assertAlmostEqual(a["conguaglio_eur_anno"], 60000.0,
                               places=2)
        self.assertEqual(a["margine_eur_anno"], 405000.0)
        self.assertAlmostEqual(a["van_eur"], 1047195.19, places=2)
        self.assertEqual(a["verdetto"], "CONVIENTE")
        a = mh911_alternativa("PPA fisico", 6000000.0, 0.075,
                              75000.0, 4000000.0, 20, 0.05,
                              0.10)
        self.assertEqual(a["ricavo_eur_anno"], 450000.0)
        self.assertIsNone(a["conguaglio_eur_anno"])
        self.assertEqual(a["margine_eur_anno"], 375000.0)
        self.assertAlmostEqual(a["van_eur"], 673328.88,
                               places=2)
        self.assertEqual(a["payback_anni"], 11)
        self.assertEqual(a["verdetto"], "CONVIENTE")
        a = mh911_alternativa("Merchant", 6000000.0, 0.070,
                              75000.0, 4000000.0, 20, 0.05,
                              0.10)
        self.assertAlmostEqual(a["ricavo_eur_anno"], 420000.0,
                               places=2)
        self.assertIsNone(a["conguaglio_eur_anno"])
        self.assertAlmostEqual(a["margine_eur_anno"], 345000.0,
                               places=2)
        self.assertAlmostEqual(a["van_eur"], 299462.57,
                               places=2)
        self.assertEqual(a["payback_anni"], 12)
        self.assertEqual(a["verdetto"], "MARGINALE")
        with self.assertRaises(ValueError):
            mh911_alternativa("", 6000000.0, 0.080,
                              75000.0, 4000000.0, 20, 0.05, 0.10)
        with self.assertRaises(ValueError):
            mh911_alternativa("FER X", 6000000.0, 0.080,
                              75000.0, 4000000.0, 20, 0.05, 0.10,
                              degenere="si")

    def test_confronto_formule(self):
        ferx = mh911_alternativa("FER X", 6000000.0, 0.080,
                                 75000.0, 4000000.0, 20,
                                 0.05, 0.10, False, 0.070)
        ppa = mh911_alternativa("PPA fisico", 6000000.0,
                                0.075, 75000.0, 4000000.0,
                                20, 0.05, 0.10)
        mer = mh911_alternativa("Merchant", 6000000.0,
                                0.070, 75000.0, 4000000.0,
                                20, 0.05, 0.10)
        c = mh911_confronto(ferx, ppa, mer)
        self.assertEqual(c["ferx"]["van_eur"],
                         1047195.1887286967)
        self.assertEqual(c["ppa"]["van_eur"],
                         673328.8784524966)
        self.assertEqual(c["merchant"]["van_eur"],
                         299462.5681762975)
        self.assertEqual(c["ferx"]["verdetto"], "CONVIENTE")
        self.assertEqual(c["ppa"]["verdetto"], "CONVIENTE")
        self.assertEqual(c["merchant"]["verdetto"], "MARGINALE")
        self.assertGreater(c["ferx"]["van_eur"],
                           c["ppa"]["van_eur"])
        self.assertGreater(c["ppa"]["van_eur"],
                           c["merchant"]["van_eur"])
        with self.assertRaises(ValueError):
            mh911_confronto(ppa, ferx, mer)
        with self.assertRaises(ValueError):
            mh911_confronto(ferx, ppa, {"nome": "Altro"})
        with self.assertRaises(ValueError):
            mh911_confronto(ferx, ppa, dict(mer, nome="Altro"))


class TestFinanza(unittest.TestCase):
    def test_verdetto_bordi(self):
        self.assertEqual(
            mh911_verdetto(400000.01, 0.10, 4000000.0, 405000.0),
            "CONVIENTE")
        self.assertEqual(
            mh911_verdetto(400000.0, 0.10, 4000000.0, 405000.0),
            "MARGINALE")
        self.assertEqual(
            mh911_verdetto(1047195.19, 0.10, 4000000.0, 405000.0),
            "CONVIENTE")
        self.assertEqual(
            mh911_verdetto(0.0, 0.10, 4000000.0, 405000.0),
            "MARGINALE")
        self.assertEqual(
            mh911_verdetto(-400000.0, 0.10, 4000000.0, 405000.0),
            "MARGINALE")
        self.assertEqual(
            mh911_verdetto(-400000.01, 0.10, 4000000.0, 405000.0),
            "NON_CONVIENTE")
        self.assertEqual(
            mh911_verdetto(-74403.74, 0.10, 4000000.0, 315000.0),
            "MARGINALE")
        # Con tolleranza zero ogni VAN positivo e
        # CONVIENTE (soglia zero) e ogni VAN
        # negativo e NON_CONVIENTE.
        self.assertEqual(
            mh911_verdetto(1047195.19, 0.0, 4000000.0, 405000.0),
            "CONVIENTE")
        self.assertEqual(
            mh911_verdetto(-1.0, 0.0, 4000000.0, 405000.0),
            "NON_CONVIENTE")
        self.assertEqual(
            mh911_verdetto(0.0, 0.0, 4000000.0, 405000.0),
            "MARGINALE")
        with self.assertRaises(ValueError):
            mh911_verdetto(100.0, 1.5, 4000000.0, 405000.0)
        with self.assertRaises(ValueError):
            mh911_verdetto(100.0, 0.10, -1.0, 405000.0)

    def test_verdetto_none_non_calcolabile(self):
        self.assertEqual(
            mh911_verdetto(None, 0.10, 4000000.0, 405000.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh911_verdetto(None, 0.0, 0.0, 405000.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh911_verdetto(100.0, 0.10, 4000000.0, None),
            "NON_CALCOLABILE")

    def test_verdetto_margine_zero_negativo_non_calcolabile(self):
        self.assertEqual(
            mh911_verdetto(-4000000.0, 0.10, 4000000.0, 0.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh911_verdetto(-4934665.78, 0.10, 4000000.0, -75000.0),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh911_verdetto(1047195.19, 0.10, 4000000.0, 405000.0),
            "CONVIENTE")

    def test_verdetto_degenere_flag(self):
        self.assertEqual(
            mh911_verdetto(-4000000.0, 0.10, 4000000.0, 405000.0,
                           True),
            "NON_CALCOLABILE")
        self.assertEqual(
            mh911_verdetto(1047195.19, 0.10, 4000000.0, 405000.0,
                           False),
            "CONVIENTE")
        self.assertEqual(
            mh911_verdetto(0.0, 0.10, 0.0, 0.0, True),
            "NON_CALCOLABILE")

    def test_verdetto_capex_zero(self):
        # Con CAPEX zero la tolleranza non copre
        # nulla: ogni VAN positivo e CONVIENTE,
        # ogni VAN negativo e NON_CONVIENTE.
        self.assertEqual(
            mh911_verdetto(1.0, 0.10, 0.0, 405000.0),
            "CONVIENTE")
        self.assertEqual(
            mh911_verdetto(0.0, 0.10, 0.0, 405000.0),
            "MARGINALE")
        self.assertEqual(
            mh911_verdetto(-1.0, 0.10, 0.0, 405000.0),
            "NON_CONVIENTE")

    def test_valida_demo_ok(self):
        demo = mh911_demo()
        val = mh911_valida(*[demo[k] for k in _ORDINE_VALIDA])
        self.assertTrue(val["valido"])
        self.assertEqual(val["errore"], "")

    def test_valida_vita_zero_ammesso_negativa_no(self):
        demo = mh911_demo()
        val = mh911_valida(*[dict(demo, vita_anni=0)[k]
                             for k in _ORDINE_VALIDA])
        self.assertTrue(val["valido"])
        bc = mh911_calcola(**_demo_kwargs(vita_anni=0))
        self.assertEqual(bc["vita_anni"], 0)
        self.assertAlmostEqual(bc["van_eur"], -4000000.0,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(vita_anni=-1))
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(vita_anni=2.5))

    def test_valida_potenza_zero_ammesso_negativa_no(self):
        demo = mh911_demo()
        val = mh911_valida(*[dict(demo, potenza_kwp=0.0)[k]
                             for k in _ORDINE_VALIDA])
        self.assertTrue(val["valido"])
        bc = mh911_calcola(**_demo_kwargs(potenza_kwp=0.0))
        self.assertEqual(bc["e_immessa_kwh"], 0.0)
        self.assertEqual(bc["e_incentivata_kwh"], 0.0)
        self.assertEqual(bc["capex_eur"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 0.0)
        self.assertEqual(bc["van_eur"], 0.0)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(potenza_kwp=-1.0))

    def test_valida_quota_sopra_uno_no(self):
        with self.assertRaises(ValueError):
            mh911_calcola(
                **_demo_kwargs(quota_incentivata_frazione=1.01))
        with self.assertRaises(ValueError):
            mh911_calcola(
                **_demo_kwargs(quota_incentivata_frazione=-0.01))
        bc = mh911_calcola(
            **_demo_kwargs(quota_incentivata_frazione=0.0))
        self.assertEqual(bc["e_incentivata_kwh"], 0.0)
        self.assertEqual(bc["ricavo_ferx_eur_anno"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], -75000.0)
        self.assertAlmostEqual(bc["van_eur"], -4934665.78,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        self.assertIsNone(bc["be_strike_eur_kwh"])
        self.assertAlmostEqual(
            bc["be_produzione_kwh_kwp_anno"], 989.93,
            places=2)

    def test_valida_tasso_negativo_no_senza_tetto(self):
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(tasso_frazione=-0.01))
        bc = mh911_calcola(**_demo_kwargs(tasso_frazione=0.5))
        self.assertAlmostEqual(bc["van_eur"], -3190243.59,
                               places=2)
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_valida_tolleranza_sopra_uno_no(self):
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(tol_frazione=1.01))
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(tol_frazione=-0.01))
        bc = mh911_calcola(**_demo_kwargs(tol_frazione=0.0))
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_valida_nan_no(self):
        demo = mh911_demo()
        val = mh911_valida(*[dict(demo, tasso_frazione=float("nan"))[k]
                             for k in _ORDINE_VALIDA])
        self.assertFalse(val["valido"])
        self.assertIn("tasso", val["errore"])

    def test_valida_negativi_no(self):
        demo = mh911_demo()
        for chiave in ("produzione_specifica",
                       "strike_eur_kwh",
                       "prezzo_mercato_eur_kwh",
                       "om_eur_kwp_anno", "capex_eur_kwp"):
            with self.subTest(chiave=chiave):
                val = mh911_valida(
                    *[dict(demo, **{chiave: -1.0})[k]
                      for k in _ORDINE_VALIDA])
                self.assertFalse(val["valido"])

    def test_valida_non_interi_no(self):
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(vita_anni=2.5))
        with self.assertRaises(ValueError):
            mh911_calcola(**_demo_kwargs(vita_anni="20"))

    def test_calcola_accetta_dict(self):
        bc = mh911_calcola(mh911_demo())
        self.assertAlmostEqual(bc["van_eur"], 1047195.19,
                               places=2)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_calcola_keyword_vince_su_dict(self):
        bc = mh911_calcola(mh911_demo(),
                           strike_eur_kwh=0.095)
        self.assertAlmostEqual(bc["van_eur"], 2168794.12,
                               places=2)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_calcola_senza_scenari_anti_ricorsione(self):
        bc = mh911_calcola(_scenari=False, **mh911_demo())
        self.assertEqual(bc["scenari"], [])
        self.assertIsNone(bc["scenario_base"])
        self.assertAlmostEqual(bc["van_eur"], 1047195.19,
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
        # Ordinamento: FER X sopra PPA sopra merchant.
        self.assertGreater(bc["confronto"]["ferx"]["van_eur"],
                           bc["confronto"]["ppa"]["van_eur"])
        self.assertGreater(
            bc["confronto"]["ppa"]["van_eur"],
            bc["confronto"]["merchant"]["van_eur"])
        self.assertGreater(
            bc["confronto"]["ferx"]["margine_eur_anno"],
            bc["confronto"]["ppa"]["margine_eur_anno"])
        self.assertGreater(
            bc["confronto"]["ppa"]["margine_eur_anno"],
            bc["confronto"]["merchant"]["margine_eur_anno"])
        self.assertEqual(bc["confronto"]["ferx"]["verdetto"],
                         "CONVIENTE")
        self.assertEqual(bc["confronto"]["ppa"]["verdetto"],
                         "CONVIENTE")
        self.assertEqual(
            bc["confronto"]["merchant"]["verdetto"],
            "MARGINALE")

    def test_demo_verdetto_principale(self):
        bc = demo_calcoli()
        self.assertEqual(bc["verdetto"], "CONVIENTE")
        self.assertGreater(bc["van_eur"], 0.0)
        self.assertGreater(bc["van_eur"], 400000.0)
        self.assertAlmostEqual(bc["tir_frazione"], 0.0792,
                               places=4)
        self.assertAlmostEqual(bc["be_strike_eur_kwh"],
                               0.0660, places=4)
        self.assertAlmostEqual(bc["be_strike_eur_mwh"],
                               66.00, places=2)
        self.assertAlmostEqual(
            bc["be_produzione_kwh_kwp_anno"], 989.93,
            places=2)
        self.assertEqual(bc["scenario_base"]["verdetto"],
                         "CONVIENTE")
        self.assertEqual(bc["payback_anni"], 10)
        self.assertAlmostEqual(bc["co2_t_anno"], 1500.0,
                               places=2)
        # Il VAN positivo e sopra la tolleranza:
        # CONVIENTE, non MARGINALE.
        self.assertGreater(
            abs(bc["van_eur"]),
            bc["tol_frazione"] * bc["capex_eur"])

    def test_coerenza_fisica_e_costi(self):
        bc = demo_calcoli()
        self.assertAlmostEqual(
            bc["e_immessa_kwh"],
            bc["potenza_kwp"] * bc["produzione_specifica"])
        self.assertAlmostEqual(
            bc["e_incentivata_kwh"],
            bc["e_immessa_kwh"]
            * bc["quota_incentivata_frazione"])
        self.assertAlmostEqual(
            bc["capex_eur"],
            bc["capex_eur_kwp"] * bc["potenza_kwp"])
        self.assertAlmostEqual(
            bc["ricavo_ferx_eur_anno"],
            bc["e_incentivata_kwh"]
            * bc["strike_eur_kwh"])
        self.assertAlmostEqual(
            bc["conguaglio_eur_anno"],
            bc["e_incentivata_kwh"]
            * (bc["strike_eur_kwh"]
               - bc["prezzo_mercato_eur_kwh"]))
        self.assertAlmostEqual(
            bc["ricavo_merchant_eur_anno"],
            bc["e_incentivata_kwh"]
            * bc["prezzo_mercato_eur_kwh"])
        self.assertAlmostEqual(
            bc["costi_eur_anno"],
            bc["om_eur_kwp_anno"] * bc["potenza_kwp"])
        self.assertAlmostEqual(
            bc["margine_eur_anno"],
            bc["ricavo_ferx_eur_anno"] - bc["costi_eur_anno"])
        self.assertAlmostEqual(
            bc["van_eur"],
            -bc["capex_eur"] + bc["margine_eur_anno"]
            * mh911_annuity(bc["vita_anni"],
                            bc["tasso_frazione"]))
        self.assertAlmostEqual(
            bc["be_strike_eur_mwh"],
            bc["be_strike_eur_kwh"] * 1000.0)
        self.assertAlmostEqual(
            bc["co2_t_anno"],
            bc["e_incentivata_kwh"] * 0.25 / 1000.0)
        self.assertAlmostEqual(
            bc["payback_fraz_anni"],
            9.0 + (bc["capex_eur"] - 9.0
                    * bc["margine_eur_anno"])
            / bc["margine_eur_anno"])
        conf = bc["confronto"]
        self.assertEqual(conf["ferx"]["van_eur"], bc["van_eur"])
        self.assertEqual(conf["ferx"]["tir_frazione"],
                         bc["tir_frazione"])
        self.assertEqual(conf["ferx"]["payback_anni"],
                         bc["payback_anni"])
        self.assertEqual(conf["ferx"]["verdetto"], bc["verdetto"])
        # Flussi: anno zero meno CAPEX, poi
        # margine per ogni anno di vita utile; il
        # cumulato supera il CAPEX al
        # decimo anno.
        fl = bc["df_flussi"]
        self.assertEqual(len(fl), 21)
        self.assertAlmostEqual(fl["Flusso (EUR)"].iloc[0],
                               -4000000.0, places=2)
        self.assertEqual(fl["Flusso (EUR)"].iloc[1], 405000.0)
        self.assertAlmostEqual(
            fl["Cumulato (EUR)"].iloc[9], -355000.0, places=2)
        self.assertAlmostEqual(
            fl["Cumulato (EUR)"].iloc[10], 50000.0, places=2)
        self.assertAlmostEqual(
            fl["Cumulato (EUR)"].iloc[20], 4100000.0, places=2)
        # Ricavo contro costi: il ricavo FER X
        # meno i costi da il margine, il VAN e
        # positivo e sopra la tolleranza.
        rc = bc["df_ricavo_costi"]
        self.assertEqual(len(rc), 6)
        self.assertAlmostEqual(
            rc["Valore"].iloc[0], 480000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[1], 60000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[2], 420000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[3], 75000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[4], 405000.0, places=2)
        self.assertAlmostEqual(
            rc["Valore"].iloc[5], 1047195.19, places=2)

    def test_scenari_ordinamento_e_invarianza(self):
        bc = demo_calcoli()
        base = bc["scenari"][0]
        # Strike 0,065 al pavimento: VAN
        # negativo dentro la tolleranza,
        # MARGINALE; il breakeven strike e
        # INVARIANTE allo strike corrente.
        self.assertLess(
            bc["scenari"][1]["van_eur"], base["van_eur"])
        self.assertLess(bc["scenari"][1]["van_eur"], 0.0)
        self.assertEqual(bc["scenari"][1]["verdetto"],
                         "MARGINALE")
        self.assertEqual(
            bc["scenari"][1]["be_strike_eur_kwh"],
            base["be_strike_eur_kwh"])
        self.assertEqual(bc["scenari"][1]["payback_anni"], 13)
        self.assertAlmostEqual(
            bc["scenari"][1]["be_produzione_kwh_kwp_anno"],
            1218.37, places=2)
        # Strike 0,095 al tetto: VAN positivo
        # sopra la tolleranza, CONVIENTE; il
        # breakeven strike resta 0,0660.
        self.assertGreater(
            bc["scenari"][2]["van_eur"], base["van_eur"])
        self.assertGreater(bc["scenari"][2]["van_eur"], 400000.0)
        self.assertEqual(bc["scenari"][2]["verdetto"],
                         "CONVIENTE")
        self.assertEqual(
            bc["scenari"][2]["be_strike_eur_kwh"],
            base["be_strike_eur_kwh"])
        self.assertEqual(bc["scenari"][2]["payback_anni"], 9)
        self.assertAlmostEqual(
            bc["scenari"][2]["be_produzione_kwh_kwp_anno"],
            833.62, places=2)
        # Prezzo di mercato 0,090 sopra lo
        # strike: ricavo FER X e VAN IDENTICI
        # alla base (il CfD isola dal mercato),
        # il conguaglio diventa negativo.
        self.assertEqual(bc["scenari"][3]["van_eur"],
                         base["van_eur"])
        self.assertEqual(
            bc["scenari"][3]["ricavo_ferx_eur_anno"],
            base["ricavo_ferx_eur_anno"])
        self.assertAlmostEqual(
            bc["scenari"][3]["conguaglio_eur_anno"],
            -60000.0, places=2)
        self.assertAlmostEqual(
            bc["scenari"][3]["ricavo_merchant_eur_anno"],
            540000.0, places=2)
        self.assertEqual(bc["scenari"][3]["verdetto"],
                         "CONVIENTE")
        self.assertEqual(
            bc["scenari"][3]["be_strike_eur_kwh"],
            base["be_strike_eur_kwh"])
        # CAPEX 1000 EUR/kWp: VAN positivo
        # dentro la tolleranza, MARGINALE,
        # breakeven strike a 0,0794.
        self.assertLess(bc["scenari"][4]["van_eur"],
                        base["van_eur"])
        self.assertEqual(bc["scenari"][4]["verdetto"],
                         "MARGINALE")
        self.assertEqual(bc["scenari"][4]["payback_anni"], 13)
        self.assertAlmostEqual(
            bc["scenari"][4]["be_strike_eur_kwh"], 0.0794,
            places=4)
        # Tasso 8 per cento: VAN piu negativo,
        # MARGINALE, TIR invariata (la TIR
        # non dipende dal tasso inserito).
        self.assertLess(bc["scenari"][5]["van_eur"],
                        base["van_eur"])
        self.assertEqual(bc["scenari"][5]["verdetto"],
                         "MARGINALE")
        self.assertEqual(bc["scenari"][5]["tir_frazione"],
                         base["tir_frazione"])
        self.assertEqual(bc["scenari"][5]["payback_anni"], 10)
        self.assertAlmostEqual(
            bc["scenari"][5]["be_strike_eur_kwh"], 0.0804,
            places=4)

    def test_sensibilita_valori(self):
        s = mh911_sensibilita(**mh911_demo())
        self.assertEqual(set(s.keys()),
                         {"strike065", "strike095",
                          "mercato090", "capex1000",
                          "tasso8", "pot0", "strike0",
                          "mercato0", "capex0", "vita0",
                          "tasso0", "prod0", "om96",
                          "om0", "vita30", "prod1500"})
        attesi = {
            "strike065": (-74403.74, 4.78, 13, 0.07, 1218.37,
                          "MARGINALE"),
            "strike095": (2168794.12, 10.78, 9, 0.07, 833.62,
                          "CONVIENTE"),
            "mercato090": (1047195.19, 7.92, 10, 0.07, 989.93,
                           "CONVIENTE"),
            "capex1000": (47195.19, 5.11, 13, 0.08, 1190.53,
                          "MARGINALE"),
            "tasso8": (-23650.30, 7.92, 10, 0.08, 1206.02,
                       "MARGINALE"),
            "pot0": (0.0, None, 0, None, None,
                     "NON_CALCOLABILE"),
            "strike0": (-4934665.78, None, None, 0.07, None,
                        "NON_CALCOLABILE"),
            "mercato0": (1047195.19, 7.92, 10, 0.07, 989.93,
                         "CONVIENTE"),
            "capex0": (5047195.19, None, 0, 0.01, 187.50,
                       "CONVIENTE"),
            "vita0": (-4000000.0, None, None, None, None,
                      "NON_CALCOLABILE"),
            "tasso0": (4100000.0, 7.92, 10, 0.05, 687.50,
                       "CONVIENTE"),
            "prod0": (-4934665.78, None, None, None, 989.93,
                      "NON_CALCOLABILE"),
            "om96": (-4000000.0, None, None, 0.13, 2002.43,
                     "NON_CALCOLABILE"),
            "om0": (1981860.96, 10.32, 9, 0.05, 802.43,
                    "CONVIENTE"),
            "vita30": (2225842.67, 9.45, 10, 0.06, 838.01,
                       "CONVIENTE"),
            "prod1500": (2542660.43, 11.69, 8, 0.05, 989.93,
                         "CONVIENTE"),
        }
        for nome, (van, tirp, pb, bes, bep, vdc) in attesi.items():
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
                if bes is None:
                    self.assertIsNone(
                        s[nome]["be_strike_eur_kwh"])
                else:
                    self.assertAlmostEqual(
                        s[nome]["be_strike_eur_kwh"],
                        bes, places=2)
                if bep is None:
                    self.assertIsNone(
                        s[nome]["be_produzione_kwh_kwp_anno"])
                else:
                    self.assertAlmostEqual(
                        s[nome]["be_produzione_kwh_kwp_anno"],
                        bep, places=2)
                self.assertEqual(s[nome]["verdetto"], vdc)
        for caso in s.values():
            self.assertIn("verdetto", caso)
            self.assertIn("van_eur", caso)
            self.assertIn("tir_frazione", caso)
            self.assertIn("payback_anni", caso)
            self.assertIn("confronto", caso)
            self.assertIn("scenari", caso)


class TestCasiLimite(unittest.TestCase):
    def test_potenza_zero_non_calcolabile(self):
        bc = mh911_calcola(**_demo_kwargs(potenza_kwp=0.0))
        self.assertEqual(bc["e_immessa_kwh"], 0.0)
        self.assertEqual(bc["e_incentivata_kwh"], 0.0)
        self.assertEqual(bc["capex_eur"], 0.0)
        self.assertEqual(bc["ricavo_ferx_eur_anno"], 0.0)
        self.assertEqual(bc["ricavo_merchant_eur_anno"], 0.0)
        self.assertEqual(bc["costi_eur_anno"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 0.0)
        self.assertEqual(bc["van_eur"], 0.0)
        self.assertIsNone(bc["tir_frazione"])
        self.assertEqual(bc["payback_anni"], 0)
        self.assertEqual(bc["payback_fraz_anni"], 0.0)
        self.assertIsNone(bc["be_strike_eur_kwh"])
        self.assertIsNone(bc["be_strike_eur_mwh"])
        self.assertIsNone(bc["be_produzione_kwh_kwp_anno"])
        self.assertEqual(bc["co2_t_anno"], 0.0)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_strike_zero_non_calcolabile(self):
        bc = mh911_calcola(
            **_demo_kwargs(strike_eur_kwh=0.0))
        self.assertEqual(bc["ricavo_ferx_eur_anno"], 0.0)
        self.assertAlmostEqual(bc["conguaglio_eur_anno"],
                               -420000.0, places=2)
        self.assertAlmostEqual(bc["ricavo_merchant_eur_anno"],
                               420000.0, places=2)
        self.assertEqual(bc["margine_eur_anno"], -75000.0)
        self.assertAlmostEqual(bc["van_eur"], -4934665.78,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertAlmostEqual(bc["be_strike_eur_kwh"],
                               0.0660, places=4)
        self.assertIsNone(bc["be_produzione_kwh_kwp_anno"])
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_prezzo_mercato_zero_identico_base(self):
        bc = mh911_calcola(
            **_demo_kwargs(prezzo_mercato_eur_kwh=0.0))
        self.assertEqual(bc["ricavo_ferx_eur_anno"], 480000.0)
        self.assertEqual(bc["conguaglio_eur_anno"], 480000.0)
        self.assertEqual(bc["ricavo_merchant_eur_anno"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 405000.0)
        self.assertAlmostEqual(bc["van_eur"], 1047195.19,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], 0.0792,
                               places=4)
        self.assertEqual(bc["payback_anni"], 10)
        self.assertAlmostEqual(bc["payback_fraz_anni"], 9.88,
                               places=2)
        self.assertAlmostEqual(bc["be_strike_eur_kwh"],
                               0.0660, places=4)
        self.assertAlmostEqual(
            bc["be_produzione_kwh_kwp_anno"], 989.93,
            places=2)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_capex_zero_conviente_payback_zero(self):
        bc = mh911_calcola(**_demo_kwargs(capex_eur_kwp=0.0))
        self.assertEqual(bc["capex_eur"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 405000.0)
        self.assertAlmostEqual(bc["van_eur"], 5047195.19,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertEqual(bc["payback_anni"], 0)
        self.assertEqual(bc["payback_fraz_anni"], 0.0)
        self.assertEqual(bc["be_strike_eur_kwh"], 0.0125)
        self.assertEqual(bc["be_strike_eur_mwh"], 12.5)
        self.assertEqual(bc["be_produzione_kwh_kwp_anno"], 187.5)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_vita_zero_non_calcolabile(self):
        bc = mh911_calcola(**_demo_kwargs(vita_anni=0))
        self.assertEqual(bc["margine_eur_anno"], 405000.0)
        self.assertAlmostEqual(bc["van_eur"], -4000000.0,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertIsNone(bc["be_strike_eur_kwh"])
        self.assertIsNone(bc["be_strike_eur_mwh"])
        self.assertIsNone(bc["be_produzione_kwh_kwp_anno"])
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        self.assertEqual(len(bc["df_flussi"]), 1)

    def test_tasso_zero_conviente(self):
        bc = mh911_calcola(**_demo_kwargs(tasso_frazione=0.0))
        self.assertAlmostEqual(bc["van_eur"], 4100000.0,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], 0.0792,
                               places=4)
        self.assertEqual(bc["payback_anni"], 10)
        self.assertAlmostEqual(bc["payback_fraz_anni"], 9.88,
                               places=2)
        self.assertAlmostEqual(bc["be_strike_eur_kwh"],
                               0.0458, places=4)
        self.assertAlmostEqual(bc["be_strike_eur_mwh"],
                               45.83, places=2)
        self.assertAlmostEqual(
            bc["be_produzione_kwh_kwp_anno"], 687.50,
            places=2)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_produzione_zero_non_calcolabile(self):
        bc = mh911_calcola(
            **_demo_kwargs(produzione_specifica=0.0))
        self.assertEqual(bc["e_immessa_kwh"], 0.0)
        self.assertEqual(bc["e_incentivata_kwh"], 0.0)
        self.assertEqual(bc["ricavo_ferx_eur_anno"], 0.0)
        self.assertEqual(bc["ricavo_merchant_eur_anno"], 0.0)
        self.assertEqual(bc["costi_eur_anno"], 75000.0)
        self.assertEqual(bc["margine_eur_anno"], -75000.0)
        self.assertAlmostEqual(bc["van_eur"], -4934665.78,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertIsNone(bc["be_strike_eur_kwh"])
        self.assertIsNone(bc["be_strike_eur_mwh"])
        self.assertAlmostEqual(
            bc["be_produzione_kwh_kwp_anno"], 989.93,
            places=2)
        self.assertEqual(bc["co2_t_anno"], 0.0)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_om_azzera_margine_non_calcolabile(self):
        bc = mh911_calcola(
            **_demo_kwargs(om_eur_kwp_anno=96.0))
        self.assertEqual(bc["costi_eur_anno"], 480000.0)
        self.assertEqual(bc["margine_eur_anno"], 0.0)
        self.assertAlmostEqual(bc["van_eur"], -4000000.0,
                               places=2)
        self.assertIsNone(bc["tir_frazione"])
        self.assertIsNone(bc["payback_anni"])
        self.assertIsNone(bc["payback_fraz_anni"])
        self.assertAlmostEqual(bc["be_strike_eur_kwh"],
                               0.1335, places=4)
        self.assertAlmostEqual(bc["be_strike_eur_mwh"],
                               133.50, places=2)
        self.assertAlmostEqual(
            bc["be_produzione_kwh_kwp_anno"], 2002.43,
            places=2)
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_om_zero_e_vita_30_e_produzione_1500(self):
        bc = mh911_calcola(**_demo_kwargs(om_eur_kwp_anno=0.0))
        self.assertEqual(bc["costi_eur_anno"], 0.0)
        self.assertEqual(bc["margine_eur_anno"], 480000.0)
        self.assertAlmostEqual(bc["van_eur"], 1981860.96,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], 0.1032,
                               places=4)
        self.assertEqual(bc["payback_anni"], 9)
        self.assertAlmostEqual(bc["be_strike_eur_kwh"],
                               0.0535, places=4)
        self.assertEqual(bc["verdetto"], "CONVIENTE")
        bc = mh911_calcola(**_demo_kwargs(vita_anni=30))
        self.assertAlmostEqual(bc["van_eur"], 2225842.67,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], 0.0945,
                               places=4)
        self.assertEqual(bc["payback_anni"], 10)
        self.assertAlmostEqual(bc["be_strike_eur_kwh"],
                               0.0559, places=4)
        self.assertEqual(bc["verdetto"], "CONVIENTE")
        bc = mh911_calcola(
            **_demo_kwargs(produzione_specifica=1500.0))
        self.assertEqual(bc["e_immessa_kwh"], 7500000.0)
        self.assertEqual(bc["margine_eur_anno"], 525000.0)
        self.assertAlmostEqual(bc["van_eur"], 2542660.43,
                               places=2)
        self.assertAlmostEqual(bc["tir_frazione"], 0.1169,
                               places=4)
        self.assertEqual(bc["payback_anni"], 8)
        self.assertAlmostEqual(bc["co2_t_anno"], 1875.0,
                               places=2)
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_tolleranza_zero_demo_resta_conviente(self):
        bc = mh911_calcola(**_demo_kwargs(tol_frazione=0.0))
        self.assertEqual(bc["verdetto"], "CONVIENTE")
        bc = mh911_calcola(**_demo_kwargs(tol_frazione=0.0,
                                          strike_eur_kwh=0.065))
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")

    def test_van_invarianze(self):
        # Il VAN non dipende dal prezzo di
        # mercato (il CfD isola il ricavo) e
        # la TIR non dipende dal tasso.
        bc0 = demo_calcoli()
        bc = mh911_calcola(
            **_demo_kwargs(prezzo_mercato_eur_kwh=0.09))
        self.assertEqual(bc["van_eur"], bc0["van_eur"])
        self.assertEqual(bc["tir_frazione"],
                         bc0["tir_frazione"])
        self.assertEqual(bc["ricavo_ferx_eur_anno"],
                         bc0["ricavo_ferx_eur_anno"])
        bc = mh911_calcola(**_demo_kwargs(tasso_frazione=0.08))
        self.assertEqual(bc["tir_frazione"],
                         bc0["tir_frazione"])

    def test_csv_contiene_voci(self):
        bc = demo_calcoli()
        csv = mh911_csv(bc, mh911_demo())
        for voce in ("potenza_kwp", "e_immessa_kwh",
                     "e_incentivata_kwh",
                     "strike_eur_kwh",
                     "prezzo_mercato_eur_kwh",
                     "quota_incentivata_frazione",
                     "ricavo_ferx_eur_anno",
                     "conguaglio_eur_anno",
                     "ricavo_merchant_eur_anno",
                     "margine_eur_anno", "van_eur",
                     "tir_frazione", "payback_anni",
                     "be_strike_eur_kwh",
                     "be_strike_eur_mwh",
                     "be_produzione_kwh_kwp_anno",
                     "co2_t_anno",
                     "verdetto", "confronto_ferx_van_eur",
                     "confronto_ppa_van_eur",
                     "confronto_merchant_van_eur",
                     "scenario_base_van_eur",
                     "scenario_strike065_van_eur",
                     "scenario_strike095_van_eur",
                     "scenario_mercato090_van_eur",
                     "scenario_capex1000_van_eur",
                     "scenario_tasso8_van_eur"):
            self.assertIn(voce, csv)
        self.assertIn("1047195.18", csv)
        self.assertIn("CONVIENTE", csv)

    def test_csv_separatore_punto_virgola(self):
        bc = demo_calcoli()
        csv = mh911_csv(bc, mh911_demo())
        righe = csv.strip().split("\n")
        self.assertEqual(righe[0], "voce;valore")
        self.assertTrue(all(";" in r for r in righe[1:]))

    def test_demo_calcoli_alias_uguale(self):
        self.assertEqual(demo_calcoli()["van_eur"],
                         mh911_demo_calcoli()["van_eur"])
        self.assertEqual(demo_calcoli()["verdetto"],
                         mh911_demo_calcoli()["verdetto"])

    def test_df_scenari_confronto_tabella_flussi(self):
        bc = demo_calcoli()
        self.assertEqual(len(bc["df_scenari"]), 6)
        self.assertEqual(list(bc["df_scenari"]["Scenario"]),
                         ["Base", "Strike 0,065 EUR/kWh",
                          "Strike 0,095 EUR/kWh",
                          "Prezzo mercato 0,090 EUR/kWh",
                          "CAPEX 1000 EUR/kWp", "Tasso 8 %"])
        self.assertEqual(len(bc["df_confronto"]), 3)
        self.assertEqual(list(bc["df_confronto"]["Alternativa"]),
                         ["FER X", "PPA fisico", "Merchant"])
        self.assertEqual(len(bc["df_tabella"]), 27)
        self.assertEqual(len(bc["df_flussi"]), 21)
        self.assertEqual(len(bc["df_ricavo_costi"]), 6)

    def test_valida_rifiuta_stringhe_e_bool(self):
        demo = mh911_demo()
        val = mh911_valida(*[dict(demo, potenza_kwp="5000")[k]
                             for k in _ORDINE_VALIDA])
        self.assertFalse(val["valido"])
        val = mh911_valida(*[dict(demo, vita_anni=True)[k]
                             for k in _ORDINE_VALIDA])
        self.assertFalse(val["valido"])


class TestDemoUiKeysRegression(unittest.TestCase):
    def test_ui_chiavi_def_subset_demo(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        lette = set(re.findall(r'_def911\["([^"]+)"\]', src))
        self.assertTrue(lette <= set(mh911_demo().keys()), lette - set(mh911_demo().keys()))
        self.assertEqual(lette, set(mh911_demo().keys()))

    def test_ui_chiavi_bc_subset_calcola(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        lette = set(re.findall(r"_bc911\['([^']+)'\]", src))
        lette |= set(re.findall(r'_bc911\["([^"]+)"\]', src))
        attese = set(mh911_demo_calcoli().keys())
        self.assertTrue(lette <= attese, lette - attese)


class TestConteggioTitoliPreApply(unittest.TestCase):
    def test_conteggio_titoli_pre_apply(self):
        # Conteggio titoli: forma PRE-apply. Prima
        # dell'apply di questa scheda la copia di
        # lavoro del repo ha 910 blocchi scheda;
        # l'apply bumpa questo assert al conteggio
        # post apply 911.
        if os.path.exists(_APP_WD):
            src = open(_APP_WD, encoding="utf-8", errors="ignore").read()
            self.assertEqual(len(re.findall(r"with tab\d+:", src)), 911)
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
        nuova = (", " + ", ".join("tab%d" % n for n in range(908, 912))
                + " = st.tabs([")
        self.assertIn(nuova, src)
        vecchia = (", " + ", ".join("tab%d" % n for n in range(908, 911))
                + " = st.tabs([")
        self.assertNotIn(vecchia, src)


class TestStrutturaUI(unittest.TestCase):
    def test_ui_apre_scheda_attesa_una_volta(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertEqual(src.count("with " + _NUOVO_TAB + ":"), 1)
        self.assertTrue(src.startswith("    # W916"))

    def test_ui_scheda_nuova_count_form(self):
        src_ui = open(_UI_PATH, encoding="utf-8").read()
        src_h = open(_HELPERS_PATH, encoding="utf-8").read()
        self.assertEqual(src_ui.count("with " + _NUOVO_TAB + ":"), 1)
        self.assertIn("def mh911_demo(", src_h)
        self.assertIn("def mh911_calcola(", src_h)
        self.assertIn(_NUOVO_TAB, src_ui)

    def test_ui_titolo_atteso(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertIn("FER X: il contratto per differenza ventennale paga?", src)
        self.assertIn("🏛️⚡ FER X: il contratto per differenza ventennale paga?", src)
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
        self.assertEqual(len(chiavi), 17)
        self.assertIn('key="' + _NUOVO_ST + 'calcola"', src)
        self.assertIn('key="' + _NUOVO_ST + 'csv"', src)
        self.assertIn('key="' + _NUOVO_ST + 'csv_scenari"', src)
        self.assertIn('key="' + _NUOVO_ST + 'strike_eur_kwh"', src)

    def test_ui_guard_prima_output(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertLess(src.index("_deg911"), src.index(".paiac("))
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
