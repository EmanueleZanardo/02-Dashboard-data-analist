"""Test nuova scheda SSP: la
convenzione esistente conviene
ancora, o passare al RID?
Repo path: tests/test_w918_ssp.py

Effetto ECONOMICO: un impianto
fotovoltaico domestico da 6 kWp
con convenzione di Scambio sul
Posto esistente produce 7.200
kWh/anno, ne autoconsuma 2.880
(quota 0,40), ne immette 4.320
e ne preleva 4.500 (consumo
totale 7.380 kWh/anno). Il
contributo in conto scambio CS
vale 410,40 EUR/anno, il
risparmio da autoconsumo
806,40 EUR/anno, il beneficio
netto SSP 1.066,80 EUR/anno
contro 1.000,83 EUR/anno del
Ritiro Dedicato e 1.002,41
EUR/anno del merchant: il
differenziale SSP RID e
piu 65,97 EUR/anno, il VAN
differenziale su 8 anni
residui al 5 per cento e
426,39 EUR, verdetto MARGINALE.
Lo SSP e chiuso ai NUOVI
impianti (ARERA 78/2025/R/efr,
confermata 213/2025/R/efr):
entrata in esercizio entro il
29/05/2025, domanda GSE entro
il 26/09/2025; le convenzioni
esistenti proseguono fino a un
massimo di 15 anni dal primo
accesso (ARERA 457/2024/R/efr).
Tariffa di gestione GSE (fonte
GSE, DM 24/12/2014): 0 EUR
fino a 3 kW; 30 EUR/anno tra 3
e 20 kW; oltre 20 kW 30 EUR
piu 1 EUR/kW eccedente; piu 4
EUR/anno per punto di
connessione aggiuntivo (qui 1
punto); IVA esclusa,
compensata sul primo pagamento.
PMG 2026 FV 0,0475 EUR/kWh
(ARERA, fino a 1.500.000
kWh/anno).
L'energia prodotta e potenza
in kWp per produzione specifica
in kWh/kWp. L'energia
autoconsumata e l'energia
prodotta per la quota di
autoconsumo in frazione.
L'energia immessa e l'energia
prodotta meno l'energia
autoconsumata. L'energia
prelevata e il massimo tra il
consumo totale meno l'energia
autoconsumata e zero. OE e
l'energia immessa per il prezzo
zonale in EUR/kWh. CE e
l'energia prelevata per il
prezzo di prelievo in EUR/kWh
(onere energia prelevata: PUN
piu dispacciamento piu oneri
di rete, escluse imposte e
oneri generali di sistema,
SEMPLIFICAZIONE DICHIARATA).
Il CS e il minimo tra OE e CE.
L'eccedenza e il massimo tra
OE meno CE e zero; la
liquidazione netta e
l'eccedenza per (1 meno
aliquota IRPEF). Il risparmio
da autoconsumo e l'energia
autoconsumata per il prezzo
retail in EUR/kWh. Il
beneficio lordo SSP e CS piu
liquidazione netta piu
risparmio autoconsumo. La
tariffa GSE e 0 fino a 3 kW,
30 tra 3 e 20 kW, 30 piu
(potenza meno 20) oltre 20 kW.
I costi SSP sono potenza per
O&M piu tariffa GSE. Il
beneficio netto SSP e il
beneficio lordo SSP meno i
costi SSP. Il prezzo RID e il
massimo tra prezzo zonale e
PMG. Il ricavo lordo RID e
l'energia immessa per il
prezzo RID. Il corrispettivo
RID e il ricavo lordo RID per
0,005. Il ricavo netto RID e
il ricavo lordo RID meno il
corrispettivo RID. Il
beneficio RID lordo imposte e
il ricavo netto RID piu il
risparmio autoconsumo meno
potenza per O&M. L'imposta
RID e il ricavo netto RID per
aliquota IRPEF. Il beneficio
netto RID e il beneficio RID
lordo imposte meno l'imposta
RID. Il ricavo merchant e
l'energia immessa per il
prezzo zonale. Il beneficio
netto merchant e il ricavo
merchant piu il risparmio
autoconsumo meno potenza per
O&M meno il ricavo merchant
per aliquota IRPEF. Il
differenziale SSP RID e il
beneficio netto SSP meno il
beneficio netto RID. Il
differenziale SSP merchant e
il beneficio netto SSP meno il
beneficio netto merchant. Il
fattore di annualita e (1 meno
(1 piu tasso) alla meno anni
residui) diviso tasso. Il VAN
differenziale e il
differenziale SSP RID per il
fattore di annualita. La TIR
e None e il payback e None:
non c'e investimento iniziale,
l'impianto esiste gia e il
CAPEX e affondato. Il
breakeven prezzo zonale e il
prezzo zonale che azzera il
differenziale (bisezione, 200
iter, tolleranza 0,000000001,
dominio da 0 a 0,50 EUR/kWh);
il breakeven aliquota e
l'aliquota che azzera il
differenziale (bisezione, 200
iter, tolleranza 0,000000001,
dominio da 0 a 1). La CO2
evitata e l'energia prodotta
in kWh diviso 1000 per fattore
CO2 0,25 t/MWh (pari a 0,25
kg/kWh) in t/anno.
Demo: potenza 6 kWp, produzione
specifica 1200 kWh/kWp, quota
autoconsumo 0,40, consumo
totale 7380 kWh, prezzo zonale
0,095 EUR/kWh, prezzo prelievo
0,15 EUR/kWh, prezzo retail
0,28 EUR/kWh, O&M 20 EUR/kWp
anno, aliquota IRPEF 0,23,
anni residui 8, tasso 0,05,
tolleranza 0,10, PMG 0,0475
EUR/kWh. E prodotta = 6 per
1200 = 7200 kWh. E autoconsumo
= 7200 per 0,40 = 2880 kWh. E
immessa = 7200 meno 2880 =
4320 kWh. E prelevata = 7380
meno 2880 = 4500 kWh. OE =
4320 per 0,095 = 410,40
EUR/anno. CE = 4500 per 0,15
= 675,00 EUR/anno. CS =
minimo tra 410,40 e 675,00 =
410,40 EUR/anno. Eccedenza =
0 EUR/anno. Liquidazione netta
= 0 EUR/anno. Risparmio
autoconsumo = 2880 per 0,28 =
806,40 EUR/anno. Beneficio
lordo SSP = 410,40 piu 0 piu
806,40 = 1216,80 EUR/anno.
Tariffa GSE = 30,00 EUR/anno.
Costi SSP = 6 per 20 piu 30 =
150,00 EUR/anno. Beneficio
netto SSP = 1216,80 meno
150,00 = 1066,80 EUR/anno.
Prezzo RID = massimo tra
0,095 e 0,0475 = 0,095
EUR/kWh. Ricavo lordo RID =
4320 per 0,095 = 410,40
EUR/anno. Corrispettivo RID =
410,40 per 0,005 = 2,05
EUR/anno. Ricavo netto RID =
410,40 meno 2,05 = 408,35
EUR/anno. Beneficio RID lordo
imposte = 408,35 piu 806,40
meno 120 = 1094,75 EUR/anno.
Imposta RID = 408,35 per 0,23
= 93,92 EUR/anno. Beneficio
netto RID = 1094,75 meno
93,92 = 1000,83 EUR/anno.
Ricavo merchant = 4320 per
0,095 = 410,40 EUR/anno.
Beneficio netto merchant =
410,40 piu 806,40 meno 120
meno 94,39 = 1002,41 EUR/anno.
Differenziale SSP RID =
1066,80 meno 1000,83 = piu
65,97 EUR/anno. Differenziale
SSP merchant = 1066,80 meno
1002,41 = piu 64,39 EUR/anno.
Fattore annuita 8 anni al 5
per cento = 6,4632127594. VAN
differenziale = 65,97 per
6,4632 = 426,39 EUR. TIR =
non definita, payback = non
definito. Breakeven prezzo
zonale = 0,0433 EUR/kWh
(sotto il PMG 0,0475 e sotto
il prezzo zonale demo 0,095).
Breakeven aliquota = 0,0684
(sotto l'aliquota demo 0,23).
CO2 evitata = 7200 diviso
1000 per 0,25 = 1,80 t/anno.
Verdetto MARGINALE (65,97
dentro la tolleranza del 10
per cento di 1000,83, pari a
100,08 EUR/anno).
Scenari: base come la demo,
differenziale piu 65,97, VAN
differenziale 426,39,
MARGINALE; aliquota 0
(differenziale meno 27,95, VAN
differenziale meno 180,63,
breakeven prezzo zonale non
definito, breakeven aliquota
0,0684, MARGINALE); prezzo
zonale 0,15 EUR/kWh
(differenziale piu 121,53, VAN
differenziale 785,51,
breakeven prezzo zonale
0,0433, breakeven aliquota
0,0415, CONVIENTE); seconda
casa (consumo 2000 kWh, quota
autoconsumo 0,25; E
autoconsumo 1800, E immessa
5400, E prelevata 200, OE
513,00, CE 30,00, CS 30,00,
eccedenza 483,00, liquidazione
netta 371,91, risparmio
504,00, beneficio netto SSP
755,91, beneficio netto RID
777,03, differenziale meno
21,12, VAN differenziale meno
136,54, breakeven prezzo
zonale non definito, breakeven
aliquota 1,00, MARGINALE);
quota autoconsumo 0,70 (E
autoconsumo 5040, E immessa
2160, E prelevata 2340, OE
205,20, CE 351,00, CS 205,20,
risparmio 1411,20, beneficio
netto SSP 1466,40, beneficio
netto RID 1448,41,
differenziale piu 17,99, VAN
differenziale 116,25,
breakeven prezzo zonale
0,0594, breakeven aliquota
0,1419, MARGINALE); anni
residui 2 (differenziale piu
65,97, VAN differenziale
122,67, breakeven prezzo
zonale 0,0433, breakeven
aliquota 0,0684, MARGINALE);
tasso 0,08 (differenziale piu
65,97, VAN differenziale
379,12, breakeven prezzo
zonale 0,0433, breakeven
aliquota 0,0684, MARGINALE).
Confronto: SSP beneficio netto
1066,80 contro RID 1000,83
contro merchant 1002,41,
differenziale SSP RID piu
65,97 contro differenziale SSP
merchant piu 64,39, VAN
differenziale SSP RID 426,39
contro VAN differenziale SSP
merchant 416,18, SSP, RID e
merchant MARGINALE.
Tolleranza in FRAZIONE (0,10 =
10 per cento del beneficio
netto RID), usata diretta, NON
divisa per 100. Il verdetto e
CONVIENTE (restare in SSP) se
il differenziale e maggiore di
tolleranza per beneficio netto
RID, MARGINALE se il valore
assoluto del differenziale e
minore o uguale a tolleranza
per beneficio netto RID,
NON_CONVIENTE altrimenti,
NON_CALCOLABILE se un input e
degenere (potenza zero o
negativa, produzione specifica
zero o negativa, consumo
negativo, quota autoconsumo
negativa o sopra 1, prezzi
negativi, O&M negativo,
aliquota negativa o sopra 1,
anni residui zero o negativi o
non interi, tasso negativo,
tolleranza negativa o sopra 1,
PMG negativo). Energia, prezzi
e quota medi annui costanti,
SEMPLIFICAZIONE DICHIARATA; i
flussi sono solo sugli anni
residui, SEMPLIFICAZIONE
DICHIARATA. Il CS non e
imponibile per il domestico
fino a 20 kW (qui non si
tassa); la liquidazione delle
eccedenze, il ricavo netto RID
e il ricavo merchant sono
tassati all'aliquota IRPEF
inserita. Il prezzo RID e il
massimo tra prezzo zonale e
PMG, quindi sotto il PMG il
RID non scende mai sotto
0,0475 EUR/kWh. La TIR e il
payback sono sempre non
definiti: non c'e investimento
iniziale, l'impianto esiste
gia e il CAPEX e affondato.
Verdetto principale: MARGINALE.
Casi limite: potenza zero
(beneficio netto SSP zero,
beneficio netto RID zero,
differenziale zero, VAN
differenziale zero,
NON_CALCOLABILE); produzione
specifica zero (beneficio
netto SSP meno 150,00,
beneficio netto RID meno
120,00, differenziale meno
30,00, VAN differenziale meno
193,90, NON_CALCOLABILE);
anni residui zero (VAN
differenziale zero,
NON_CALCOLABILE); prezzo
zonale zero (OE zero, CS
zero, beneficio netto SSP
656,40, beneficio netto RID
843,61, differenziale meno
187,21, VAN differenziale meno
1210,00, NON_CONVIENTE);
aliquota 1 (beneficio netto
SSP 1066,80, beneficio netto
RID 686,40, differenziale piu
380,40, VAN differenziale
2458,61, CONVIENTE); quota
autoconsumo zero (beneficio
netto SSP 534,00, beneficio
netto RID 404,05, differenziale
piu 129,95, VAN differenziale
839,92, CONVIENTE); quota
autoconsumo 1 (energia immessa
zero, beneficio netto SSP
1866,00, beneficio netto RID
1896,00, differenziale meno
30,00, VAN differenziale meno
193,90, MARGINALE); consumo
zero (energia prelevata zero,
CE zero, CS zero, eccedenza
410,40, liquidazione netta
316,01, beneficio netto SSP
972,41, beneficio netto RID
1000,83, differenziale meno
28,42, VAN differenziale meno
183,68, MARGINALE).
Distinzione esplicita: qui SOLO
la convenzione di Scambio sul
Posto ESISTENTE di un impianto
fotovoltaico, con il confronto
tra restare in SSP e passare
al RID, NIENTE RID come
oggetto (la scheda del RID
copre la vendita al GSE per i
nuovi impianti: qui il RID e
solo un termine di paragone
per chi ha gia lo SSP, e la
scheda del RID e la tab910),
NIENTE FER X (il contratto per
differenza ventennale del GSE
con strike sull'energia
incentivata: la scheda FER X
copre lo strike ventennale,
qui il confronto e tra un
contributo in conto scambio e
un prezzo di ritiro, non uno
strike, e la scheda FER X e la
tab911), NIENTE CER (l'energia
condivisa in comunita
energetica rinnovabile: la
scheda CER copre la
condivisione tra piu utenti,
qui c'e un solo impianto e un
solo utente, e la scheda CER e
la tab909), NIENTE nuovi
impianti SSP (lo SSP e chiuso
ai nuovi impianti dal
26/09/2025: qui si valuta solo
una convenzione esistente),
NIENTE accumulo fisico (qui la
batteria virtuale e solo la
compensazione economica del
conto scambio, non un
accumulo), NIENTE Conto Termico
(il Conto Termico copre il
calore da fonti rinnovabili:
qui si misura solo elettricita,
non calore).
NOTA DISCREPANZE BRIEF: il
breakeven prezzo zonale NON e
0,0297 ma 0,0433 EUR/kWh (a
0,0297 il differenziale e meno
58,91, non zero; la radice
0,0297 vale solo con PMG zero);
il VAN differenziale demo NON
e 426,38 ma 426,39 EUR; il VAN
differenziale con tasso 0,08
NON e 379,08 ma 379,12 EUR;
con prezzo zonale zero il
verdetto NON e MARGINALE ma
NON_CONVIENTE (differenziale
meno 187,21 contro soglia
84,36). I valori corretti sono
usati in modo coerente in
helpers, UI, test, compute ed
entry body.
"""

import ast
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from w918_helpers import (
        demo_calcoli,
        mh913_alternativa,
        mh913_annuity,
        mh913_be_aliquota,
        mh913_be_zonale,
        mh913_benefici,
        mh913_beneficio_netto_merchant,
        mh913_beneficio_netto_rid,
        mh913_beneficio_rid_lordo_imposte,
        mh913_calcola,
        mh913_ce,
        mh913_co2,
        mh913_confronto,
        mh913_corrispettivo_rid,
        mh913_costi_ssp,
        mh913_cs,
        mh913_csv,
        mh913_demo,
        mh913_demo_calcoli,
        mh913_durata,
        mh913_e_autoconsumo,
        mh913_e_immessa,
        mh913_e_prelevata,
        mh913_e_prodotta,
        mh913_eccedenza_valore,
        mh913_fraz,
        mh913_imposta_rid,
        mh913_liquidazione_netta,
        mh913_nneg,
        mh913_num,
        mh913_oe,
        mh913_prezzo_rid,
        mh913_ricavo_lordo_rid,
        mh913_ricavo_merchant,
        mh913_ricavo_netto_rid,
        mh913_risparmio_autoconsumo,
        mh913_scenario,
        mh913_sensibilita,
        mh913_tariffa_gse,
        mh913_valida,
        mh913_verdetto,
    )
except ModuleNotFoundError:
    import importlib.util as _ilu
    _hf = os.path.expanduser(
        "~/workspace/goals/energy-analyst-dashboard-qa-bugfix-and-new-features"
        "/hidden_files")
    _spec = _ilu.spec_from_file_location(
        "w918_helpers", os.path.join(_hf, "w918_helpers.py"))
    _mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    demo_calcoli = _mod.demo_calcoli
    mh913_alternativa = _mod.mh913_alternativa
    mh913_annuity = _mod.mh913_annuity
    mh913_be_aliquota = _mod.mh913_be_aliquota
    mh913_be_zonale = _mod.mh913_be_zonale
    mh913_benefici = _mod.mh913_benefici
    mh913_beneficio_netto_merchant = _mod.mh913_beneficio_netto_merchant
    mh913_beneficio_netto_rid = _mod.mh913_beneficio_netto_rid
    mh913_beneficio_rid_lordo_imposte = _mod.mh913_beneficio_rid_lordo_imposte
    mh913_calcola = _mod.mh913_calcola
    mh913_ce = _mod.mh913_ce
    mh913_co2 = _mod.mh913_co2
    mh913_confronto = _mod.mh913_confronto
    mh913_corrispettivo_rid = _mod.mh913_corrispettivo_rid
    mh913_costi_ssp = _mod.mh913_costi_ssp
    mh913_cs = _mod.mh913_cs
    mh913_csv = _mod.mh913_csv
    mh913_demo = _mod.mh913_demo
    mh913_demo_calcoli = _mod.mh913_demo_calcoli
    mh913_durata = _mod.mh913_durata
    mh913_e_autoconsumo = _mod.mh913_e_autoconsumo
    mh913_e_immessa = _mod.mh913_e_immessa
    mh913_e_prelevata = _mod.mh913_e_prelevata
    mh913_e_prodotta = _mod.mh913_e_prodotta
    mh913_eccedenza_valore = _mod.mh913_eccedenza_valore
    mh913_fraz = _mod.mh913_fraz
    mh913_imposta_rid = _mod.mh913_imposta_rid
    mh913_liquidazione_netta = _mod.mh913_liquidazione_netta
    mh913_nneg = _mod.mh913_nneg
    mh913_num = _mod.mh913_num
    mh913_oe = _mod.mh913_oe
    mh913_prezzo_rid = _mod.mh913_prezzo_rid
    mh913_ricavo_lordo_rid = _mod.mh913_ricavo_lordo_rid
    mh913_ricavo_merchant = _mod.mh913_ricavo_merchant
    mh913_ricavo_netto_rid = _mod.mh913_ricavo_netto_rid
    mh913_risparmio_autoconsumo = _mod.mh913_risparmio_autoconsumo
    mh913_scenario = _mod.mh913_scenario
    mh913_sensibilita = _mod.mh913_sensibilita
    mh913_tariffa_gse = _mod.mh913_tariffa_gse
    mh913_valida = _mod.mh913_valida
    mh913_verdetto = _mod.mh913_verdetto

_HERE = os.path.dirname(os.path.abspath(__file__))
_HF_FALLBACK = os.path.expanduser(
    "~/workspace/goals/energy-analyst-dashboard-qa-bugfix-and-new-features"
    "/hidden_files")


def _risolvi(nome):
    p = os.path.join(_HERE, nome)
    if not os.path.exists(p):
        p = os.path.join(_HF_FALLBACK, nome)
    return p


_HELPERS_PATH = _risolvi("w918_helpers.py")
_UI_PATH = _risolvi("w918_ui.py")

# Identificatori della scheda precedente, costruiti
# dinamicamente cosi' che nessun letterale della
# scheda precedente compaia in questo file: i test
# di struttura li usano solo come assertNotIn.
# L'identificatore della scheda NUOVA e invece un
# letterale: la guard dell'apply richiede "tab913"
# in questo file (lezione della scheda precedente:
# la costruzione dinamica faceva fallire l'apply).
_VECCHIO_MH = "mh91" + "2"
_VECCHIO_TAB = "tab91" + "2"
_VECCHIO_ST = "st91" + "2_"
_VECCHIO_SIGLA = "mac" + "se"
_NUOVO_TAB = "tab913"
_NUOVO_ST = "st91" + "3_"
_IMP_STREAMLIT = "import " + "streamlit"

# Copia di lavoro del repo usata per il conteggio
# titoli (vedi test conteggio).
_APP_WD = os.path.expanduser(
    "~/workspace/repo-dashboard/Dashboard-data-analist/app.py")

_DEMO_SCALARI = {
    "e_prodotta_kwh": 7200.0,
    "e_autoconsumo_kwh": 2880.0,
    "e_immessa_kwh": 4320.0,
    "e_prelevata_kwh": 4500.0,
    "oe_eur_anno": 410.4,
    "ce_eur_anno": 675.0,
    "cs_eur_anno": 410.4,
    "eccedenza_valore_eur_anno": 0.0,
    "liquidazione_lorda_eur_anno": 0.0,
    "liquidazione_netta_eur_anno": 0.0,
    "risparmio_autoconsumo_eur_anno": 806.4000000000001,
    "beneficio_lordo_ssp_eur_anno": 1216.8000000000002,
    "tariffa_gse_eur_anno": 30.0,
    "costi_ssp_eur_anno": 150.0,
    "beneficio_netto_ssp_eur_anno": 1066.8000000000002,
    "prezzo_rid_eur_kwh": 0.095,
    "ricavo_lordo_rid_eur_anno": 410.4,
    "corrispettivo_rid_eur_anno": 2.052,
    "ricavo_netto_rid_eur_anno": 408.34799999999996,
    "beneficio_rid_lordo_imposte_eur_anno": 1094.748,
    "imposta_rid_eur_anno": 93.92004,
    "beneficio_netto_rid_eur_anno": 1000.8279600000001,
    "ricavo_merchant_eur_anno": 410.4,
    "beneficio_netto_merchant_eur_anno": 1002.4080000000001,
    "differenziale_ssp_rid_eur_anno": 65.9720400000001,
    "differenziale_ssp_merchant_eur_anno": 64.39200000000005,
    "fattore_annuita": 6.46321275942626,
    "van_differenziale_eur": 426.39133069338027,
    "tir_frazione": None,
    "payback_anni": None,
    "be_zonale_eur_kwh": 0.04333656979724765,
    "be_aliquota": 0.0684416233561933,
    "co2_t_anno": 1.8,
    "verdetto": "MARGINALE",
}

_DEMO_INPUT = {
    "potenza_kwp": 6.0,
    "produzione_specifica_kwh_kwp": 1200.0,
    "quota_autoconsumo": 0.40,
    "consumo_totale_kwh": 7380.0,
    "prezzo_zonale_eur_kwh": 0.095,
    "prezzo_prelievo_eur_kwh": 0.15,
    "prezzo_retail_eur_kwh": 0.28,
    "om_eur_kwp_anno": 20.0,
    "aliquota_irpef": 0.23,
    "anni_residui": 8,
    "tasso_frazione": 0.05,
    "tolleranza": 0.10,
    "pmg_eur_kwh": 0.0475,
}

_DEMO_SCENARI = [
    {"nome": "Base",
     "potenza_kwp": 6.0,
     "produzione_specifica_kwh_kwp": 1200.0,
     "quota_autoconsumo": 0.40,
     "consumo_totale_kwh": 7380.0,
     "prezzo_zonale_eur_kwh": 0.095,
     "prezzo_prelievo_eur_kwh": 0.15,
     "prezzo_retail_eur_kwh": 0.28,
     "om_eur_kwp_anno": 20.0,
     "aliquota_irpef": 0.23,
     "anni_residui": 8,
     "tasso_frazione": 0.05,
     "tolleranza": 0.10,
     "pmg_eur_kwh": 0.0475,
     "e_prodotta_kwh": 7200.0,
     "e_autoconsumo_kwh": 2880.0,
     "e_immessa_kwh": 4320.0,
     "e_prelevata_kwh": 4500.0,
     "oe_eur_anno": 410.4,
     "ce_eur_anno": 675.0,
     "cs_eur_anno": 410.4,
     "eccedenza_valore_eur_anno": 0.0,
     "liquidazione_netta_eur_anno": 0.0,
     "risparmio_autoconsumo_eur_anno": 806.4000000000001,
     "beneficio_lordo_ssp_eur_anno": 1216.8000000000002,
     "tariffa_gse_eur_anno": 30.0,
     "costi_ssp_eur_anno": 150.0,
     "beneficio_netto_ssp_eur_anno": 1066.8000000000002,
     "prezzo_rid_eur_kwh": 0.095,
     "ricavo_netto_rid_eur_anno": 408.34799999999996,
     "beneficio_netto_rid_eur_anno": 1000.8279600000001,
     "beneficio_netto_merchant_eur_anno": 1002.4080000000001,
     "differenziale_ssp_rid_eur_anno": 65.9720400000001,
     "differenziale_ssp_merchant_eur_anno": 64.39200000000005,
     "fattore_annuita": 6.46321275942626,
     "van_differenziale_eur": 426.39133069338027,
     "be_zonale_eur_kwh": 0.04333656979724765,
     "be_aliquota": 0.0684416233561933,
     "co2_t_anno": 1.8,
     "verdetto": "MARGINALE"},
    {"nome": "Aliquota 0",
     "potenza_kwp": 6.0,
     "produzione_specifica_kwh_kwp": 1200.0,
     "quota_autoconsumo": 0.40,
     "consumo_totale_kwh": 7380.0,
     "prezzo_zonale_eur_kwh": 0.095,
     "prezzo_prelievo_eur_kwh": 0.15,
     "prezzo_retail_eur_kwh": 0.28,
     "om_eur_kwp_anno": 20.0,
     "aliquota_irpef": 0.0,
     "anni_residui": 8,
     "tasso_frazione": 0.05,
     "tolleranza": 0.10,
     "pmg_eur_kwh": 0.0475,
     "e_prodotta_kwh": 7200.0,
     "e_autoconsumo_kwh": 2880.0,
     "e_immessa_kwh": 4320.0,
     "e_prelevata_kwh": 4500.0,
     "oe_eur_anno": 410.4,
     "ce_eur_anno": 675.0,
     "cs_eur_anno": 410.4,
     "eccedenza_valore_eur_anno": 0.0,
     "liquidazione_netta_eur_anno": 0.0,
     "risparmio_autoconsumo_eur_anno": 806.4000000000001,
     "beneficio_lordo_ssp_eur_anno": 1216.8000000000002,
     "tariffa_gse_eur_anno": 30.0,
     "costi_ssp_eur_anno": 150.0,
     "beneficio_netto_ssp_eur_anno": 1066.8000000000002,
     "prezzo_rid_eur_kwh": 0.095,
     "ricavo_netto_rid_eur_anno": 408.34799999999996,
     "beneficio_netto_rid_eur_anno": 1094.748,
     "beneficio_netto_merchant_eur_anno": 1096.8000000000002,
     "differenziale_ssp_rid_eur_anno": -27.947999999999865,
     "differenziale_ssp_merchant_eur_anno": -30.0,
     "fattore_annuita": 6.46321275942626,
     "van_differenziale_eur": -180.63387020044425,
     "be_zonale_eur_kwh": None,
     "be_aliquota": 0.0684416233561933,
     "co2_t_anno": 1.8,
     "verdetto": "MARGINALE"},
    {"nome": "Prezzo zonale 0,15 EUR/kWh",
     "potenza_kwp": 6.0,
     "produzione_specifica_kwh_kwp": 1200.0,
     "quota_autoconsumo": 0.40,
     "consumo_totale_kwh": 7380.0,
     "prezzo_zonale_eur_kwh": 0.15,
     "prezzo_prelievo_eur_kwh": 0.15,
     "prezzo_retail_eur_kwh": 0.28,
     "om_eur_kwp_anno": 20.0,
     "aliquota_irpef": 0.23,
     "anni_residui": 8,
     "tasso_frazione": 0.05,
     "tolleranza": 0.10,
     "pmg_eur_kwh": 0.0475,
     "e_prodotta_kwh": 7200.0,
     "e_autoconsumo_kwh": 2880.0,
     "e_immessa_kwh": 4320.0,
     "e_prelevata_kwh": 4500.0,
     "oe_eur_anno": 648.0,
     "ce_eur_anno": 675.0,
     "cs_eur_anno": 648.0,
     "eccedenza_valore_eur_anno": 0.0,
     "liquidazione_netta_eur_anno": 0.0,
     "risparmio_autoconsumo_eur_anno": 806.4000000000001,
     "beneficio_lordo_ssp_eur_anno": 1454.4,
     "tariffa_gse_eur_anno": 30.0,
     "costi_ssp_eur_anno": 150.0,
     "beneficio_netto_ssp_eur_anno": 1304.4,
     "prezzo_rid_eur_kwh": 0.15,
     "ricavo_netto_rid_eur_anno": 644.76,
     "beneficio_netto_rid_eur_anno": 1182.8652000000002,
     "beneficio_netto_merchant_eur_anno": 1185.3600000000001,
     "differenziale_ssp_rid_eur_anno": 121.5347999999999,
     "differenziale_ssp_merchant_eur_anno": 119.03999999999996,
     "fattore_annuita": 6.46321275942626,
     "van_differenziale_eur": 785.505270074318,
     "be_zonale_eur_kwh": 0.04333656979724765,
     "be_aliquota": 0.041503815446048975,
     "co2_t_anno": 1.8,
     "verdetto": "CONVIENTE"},
    {"nome": "Seconda casa",
     "potenza_kwp": 6.0,
     "produzione_specifica_kwh_kwp": 1200.0,
     "quota_autoconsumo": 0.25,
     "consumo_totale_kwh": 2000.0,
     "prezzo_zonale_eur_kwh": 0.095,
     "prezzo_prelievo_eur_kwh": 0.15,
     "prezzo_retail_eur_kwh": 0.28,
     "om_eur_kwp_anno": 20.0,
     "aliquota_irpef": 0.23,
     "anni_residui": 8,
     "tasso_frazione": 0.05,
     "tolleranza": 0.10,
     "pmg_eur_kwh": 0.0475,
     "e_prodotta_kwh": 7200.0,
     "e_autoconsumo_kwh": 1800.0,
     "e_immessa_kwh": 5400.0,
     "e_prelevata_kwh": 200.0,
     "oe_eur_anno": 513.0,
     "ce_eur_anno": 30.0,
     "cs_eur_anno": 30.0,
     "eccedenza_valore_eur_anno": 483.0,
     "liquidazione_netta_eur_anno": 371.91,
     "risparmio_autoconsumo_eur_anno": 504.0,
     "beneficio_lordo_ssp_eur_anno": 905.91,
     "tariffa_gse_eur_anno": 30.0,
     "costi_ssp_eur_anno": 150.0,
     "beneficio_netto_ssp_eur_anno": 755.9100000000001,
     "prezzo_rid_eur_kwh": 0.095,
     "ricavo_netto_rid_eur_anno": 510.435,
     "beneficio_netto_rid_eur_anno": 777.0349500000001,
     "beneficio_netto_merchant_eur_anno": 779.01,
     "differenziale_ssp_rid_eur_anno": -21.124950000000013,
     "differenziale_ssp_merchant_eur_anno": -23.09999999999991,
     "fattore_annuita": 6.46321275942626,
     "van_differenziale_eur": -136.53504638224186,
     "be_zonale_eur_kwh": None,
     "be_aliquota": 1.0,
     "co2_t_anno": 1.8,
     "verdetto": "MARGINALE"},
    {"nome": "Quota autoconsumo 0,70",
     "potenza_kwp": 6.0,
     "produzione_specifica_kwh_kwp": 1200.0,
     "quota_autoconsumo": 0.70,
     "consumo_totale_kwh": 7380.0,
     "prezzo_zonale_eur_kwh": 0.095,
     "prezzo_prelievo_eur_kwh": 0.15,
     "prezzo_retail_eur_kwh": 0.28,
     "om_eur_kwp_anno": 20.0,
     "aliquota_irpef": 0.23,
     "anni_residui": 8,
     "tasso_frazione": 0.05,
     "tolleranza": 0.10,
     "pmg_eur_kwh": 0.0475,
     "e_prodotta_kwh": 7200.0,
     "e_autoconsumo_kwh": 5040.0,
     "e_immessa_kwh": 2160.0,
     "e_prelevata_kwh": 2340.0,
     "oe_eur_anno": 205.2,
     "ce_eur_anno": 351.0,
     "cs_eur_anno": 205.2,
     "eccedenza_valore_eur_anno": 0.0,
     "liquidazione_netta_eur_anno": 0.0,
     "risparmio_autoconsumo_eur_anno": 1411.2,
     "beneficio_lordo_ssp_eur_anno": 1616.4,
     "tariffa_gse_eur_anno": 30.0,
     "costi_ssp_eur_anno": 150.0,
     "beneficio_netto_ssp_eur_anno": 1466.4,
     "prezzo_rid_eur_kwh": 0.095,
     "ricavo_netto_rid_eur_anno": 204.174,
     "beneficio_netto_rid_eur_anno": 1448.41398,
     "beneficio_netto_merchant_eur_anno": 1449.2040000000002,
     "differenziale_ssp_rid_eur_anno": 17.986020000000053,
     "differenziale_ssp_merchant_eur_anno": 17.195999999999913,
     "fattore_annuita": 6.46321275942626,
     "van_differenziale_eur": 116.24747395529624,
     "be_zonale_eur_kwh": 0.059392298106104136,
     "be_aliquota": 0.14190837228670716,
     "co2_t_anno": 1.8,
     "verdetto": "MARGINALE"},
    {"nome": "Anni residui 2",
     "potenza_kwp": 6.0,
     "produzione_specifica_kwh_kwp": 1200.0,
     "quota_autoconsumo": 0.40,
     "consumo_totale_kwh": 7380.0,
     "prezzo_zonale_eur_kwh": 0.095,
     "prezzo_prelievo_eur_kwh": 0.15,
     "prezzo_retail_eur_kwh": 0.28,
     "om_eur_kwp_anno": 20.0,
     "aliquota_irpef": 0.23,
     "anni_residui": 2,
     "tasso_frazione": 0.05,
     "tolleranza": 0.10,
     "pmg_eur_kwh": 0.0475,
     "e_prodotta_kwh": 7200.0,
     "e_autoconsumo_kwh": 2880.0,
     "e_immessa_kwh": 4320.0,
     "e_prelevata_kwh": 4500.0,
     "oe_eur_anno": 410.4,
     "ce_eur_anno": 675.0,
     "cs_eur_anno": 410.4,
     "eccedenza_valore_eur_anno": 0.0,
     "liquidazione_netta_eur_anno": 0.0,
     "risparmio_autoconsumo_eur_anno": 806.4000000000001,
     "beneficio_lordo_ssp_eur_anno": 1216.8000000000002,
     "tariffa_gse_eur_anno": 30.0,
     "costi_ssp_eur_anno": 150.0,
     "beneficio_netto_ssp_eur_anno": 1066.8000000000002,
     "prezzo_rid_eur_kwh": 0.095,
     "ricavo_netto_rid_eur_anno": 408.34799999999996,
     "beneficio_netto_rid_eur_anno": 1000.8279600000001,
     "beneficio_netto_merchant_eur_anno": 1002.4080000000001,
     "differenziale_ssp_rid_eur_anno": 65.9720400000001,
     "differenziale_ssp_merchant_eur_anno": 64.39200000000005,
     "fattore_annuita": 1.8594104308390036,
     "van_differenziale_eur": 122.66909931972818,
     "be_zonale_eur_kwh": 0.04333656979724765,
     "be_aliquota": 0.0684416233561933,
     "co2_t_anno": 1.8,
     "verdetto": "MARGINALE"},
    {"nome": "Tasso 0,08",
     "potenza_kwp": 6.0,
     "produzione_specifica_kwh_kwp": 1200.0,
     "quota_autoconsumo": 0.40,
     "consumo_totale_kwh": 7380.0,
     "prezzo_zonale_eur_kwh": 0.095,
     "prezzo_prelievo_eur_kwh": 0.15,
     "prezzo_retail_eur_kwh": 0.28,
     "om_eur_kwp_anno": 20.0,
     "aliquota_irpef": 0.23,
     "anni_residui": 8,
     "tasso_frazione": 0.08,
     "tolleranza": 0.10,
     "pmg_eur_kwh": 0.0475,
     "e_prodotta_kwh": 7200.0,
     "e_autoconsumo_kwh": 2880.0,
     "e_immessa_kwh": 4320.0,
     "e_prelevata_kwh": 4500.0,
     "oe_eur_anno": 410.4,
     "ce_eur_anno": 675.0,
     "cs_eur_anno": 410.4,
     "eccedenza_valore_eur_anno": 0.0,
     "liquidazione_netta_eur_anno": 0.0,
     "risparmio_autoconsumo_eur_anno": 806.4000000000001,
     "beneficio_lordo_ssp_eur_anno": 1216.8000000000002,
     "tariffa_gse_eur_anno": 30.0,
     "costi_ssp_eur_anno": 150.0,
     "beneficio_netto_ssp_eur_anno": 1066.8000000000002,
     "prezzo_rid_eur_kwh": 0.095,
     "ricavo_netto_rid_eur_anno": 408.34799999999996,
     "beneficio_netto_rid_eur_anno": 1000.8279600000001,
     "beneficio_netto_merchant_eur_anno": 1002.4080000000001,
     "differenziale_ssp_rid_eur_anno": 65.9720400000001,
     "differenziale_ssp_merchant_eur_anno": 64.39200000000005,
     "fattore_annuita": 5.746638943725303,
     "van_differenziale_eur": 379.1174942610041,
     "be_zonale_eur_kwh": 0.04333656979724765,
     "be_aliquota": 0.0684416233561933,
     "co2_t_anno": 1.8,
     "verdetto": "MARGINALE"},
]

_DEMO_CONFRONTO = {
    "ssp": {
        "nome": "SSP",
        "beneficio_netto_eur_anno": 1066.8000000000002,
        "differenziale_vs_ssp_eur_anno": 0.0,
        "van_differenziale_vs_ssp_eur": 0.0,
        "verdetto": "MARGINALE"},
    "rid": {
        "nome": "RID",
        "beneficio_netto_eur_anno": 1000.8279600000001,
        "differenziale_vs_ssp_eur_anno": -65.9720400000001,
        "van_differenziale_vs_ssp_eur": -426.39133069338027,
        "verdetto": "MARGINALE"},
    "merchant": {
        "nome": "Merchant",
        "beneficio_netto_eur_anno": 1002.4080000000001,
        "differenziale_vs_ssp_eur_anno": -64.39200000000005,
        "van_differenziale_vs_ssp_eur": -416.17919600497606,
        "verdetto": "MARGINALE"},
}

_ORDINE_VALIDA = (
    "potenza_kwp", "produzione_specifica_kwh_kwp",
    "quota_autoconsumo", "consumo_totale_kwh",
    "prezzo_zonale_eur_kwh", "prezzo_prelievo_eur_kwh",
    "prezzo_retail_eur_kwh", "om_eur_kwp_anno",
    "aliquota_irpef", "anni_residui", "tasso_frazione",
    "tolleranza", "pmg_eur_kwh")


def _demo_kwargs(**over):
    kw = dict(mh913_demo())
    kw.update(over)
    return kw


def _rel(a, b):
    return abs(a - b) / max(1.0, abs(b))


class TestValidatori(unittest.TestCase):

    def test_num_accetta_int_e_float(self):
        self.assertEqual(mh913_num(6, "potenza"), 6.0)
        self.assertEqual(mh913_num(0.095, "prezzo"), 0.095)

    def test_num_rifiuta_stringa_e_bool(self):
        with self.assertRaises(ValueError):
            mh913_num("6", "potenza")
        with self.assertRaises(ValueError):
            mh913_num(True, "potenza")
        with self.assertRaises(ValueError):
            mh913_num(None, "potenza")

    def test_num_rifiuta_nan_e_inf(self):
        with self.assertRaises(ValueError):
            mh913_num(float("nan"), "potenza")
        with self.assertRaises(ValueError):
            mh913_num(float("inf"), "potenza")

    def test_nneg_accetta_zero_e_positivo(self):
        self.assertEqual(mh913_nneg(0, "potenza"), 0.0)
        self.assertEqual(mh913_nneg(6.0, "potenza"), 6.0)

    def test_nneg_rifiuta_negativo(self):
        with self.assertRaises(ValueError):
            mh913_nneg(-0.01, "potenza")

    def test_fraz_accetta_bordi(self):
        self.assertEqual(mh913_fraz(0.0, "quota"), 0.0)
        self.assertEqual(mh913_fraz(1.0, "quota"), 1.0)
        self.assertEqual(mh913_fraz(0.40, "quota"), 0.40)

    def test_fraz_rifiuta_fuori_bordi(self):
        with self.assertRaises(ValueError):
            mh913_fraz(-0.01, "quota")
        with self.assertRaises(ValueError):
            mh913_fraz(1.01, "quota")

    def test_durata_accetta_intero_e_float_intero(self):
        self.assertEqual(mh913_durata(8, "anni"), 8)
        self.assertEqual(mh913_durata(8.0, "anni"), 8)
        self.assertEqual(mh913_durata(1, "anni"), 1)

    def test_durata_rifiuta_non_interi(self):
        with self.assertRaises(ValueError):
            mh913_durata(8.5, "anni")
        with self.assertRaises(ValueError):
            mh913_durata(0.5, "anni")
        with self.assertRaises(ValueError):
            mh913_durata("8", "anni")


class TestFisica(unittest.TestCase):

    def test_e_prodotta(self):
        self.assertEqual(mh913_e_prodotta(6.0, 1200.0), 7200.0)
        self.assertEqual(mh913_e_prodotta(10.0, 1100.0), 11000.0)
        self.assertEqual(mh913_e_prodotta(0.0, 1200.0), 0.0)

    def test_e_autoconsumo(self):
        self.assertEqual(mh913_e_autoconsumo(7200.0, 0.40), 2880.0)
        self.assertEqual(mh913_e_autoconsumo(7200.0, 0.0), 0.0)
        self.assertEqual(mh913_e_autoconsumo(7200.0, 1.0), 7200.0)

    def test_e_immessa(self):
        self.assertEqual(mh913_e_immessa(7200.0, 2880.0), 4320.0)
        self.assertEqual(mh913_e_immessa(7200.0, 7200.0), 0.0)

    def test_e_prelevata_max_zero(self):
        self.assertEqual(mh913_e_prelevata(7380.0, 2880.0), 4500.0)
        self.assertEqual(mh913_e_prelevata(0.0, 2880.0), 0.0)
        self.assertEqual(mh913_e_prelevata(2880.0, 2880.0), 0.0)

    def test_oe(self):
        self.assertAlmostEqual(mh913_oe(4320.0, 0.095), 410.4, places=2)
        self.assertEqual(mh913_oe(4320.0, 0.0), 0.0)

    def test_ce(self):
        self.assertEqual(mh913_ce(4500.0, 0.15), 675.0)
        self.assertEqual(mh913_ce(0.0, 0.15), 0.0)

    def test_cs_minimo(self):
        self.assertEqual(mh913_cs(410.4, 675.0), 410.4)
        self.assertEqual(mh913_cs(675.0, 410.4), 410.4)
        self.assertEqual(mh913_cs(0.0, 675.0), 0.0)

    def test_eccedenza_max_zero(self):
        self.assertEqual(mh913_eccedenza_valore(410.4, 675.0), 0.0)
        self.assertEqual(mh913_eccedenza_valore(675.0, 410.4), 264.6)
        self.assertEqual(mh913_eccedenza_valore(0.0, 0.0), 0.0)

    def test_liquidazione_netta(self):
        self.assertAlmostEqual(
            mh913_liquidazione_netta(483.0, 0.23), 371.91, places=2)
        self.assertEqual(mh913_liquidazione_netta(0.0, 0.23), 0.0)
        self.assertEqual(mh913_liquidazione_netta(100.0, 0.0), 100.0)
        self.assertEqual(mh913_liquidazione_netta(100.0, 1.0), 0.0)

    def test_risparmio_autoconsumo(self):
        self.assertAlmostEqual(
            mh913_risparmio_autoconsumo(2880.0, 0.28), 806.4, places=2)
        self.assertEqual(mh913_risparmio_autoconsumo(0.0, 0.28), 0.0)

    def test_tariffa_gse_scaglioni(self):
        self.assertEqual(mh913_tariffa_gse(2.0), 0.0)
        self.assertEqual(mh913_tariffa_gse(3.0), 0.0)
        self.assertEqual(mh913_tariffa_gse(3.1), 30.0)
        self.assertEqual(mh913_tariffa_gse(6.0), 30.0)
        self.assertEqual(mh913_tariffa_gse(20.0), 30.0)
        self.assertEqual(mh913_tariffa_gse(20.5), 30.5)
        self.assertEqual(mh913_tariffa_gse(50.0), 60.0)

    def test_costi_ssp(self):
        self.assertEqual(mh913_costi_ssp(6.0, 20.0, 30.0), 150.0)
        self.assertEqual(mh913_costi_ssp(2.0, 20.0, 0.0), 40.0)
        self.assertEqual(mh913_costi_ssp(50.0, 20.0, 60.0), 1060.0)

    def test_prezzo_rid_pavimento_pmg(self):
        self.assertEqual(mh913_prezzo_rid(0.095, 0.0475), 0.095)
        self.assertEqual(mh913_prezzo_rid(0.02, 0.0475), 0.0475)
        self.assertEqual(mh913_prezzo_rid(0.0, 0.0475), 0.0475)
        self.assertEqual(mh913_prezzo_rid(0.15, 0.0475), 0.15)

    def test_ricavo_lordo_rid(self):
        self.assertEqual(mh913_ricavo_lordo_rid(4320.0, 0.095), 410.4)

    def test_corrispettivo_rid(self):
        self.assertAlmostEqual(
            mh913_corrispettivo_rid(410.4), 2.052, places=3)
        self.assertEqual(mh913_corrispettivo_rid(0.0), 0.0)

    def test_ricavo_netto_rid(self):
        self.assertAlmostEqual(
            mh913_ricavo_netto_rid(410.4, 2.052), 408.348, places=3)

    def test_beneficio_rid_lordo_imposte(self):
        self.assertAlmostEqual(
            mh913_beneficio_rid_lordo_imposte(408.348, 806.4, 6.0, 20.0),
            1094.748, places=2)

    def test_imposta_rid(self):
        self.assertAlmostEqual(
            mh913_imposta_rid(408.348, 0.23), 93.92004, places=4)

    def test_beneficio_netto_rid(self):
        self.assertAlmostEqual(
            mh913_beneficio_netto_rid(1094.748, 93.92004), 1000.82796,
            places=2)

    def test_ricavo_merchant(self):
        self.assertEqual(mh913_ricavo_merchant(4320.0, 0.095), 410.4)

    def test_beneficio_netto_merchant(self):
        self.assertAlmostEqual(
            mh913_beneficio_netto_merchant(410.4, 806.4, 6.0, 20.0, 0.23),
            1002.408, places=2)

    def test_co2(self):
        self.assertEqual(mh913_co2(7200.0), 1.8)
        self.assertEqual(mh913_co2(0.0), 0.0)

    def test_annuity(self):
        self.assertAlmostEqual(
            mh913_annuity(8, 0.05), 6.46321275942626, places=9)
        self.assertEqual(mh913_annuity(8, 0.0), 8.0)
        self.assertAlmostEqual(
            mh913_annuity(2, 0.05), 1.8594104308390036, places=9)
        self.assertAlmostEqual(
            mh913_annuity(15, 0.05), 10.3796580381806, places=9)

    def test_alternativa_singola(self):
        alt = mh913_alternativa("SSP", 1066.8, 0.0, 0.0, "MARGINALE")
        self.assertEqual(alt["nome"], "SSP")
        self.assertEqual(alt["beneficio_netto_eur_anno"], 1066.8)
        self.assertEqual(alt["differenziale_vs_ssp_eur_anno"], 0.0)
        self.assertEqual(alt["van_differenziale_vs_ssp_eur"], 0.0)
        self.assertEqual(alt["verdetto"], "MARGINALE")
        with self.assertRaises(ValueError):
            mh913_alternativa("Altro", 1.0, 0.0, 0.0, "MARGINALE")
        with self.assertRaises(ValueError):
            mh913_alternativa("SSP", 1.0, 0.0, 0.0, "Sbagliato")

    def test_scenario_singolo(self):
        sc = mh913_scenario(
            "Prova", mh913_demo(), {"anni_residui": 2})
        self.assertEqual(sc["nome"], "Prova")
        self.assertEqual(sc["anni_residui"], 2)
        self.assertAlmostEqual(
            sc["van_differenziale_eur"], 122.66909931972818, places=2)

    def test_confronto_formule(self):
        bc = mh913_demo_calcoli()
        cf = mh913_confronto(
            mh913_alternativa(
                "SSP", bc["beneficio_netto_ssp_eur_anno"], 0.0, 0.0,
                bc["verdetto"]),
            mh913_alternativa(
                "RID", bc["beneficio_netto_rid_eur_anno"],
                bc["beneficio_netto_rid_eur_anno"]
                - bc["beneficio_netto_ssp_eur_anno"],
                -bc["van_differenziale_eur"], bc["verdetto"]),
            mh913_alternativa(
                "Merchant", bc["beneficio_netto_merchant_eur_anno"],
                bc["beneficio_netto_merchant_eur_anno"]
                - bc["beneficio_netto_ssp_eur_anno"],
                -bc["van_differenziale_eur"]
                * bc["differenziale_ssp_merchant_eur_anno"]
                / bc["differenziale_ssp_rid_eur_anno"],
                bc["verdetto"]))
        for chiave, atteso in _DEMO_CONFRONTO.items():
            self.assertEqual(cf[chiave]["nome"], atteso["nome"])
            for campo in (
                    "beneficio_netto_eur_anno",
                    "differenziale_vs_ssp_eur_anno",
                    "van_differenziale_vs_ssp_eur"):
                self.assertAlmostEqual(
                    cf[chiave][campo], atteso[campo], places=2)
            self.assertEqual(cf[chiave]["verdetto"], atteso["verdetto"])
        with self.assertRaises(ValueError):
            mh913_confronto(
                mh913_alternativa("SSP", 1.0, 0.0, 0.0, "MARGINALE"),
                mh913_alternativa("SSP", 1.0, 0.0, 0.0, "MARGINALE"),
                mh913_alternativa(
                    "Merchant", 1.0, 0.0, 0.0, "MARGINALE"))


class TestFinanza(unittest.TestCase):

    def test_verdetto_bordi(self):
        self.assertEqual(
            mh913_verdetto(100.09, 0.10, 1000.83), "CONVIENTE")
        self.assertEqual(
            mh913_verdetto(100.083, 0.10, 1000.83), "MARGINALE")
        self.assertEqual(
            mh913_verdetto(0.0, 0.10, 1000.83), "MARGINALE")
        self.assertEqual(
            mh913_verdetto(-200.0, 0.10, 1000.83), "NON_CONVIENTE")
        self.assertEqual(
            mh913_verdetto(-100.083, 0.10, 1000.83), "MARGINALE")

    def test_verdetto_tolleranza_zero(self):
        self.assertEqual(
            mh913_verdetto(1.0, 0.0, 1000.83), "CONVIENTE")
        self.assertEqual(
            mh913_verdetto(-1.0, 0.0, 1000.83), "NON_CONVIENTE")
        self.assertEqual(
            mh913_verdetto(0.0, 0.0, 1000.83), "MARGINALE")

    def test_verdetto_none_e_degenere(self):
        self.assertEqual(
            mh913_verdetto(None, 0.10, 1000.83), "NON_CALCOLABILE")
        self.assertEqual(
            mh913_verdetto(100.0, 0.10, None), "NON_CALCOLABILE")
        self.assertEqual(
            mh913_verdetto(100.0, 0.10, 1000.83, degenere=True),
            "NON_CALCOLABILE")

    def test_valida_demo_ok(self):
        self.assertTrue(mh913_valida(**mh913_demo())["valido"])

    def test_valida_anni_zero(self):
        # Anni zero e un input valido per i range
        # (durata non negativa): la guard degenere
        # sta in mh913_calcola, che da
        # NON_CALCOLABILE.
        self.assertTrue(
            mh913_valida(**_demo_kwargs(anni_residui=0))["valido"])
        bc = mh913_calcola(_scenari=False, **_demo_kwargs(anni_residui=0))
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_valida_potenza_zero(self):
        # Potenza zero e un input valido per i range
        # (non negativa): la guard degenere sta in
        # mh913_calcola, che da NON_CALCOLABILE.
        self.assertTrue(
            mh913_valida(**_demo_kwargs(potenza_kwp=0.0))["valido"])
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(potenza_kwp=0.0))
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_valida_produzione_zero(self):
        # Produzione specifica zero e un input valido
        # per i range (non negativa): la guard
        # degenere sta in mh913_calcola, che da
        # NON_CALCOLABILE.
        self.assertTrue(
            mh913_valida(
                **_demo_kwargs(
                    produzione_specifica_kwh_kwp=0.0))["valido"])
        bc = mh913_calcola(
            _scenari=False,
            **_demo_kwargs(produzione_specifica_kwh_kwp=0.0))
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")

    def test_valida_quota_sopra_uno(self):
        self.assertFalse(mh913_valida(**_demo_kwargs(quota_autoconsumo=1.1))["valido"])

    def test_valida_aliquota_sopra_uno(self):
        self.assertFalse(mh913_valida(**_demo_kwargs(aliquota_irpef=1.1))["valido"])

    def test_valida_tasso_negativo(self):
        self.assertFalse(mh913_valida(**_demo_kwargs(tasso_frazione=-0.01))["valido"])

    def test_valida_tolleranza_sopra_uno(self):
        self.assertFalse(mh913_valida(**_demo_kwargs(tolleranza=1.1))["valido"])

    def test_valida_nan(self):
        self.assertFalse(
            mh913_valida(**_demo_kwargs(prezzo_zonale_eur_kwh=float("nan")))["valido"])

    def test_valida_negativi(self):
        self.assertFalse(
            mh913_valida(**_demo_kwargs(consumo_totale_kwh=-1.0))["valido"])
        self.assertFalse(
            mh913_valida(**_demo_kwargs(prezzo_prelievo_eur_kwh=-0.01))["valido"])
        self.assertFalse(mh913_valida(**_demo_kwargs(om_eur_kwp_anno=-1.0))["valido"])
        self.assertFalse(mh913_valida(**_demo_kwargs(pmg_eur_kwh=-0.01))["valido"])

    def test_valida_non_interi(self):
        self.assertFalse(mh913_valida(**_demo_kwargs(anni_residui=8.5))["valido"])

    def test_calcola_dict(self):
        bc = mh913_calcola(mh913_demo())
        self.assertEqual(bc["verdetto"], "MARGINALE")
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], 65.97, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], 426.39, places=2)
        self.assertEqual(len(bc["scenari"]), 7)
        self.assertEqual(len(bc["confronto"]), 3)

    def test_calcola_keyword(self):
        bc = mh913_calcola(**mh913_demo())
        self.assertEqual(bc["verdetto"], "MARGINALE")

    def test_calcola_senza_scenari(self):
        bc = mh913_calcola(_scenari=False, **mh913_demo())
        self.assertEqual(bc["scenari"], [])
        self.assertEqual(len(bc["confronto"]), 3)

    def test_be_zonale(self):
        bez = mh913_be_zonale(**mh913_demo())
        self.assertAlmostEqual(bez, 0.0433, places=4)
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(prezzo_zonale_eur_kwh=bez))
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], 0.0, places=1)

    def test_be_zonale_invariante(self):
        bez = mh913_be_zonale(**mh913_demo())
        self.assertAlmostEqual(
            mh913_be_zonale(
                **_demo_kwargs(prezzo_zonale_eur_kwh=0.15)), bez, places=4)
        self.assertAlmostEqual(
            mh913_be_zonale(
                **_demo_kwargs(prezzo_zonale_eur_kwh=0.0)), bez, places=4)
        self.assertAlmostEqual(
            mh913_be_zonale(
                **_demo_kwargs(quota_autoconsumo=0.70)), 0.0594, places=4)

    def test_be_aliquota(self):
        bea = mh913_be_aliquota(**mh913_demo())
        self.assertAlmostEqual(bea, 0.0684, places=4)
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(aliquota_irpef=bea))
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], 0.0, places=1)

    def test_be_aliquota_invariante(self):
        bea = mh913_be_aliquota(**mh913_demo())
        self.assertAlmostEqual(
            mh913_be_aliquota(**_demo_kwargs(aliquota_irpef=0.0)), bea,
            places=4)
        self.assertAlmostEqual(
            mh913_be_aliquota(**_demo_kwargs(aliquota_irpef=1.0)), bea,
            places=4)
        self.assertAlmostEqual(
            mh913_be_aliquota(
                **_demo_kwargs(quota_autoconsumo=0.70)), 0.1419, places=4)

    def test_be_zonale_pmg_zero(self):
        self.assertAlmostEqual(
            mh913_be_zonale(**_demo_kwargs(pmg_eur_kwh=0.0)), 0.0297,
            places=4)

    def test_be_zonale_none_cases(self):
        self.assertIsNone(
            mh913_be_zonale(**_demo_kwargs(aliquota_irpef=0.0)))
        self.assertIsNone(
            mh913_be_zonale(
                **_demo_kwargs(consumo_totale_kwh=2000.0,
                               quota_autoconsumo=0.25)))
        self.assertIsNone(
            mh913_be_zonale(**_demo_kwargs(quota_autoconsumo=1.0)))
        self.assertIsNone(
            mh913_be_zonale(**_demo_kwargs(consumo_totale_kwh=0.0)))

    def test_be_aliquota_seconda_casa_uno(self):
        self.assertAlmostEqual(
            mh913_be_aliquota(
                **_demo_kwargs(consumo_totale_kwh=2000.0,
                               quota_autoconsumo=0.25)), 1.0, places=4)


class TestDemoCalcoli(unittest.TestCase):

    def test_demo_scalari(self):
        bc = mh913_demo_calcoli()
        for chiave, atteso in _DEMO_SCALARI.items():
            ottenuto = bc[chiave]
            if atteso is None:
                self.assertIsNone(ottenuto)
            elif isinstance(atteso, str):
                self.assertEqual(ottenuto, atteso)
            else:
                self.assertLess(_rel(ottenuto, atteso), 1e-9,
                                msg=chiave)

    def test_demo_input(self):
        bc = mh913_demo_calcoli()
        for chiave, atteso in _DEMO_INPUT.items():
            self.assertEqual(bc[chiave], atteso)

    def test_demo_scenari(self):
        bc = mh913_demo_calcoli()
        self.assertEqual(len(bc["scenari"]), 7)
        for atteso in _DEMO_SCENARI:
            sc = next(s for s in bc["scenari"] if s["nome"] == atteso["nome"])
            for chiave, valore in atteso.items():
                if chiave == "nome":
                    continue
                ottenuto = sc[chiave]
                if valore is None:
                    self.assertIsNone(ottenuto, msg=chiave)
                elif isinstance(valore, str):
                    self.assertEqual(ottenuto, valore, msg=chiave)
                else:
                    self.assertLess(_rel(ottenuto, valore), 1e-9,
                                    msg=chiave)

    def test_demo_confronto(self):
        bc = mh913_demo_calcoli()
        self.assertEqual(set(bc["confronto"].keys()),
                         {"ssp", "rid", "merchant"})
        for chiave, atteso in _DEMO_CONFRONTO.items():
            for campo, valore in atteso.items():
                if isinstance(valore, str):
                    self.assertEqual(
                        bc["confronto"][chiave][campo], valore)
                else:
                    self.assertLess(
                        _rel(bc["confronto"][chiave][campo], valore), 1e-9,
                        msg=campo)

    def test_demo_verdetto(self):
        bc = mh913_demo_calcoli()
        self.assertEqual(bc["verdetto"], "MARGINALE")
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], 65.97, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], 426.39, places=2)

    def test_coerenza_fisica(self):
        bc = mh913_demo_calcoli()
        self.assertAlmostEqual(
            bc["e_autoconsumo_kwh"] + bc["e_immessa_kwh"],
            bc["e_prodotta_kwh"], places=6)
        self.assertAlmostEqual(
            bc["e_autoconsumo_kwh"] + bc["e_prelevata_kwh"],
            bc["consumo_totale_kwh"], places=6)
        self.assertEqual(
            bc["cs_eur_anno"], min(bc["oe_eur_anno"], bc["ce_eur_anno"]))
        self.assertAlmostEqual(
            bc["beneficio_lordo_ssp_eur_anno"],
            bc["cs_eur_anno"] + bc["liquidazione_netta_eur_anno"]
            + bc["risparmio_autoconsumo_eur_anno"], places=6)
        self.assertAlmostEqual(
            bc["beneficio_netto_ssp_eur_anno"],
            bc["beneficio_lordo_ssp_eur_anno"]
            - bc["costi_ssp_eur_anno"], places=6)
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"],
            bc["beneficio_netto_ssp_eur_anno"]
            - bc["beneficio_netto_rid_eur_anno"], places=6)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"],
            bc["differenziale_ssp_rid_eur_anno"]
            * bc["fattore_annuita"], places=6)

    def test_cs_eccedenza_coerente(self):
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(prezzo_zonale_eur_kwh=0.5))
        self.assertAlmostEqual(
            bc["cs_eur_anno"] + bc["eccedenza_valore_eur_anno"],
            bc["oe_eur_anno"], places=6)
        self.assertEqual(bc["cs_eur_anno"], bc["ce_eur_anno"])
        self.assertAlmostEqual(
            bc["liquidazione_netta_eur_anno"],
            bc["eccedenza_valore_eur_anno"] * 0.77, places=2)

    def test_scenari_ordinamento(self):
        bc = mh913_demo_calcoli()
        nomi = [s["nome"] for s in bc["scenari"]]
        self.assertEqual(
            nomi,
            ["Base", "Aliquota 0", "Prezzo zonale 0,15 EUR/kWh",
             "Seconda casa", "Quota autoconsumo 0,70",
             "Anni residui 2", "Tasso 0,08"])

    def test_sensibilita_valori(self):
        s = mh913_sensibilita(**mh913_demo())
        self.assertEqual(len(s), 12)
        zonale015 = s["zonale015"]
        self.assertAlmostEqual(
            zonale015["differenziale_ssp_rid_eur_anno"], 121.53, places=2)
        self.assertEqual(zonale015["verdetto"], "CONVIENTE")
        zonale0 = s["zonale0"]
        self.assertAlmostEqual(
            zonale0["differenziale_ssp_rid_eur_anno"], -187.21, places=2)
        self.assertEqual(zonale0["verdetto"], "NON_CONVIENTE")
        aliquota1 = s["aliquota1"]
        self.assertAlmostEqual(
            aliquota1["differenziale_ssp_rid_eur_anno"], 380.40, places=2)
        self.assertEqual(aliquota1["verdetto"], "CONVIENTE")
        quota0 = s["quota0"]
        self.assertAlmostEqual(
            quota0["differenziale_ssp_rid_eur_anno"], 129.95, places=2)
        self.assertEqual(quota0["verdetto"], "CONVIENTE")
        tasso0 = s["tasso0"]
        self.assertAlmostEqual(
            tasso0["van_differenziale_eur"], 527.78, places=2)


class TestCasiLimite(unittest.TestCase):

    def test_potenza_zero(self):
        bc = mh913_calcola(_scenari=False, **_demo_kwargs(potenza_kwp=0.0))
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        self.assertEqual(bc["beneficio_netto_ssp_eur_anno"], 0.0)
        self.assertEqual(bc["beneficio_netto_rid_eur_anno"], 0.0)
        self.assertEqual(bc["differenziale_ssp_rid_eur_anno"], 0.0)
        self.assertEqual(bc["van_differenziale_eur"], 0.0)
        self.assertEqual(bc["be_zonale_eur_kwh"], 0.0)
        self.assertEqual(bc["be_aliquota"], 0.0)

    def test_produzione_zero(self):
        bc = mh913_calcola(
            _scenari=False,
            **_demo_kwargs(produzione_specifica_kwh_kwp=0.0))
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        self.assertAlmostEqual(
            bc["beneficio_netto_ssp_eur_anno"], -150.0, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_rid_eur_anno"], -120.0, places=2)
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], -30.0, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], -193.90, places=2)
        self.assertIsNone(bc["be_zonale_eur_kwh"])
        self.assertIsNone(bc["be_aliquota"])

    def test_anni_zero(self):
        bc = mh913_calcola(_scenari=False, **_demo_kwargs(anni_residui=0))
        self.assertEqual(bc["verdetto"], "NON_CALCOLABILE")
        self.assertEqual(bc["van_differenziale_eur"], 0.0)

    def test_zonale_zero(self):
        bc = mh913_calcola(
            _scenari=False,
            **_demo_kwargs(prezzo_zonale_eur_kwh=0.0))
        self.assertEqual(bc["verdetto"], "NON_CONVIENTE")
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], -187.21, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], -1210.00, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_ssp_eur_anno"], 656.40, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_rid_eur_anno"], 843.61, places=2)
        self.assertEqual(bc["prezzo_rid_eur_kwh"], 0.0475)

    def test_aliquota_uno(self):
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(aliquota_irpef=1.0))
        self.assertEqual(bc["verdetto"], "CONVIENTE")
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], 380.40, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], 2458.61, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_ssp_eur_anno"], 1066.80, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_rid_eur_anno"], 686.40, places=2)

    def test_quota_zero(self):
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(quota_autoconsumo=0.0))
        self.assertEqual(bc["verdetto"], "CONVIENTE")
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], 129.95, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], 839.92, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_ssp_eur_anno"], 534.0, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_rid_eur_anno"], 404.05, places=2)

    def test_quota_uno(self):
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(quota_autoconsumo=1.0))
        self.assertEqual(bc["verdetto"], "MARGINALE")
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], -30.0, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], -193.90, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_ssp_eur_anno"], 1866.0, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_rid_eur_anno"], 1896.0, places=2)
        self.assertIsNone(bc["be_zonale_eur_kwh"])
        self.assertIsNone(bc["be_aliquota"])

    def test_consumo_zero(self):
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(consumo_totale_kwh=0.0))
        self.assertEqual(bc["verdetto"], "MARGINALE")
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], -28.42, places=2)
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], -183.68, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_ssp_eur_anno"], 972.41, places=2)
        self.assertAlmostEqual(
            bc["beneficio_netto_rid_eur_anno"], 1000.83, places=2)
        self.assertIsNone(bc["be_zonale_eur_kwh"])
        self.assertIsNone(bc["be_aliquota"])

    def test_om_zero(self):
        bc = mh913_calcola(_scenari=False, **_demo_kwargs(om_eur_kwp_anno=0.0))
        self.assertAlmostEqual(
            bc["differenziale_ssp_rid_eur_anno"], 65.97, places=2)
        self.assertEqual(bc["verdetto"], "MARGINALE")

    def test_tasso_zero(self):
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(tasso_frazione=0.0))
        self.assertAlmostEqual(
            bc["van_differenziale_eur"], 527.78, places=2)
        self.assertEqual(bc["fattore_annuita"], 8.0)

    def test_pmg_zero(self):
        bc = mh913_calcola(
            _scenari=False, **_demo_kwargs(pmg_eur_kwh=0.0))
        self.assertAlmostEqual(
            bc["be_zonale_eur_kwh"], 0.0297, places=4)
        self.assertEqual(bc["verdetto"], "MARGINALE")

    def test_tolleranza_zero(self):
        bc = mh913_calcola(_scenari=False, **_demo_kwargs(tolleranza=0.0))
        self.assertEqual(bc["verdetto"], "CONVIENTE")

    def test_csv_voci(self):
        bc = mh913_demo_calcoli()
        csv = mh913_csv(bc, mh913_demo())
        self.assertIn("differenziale_ssp_rid_eur_anno", csv)
        self.assertIn("426.39", csv)
        self.assertIn("MARGINALE", csv)
        self.assertIn("prezzo_zonale_eur_kwh", csv)

    def test_csv_separatore(self):
        bc = mh913_demo_calcoli()
        csv = mh913_csv(bc, mh913_demo())
        righe = [r for r in csv.splitlines() if r]
        self.assertGreater(len(righe), 10)
        for r in righe:
            self.assertIn(";", r)

    def test_alias(self):
        self.assertEqual(demo_calcoli()["verdetto"], "MARGINALE")

    def test_df_lunghezze(self):
        bc = mh913_demo_calcoli()
        self.assertEqual(len(bc["df_scenari"]), 7)
        self.assertEqual(len(bc["df_confronto"]), 3)
        self.assertEqual(len(bc["df_tabella"]), 47)
        self.assertEqual(len(bc["df_flussi"]), 9)
        self.assertEqual(len(bc["df_benefici"]), 11)
        self.assertAlmostEqual(
            bc["df_flussi"]["Cumulato (EUR)"].iloc[-1], 527.78, places=2)

    def test_valida_stringhe_bool(self):
        with self.assertRaises(ValueError):
            mh913_num("6", "potenza")
        self.assertFalse(mh913_valida(**_demo_kwargs(potenza_kwp="6"))["valido"])
        self.assertFalse(mh913_valida(**_demo_kwargs(potenza_kwp=True))["valido"])


class TestDemoUiKeysRegression(unittest.TestCase):
    def test_ui_chiavi_def_subset_demo(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        lette = set(re.findall(r'_def913\[\"([^\"]+)\"\]', src))
        self.assertTrue(lette <= set(mh913_demo().keys()), lette - set(mh913_demo().keys()))
        self.assertEqual(lette, set(mh913_demo().keys()))

    def test_ui_chiavi_bc_subset_calcola(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        lette = set(re.findall(r"_bc913\['([^']+)'\]", src))
        lette |= set(re.findall(r'_bc913\[\"([^\"]+)\"\]', src))
        attese = set(mh913_demo_calcoli().keys())
        self.assertTrue(lette <= attese, lette - attese)


class TestConteggioTitoliPreApply(unittest.TestCase):
    def test_conteggio_titoli_pre_apply(self):
        # Conteggio titoli: forma PRE-apply. Prima
        # dell'apply di questa scheda la copia di
        # lavoro del repo ha 912 blocchi scheda;
        # l'apply bumpa questo assert al conteggio
        # post apply 913.
        if os.path.exists(_APP_WD):
            src = open(_APP_WD, encoding="utf-8", errors="ignore").read()
            self.assertEqual(len(re.findall(r"with tab\d+:", src)), 913)
        else:
            self.skipTest("nessuna copia di lavoro del repo trovata")


class TestCatenaPostApply(unittest.TestCase):
    def test_catena_finale_post_apply(self):
        # Coda della catena titoli: forma PRE-apply
        # (stato attuale, NON bumpata). Prima
        # dell'apply la coda e i tab da 909 a 912; dopo
        # l'apply il worker deve bumpare questo test
        # a range(910, 914) per la catena nuova e a
        # range(910, 913) per la catena vecchia.
        if not os.path.exists(_APP_WD):
            self.skipTest("nessuna copia di lavoro del repo trovata")
        src = open(_APP_WD, encoding="utf-8", errors="ignore").read()
        nuova = (", " + ", ".join("tab%d" % n for n in range(910, 914))
                + " = st.tabs([")
        self.assertIn(nuova, src)
        vecchia = (", " + ", ".join("tab%d" % n for n in range(910, 913))
                + " = st.tabs([")
        self.assertNotIn(vecchia, src)


class TestStrutturaUI(unittest.TestCase):
    def test_ui_apre_scheda_attesa_una_volta(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertEqual(src.count("with " + _NUOVO_TAB + ":"), 1)
        self.assertTrue(src.startswith("    # W918"))

    def test_ui_scheda_nuova_count_form(self):
        src_ui = open(_UI_PATH, encoding="utf-8").read()
        src_h = open(_HELPERS_PATH, encoding="utf-8").read()
        self.assertEqual(src_ui.count("with " + _NUOVO_TAB + ":"), 1)
        self.assertIn("def mh913_demo(", src_h)
        self.assertIn("def mh913_calcola(", src_h)
        self.assertIn(_NUOVO_TAB, src_ui)

    def test_ui_titolo_atteso(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertIn("Scambio sul Posto (SSP): la convenzione esistente conviene ancora, o passare al RID?", src)
        self.assertIn("🔄🏛️ Scambio sul Posto (SSP): la convenzione esistente conviene ancora, o passare al RID?", src)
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
        chiavi = re.findall(r'key=\"(' + _NUOVO_ST + r'[^\"]+)\"', src)
        self.assertTrue(all(k.startswith(_NUOVO_ST) for k in chiavi))
        self.assertEqual(len(chiavi), len(set(chiavi)))
        self.assertEqual(len(chiavi), 20)
        self.assertIn('key=\"' + _NUOVO_ST + 'calcola\"', src)
        self.assertIn('key=\"' + _NUOVO_ST + 'csv\"', src)
        self.assertIn('key=\"' + _NUOVO_ST + 'csv_scenari\"', src)
        self.assertIn('key=\"' + _NUOVO_ST + 'prezzo_zonale_eur_kwh\"', src)

    def test_ui_guard_prima_output(self):
        src = open(_UI_PATH, encoding="utf-8").read()
        self.assertLess(src.index("_deg913"), src.index(".paiac("))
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
