# Guida ai branch principali del `DDTree`

Tree: `SimpleMiniSNTupler/DDTree`. Ogni evento contiene **un solo dimuone selezionato**, formato da due muoni ("gambe" o *leg*).

Tipi di muone:
- **DSA** (Displaced StandAlone): ricostruito solo con il sistema a muoni. Funziona anche per muoni molto displaced, ma ha una risoluzione peggiore.
- **TMS** (Tracker + Muon System): muone con una traccia nel tracker. Ha una risoluzione migliore.
- **DGL** (Displaced GLobal): fit globale (tracker + camere a muoni) ottimizzato per muoni displaced.

**Convenzione:** chiamiamo **dTMS** un muone che è un TMS *oppure* un DGL. Purtroppo nel codice e nei nomi dei branch spesso per semplicità si usa il termine TMS per indicare un dTMS.

Categorie di dimuone:
- **HYB** (DSA-dTMS): un muone DSA e un muone dTMS.
- **dTMS-dTMS**: entrambi i muoni sono dTMS. Nel codice e nei nomi delle cartelle questa categoria spesso è indicata semplicemente `TMS`.


## Variabili della coppia (uno scalare per evento)

| Branch | Significato |
|---|---|
| `dim_mass` | Massa invariante dei due muoni [GeV] |
| `dim_deltaR` | $\Delta R = \sqrt{(\Delta\eta)^2 + (\Delta\phi)^2}$ tra i due muoni |
| `dim_deta` | $\Delta\eta$ tra i due muoni |
| `dim_dphi` | $\Delta\phi$ tra i due muoni |
| `dim_cosAlpha` | Coseno dell'angolo 3D tra i due muoni. Valori vicini a $-1$ indicano muoni back-to-back, tipico dei cosmici. |
| `dim_met` | Energia trasversa mancante dell'evento [GeV] |

## Classificazione dei muoni

### `dim_REP_id` (un valore per muone)

Dice da quale ricostruzione proviene il muone, cioè se il DSA iniziale è stato **sostituito** (*REPlaced*) da un muone migliore:

| Valore | Significato |
|---|---|
| `0` | DSA puro, nessuna sostituzione |
| `1` | Il DSA è stato sostituito dal DGL corrispondente |
| `2` | Il DSA è stato sostituito da un TMS perché non esisteva un DGL |
| `3` | Il DSA è stato sostituito da un TMS perché era migliore del DGL |


### `dim_rank_type_sorted` (un valore per muone)

Tipo di muone: `0` = DSA, `1` = dTMS.

### Flag di identificazione (un valore per muone)

| Branch | Significato |
|---|---|
| `dim_isDisp` | `1` se il muone è un DGL (displaced), `0` se è un TMS, `-1` se è un DSA (per cui il flag non si applica) |
| `dim_isTracker` | Muone "tracker": la traccia nel tracker è stata associata a segmenti nelle camere a muoni |
| `dim_isGlobal` | Muone "global": hit del tracker e delle camere a muoni sono fittati insieme in un'unica traccia |

Per un DSA questi flag valgono `-1`.

## Grandezze cinematiche e parametro d'impatto

Dall'immagine si vede che cosa sono $p_T$ (impulso trasverso, cioè la proiezione dell'impulso sul piano perpendicolare al fascio), $\eta$ (pseudorapidità, legata all'angolo $\theta$ rispetto al fascio) e $\phi$ (angolo azimutale attorno al fascio).

<img src="../images/cms_coordinate_system.png" alt="Sistema di coordinate: pT, eta, phi" width="700">

Dall'immagine si vede che cos'è il parametro d'impatto trasverso $d_0$: la distanza minima nel piano trasverso tra la traiettoria del muone e il vertice primario (PV). Per un muone displaced, nato in un vertice secondario (SV) a distanza $L_{xy}$, $d_0$ è grande.

<img src="../images/decay_diagram.png" alt="Parametro d'impatto d0 e distanza Lxy" width="500">

## Categoria HYB (DSA-dTMS)

Le variabili del muone DSA sono in `dim_dsa_*`, quelle del muone dTMS in `dim_tms_*`. Hanno lo stesso significato per i due muoni e sono scalari (un valore per evento).

| Branch (`dim_dsa_*` / `dim_tms_*`) | Significato |
|---|---|
| `pt`, `eta`, `phi` | Cinematica del muone [GeV] |
| `ptError` | Incertezza su $p_T$ [GeV] |
| `d0`, `d0sig` | Parametro d'impatto trasverso [cm] e la sua significanza ($d_0/\sigma_{d_0}$) |
| `dz`, `dzsig` | Parametro d'impatto longitudinale [cm] e la sua significanza |
| `nDTHits`, `nDTStations` | Numero di hit e di stazioni nelle DT (camere del barrel) |
| `nCSCHits`, `nCSCStations` | Numero di hit e di stazioni nelle CSC (camere degli endcap) |
| `nMuonHits` | Numero totale di hit nel sistema a muoni (DT + CSC) |
| `nSegments` | Numero di segmenti nelle camere a muoni (DT + CSC) |
| `normchi2` | $\chi^2/\text{ndf}$ della *best track* del muone |
| `normglobchi2` (solo dTMS) | $\chi^2/\text{ndf}$ del fit globale (tracker + camere a muoni) |
| `pfIso`, `pfIsoRel` | Isolamento particle-flow: energia delle altre particelle in un cono attorno al muone, assoluta e divisa per $p_T$ |
| `trackIso` | Isolamento calcolato con le sole tracce cariche |
| `time` (solo DSA) | Tempo di arrivo del muone nelle camere [ns]. Utile contro i cosmici e i muoni fuori tempo. |

## Categoria dTMS-dTMS

Qui i branch sono **array di lunghezza 2**, un valore per muone. I muoni sono ordinati per carica:

| Caso | `[0]` | `[1]` |
|---|---|---|
| Coppia di segno opposto | muone positivo | muone negativo |
| Coppia dello stesso segno | ordine casuale | |

Per esempio, in una coppia di segno opposto `dim_pt[:, 0]` è il $p_T$ del muone positivo. Per la distribuzione di tutti i muoni basta appiattire l'array.

> Attenzione
> Le variabili di carica (`dim_charge`, `dim_charge_1`, `dim_charge_2`) **non** seguono l'ordinamento descritto sopra: `dim_charge[:, 0]` non corrisponde necessariamente a `dim_pt[:, 0]`. Meglio non usarle per il singolo muone. Usare solo per il segno della coppia: `dim_charge_1 * dim_charge_2 == -1` per una coppia di segno opposto (OS), `== +1` per lo stesso segno (SS).

### Cinematica e parametri d'impatto

| Branch | Significato |
|---|---|
| `dim_pt`, `dim_eta`, `dim_phi` | Cinematica del muone |
| `dim_ptError`, `dim_relptError` | $\sigma(p_T)$ e $\sigma(p_T)/p_T$ |
| `dim_ptOverMass` | $p_T$ del muone diviso `dim_mass` |
| `dim_d0sig`, `dim_dzsig` | Significanza dei parametri d'impatto trasverso e longitudinale |

### Qualità del fit

| Branch | Significato |
|---|---|
| `dim_normchi2` | $\chi^2/\text{ndf}$ della *best track* del muone |
| `dim_normglobchi2` | $\chi^2/\text{ndf}$ del fit globale (tracker + camere a muoni insieme). Vale `-1` per un DSA. |

### Hit nel sistema a muoni

| Branch | Significato |
|---|---|
| `dim_nMuonHits` | Hit totali nelle camere a muoni |
| `dim_nDTHits`, `dim_nDTStations` | Hit e stazioni nelle DT (barrel) |
| `dim_nCSCHits`, `dim_nCSCStations` | Hit e stazioni nelle CSC (endcap) |
| `dim_nMatchedStations` | Stazioni con segmenti che sono considerati buoni in associazione alla traccia interna del tracker |

### Hit nel tracker

| Branch | Significato |
|---|---|
| `dim_nPixelHits` | Hit nel rivelatore a pixel, la parte più interna del tracker |
| `dim_nTrackerHits` | Hit validi nel tracker |
| `dim_nTrackerLayers` | Strati del tracker con almeno un hit |
| `dim_nTotalTkHits`, `dim_nMissingTkHits` | Hit totali attesi e hit mancanti lungo la traiettoria |
| `dim_fracValidTkHits` | Frazione di hit validi sul totale |

### Isolamento

| Branch | Significato |
|---|---|
| `dim_pfIso`, `dim_pfIsoRel` | Isolamento particle-flow, assoluto e relativo a $p_T$ cioè `dim_pfIso / dim_pt` |
| `dim_trackIso` | Isolamento con le sole tracce cariche |

L'isolamento con le tracce tiene conto esclusivamente delle tracce cariche ricostruite nel tracker, mentre l'isolamento particle-flow considera anche anche i depositi di energia nei calorimetri (importante ad esempio per particelle neutre).