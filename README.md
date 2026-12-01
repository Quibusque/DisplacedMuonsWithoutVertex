# DisplacedMuonsWithoutVertex

Analisi di muoni displaced (smuon, categorie HYB e dTMS-dTMS) da ntuple ROOT.

## Prima di cominciare

Per far girare il codice serve Python con alcune librerie. Il modo più semplice è usare **Miniconda**, che installa Python e permette di creare degli *environment*: ambienti isolati con le loro versioni delle librerie, che non interferiscono con il resto del sistema.

Per installare Miniconda segui le istruzioni ufficiali per il tuo sistema operativo: https://www.anaconda.com/docs/getting-started/miniconda/install

Poi crea un environment chiamato `pyhep-analysis` con Python 3.12 e le librerie necessarie (ci vuole qualche minuto):

```bash
conda create -n pyhep-analysis -c conda-forge \
    python=3.12 \
    awkward uproot mplhep numpy pandas statsmodels \
    scipy vector jupyter ipykernel root
```

Cosa contiene, in breve:

- `uproot`: legge i file ROOT senza bisogno di installare ROOT
- `awkward`: array con lunghezza variabile per evento (es. un numero diverso di muoni per evento)
- `numpy`, `pandas`, `scipy`, `statsmodels`: calcolo numerico, tabelle e statistica
- `vector`: quadrivettori (massa invariante, ΔR, …)
- `mplhep`: grafici in stile fisica delle alte energie (basato su matplotlib)
- `jupyter`, `ipykernel`: per usare i notebook
- `root`: Framework ROOT per l'analisi dei dati

Ogni volta che apri un nuovo terminale per lavorare all'analisi, attiva l'environment:

```bash
conda activate pyhep-analysis
```

## Uso

Imposta `FILE_INPUT_DIR` in `config.json` ed esegui gli script dalla cartella principale del progetto.

Esempi base di utilizzo per fare istogrammi:

```bash
python3 plot_kinematics.py
```

Esempi base di utilizzo per fare selezioni o tagli:

```bash
python3 select_muons.py
```

Breve spiegazione delle variabili principali: [docs/guida_variabili.md](docs/guida_variabili.md).

## La selezione dell'analisi

Le ntuple contengono eventi su cui sono già stati applicati la maggior parte degli tagli scelti per l'analisi. I tagli da aggiungere per guardare solo la cosiddetta regione di segnale sono:

- richiediamo muoni isolati per ridurre il background. Come isolamento richiediamo per entrambi i muoni:
  - isolamento particle-flow relativo < 0.15
  - isolamento tracker assoluto < 5 GeV
- opposite sign (OS) tra i due muoni
- Requisiti su $d_0$ significance (cioè $d_0/\sigma_{d_0}$):
  - Nella categoria dTMS-dTMS: $d_0/\sigma_{d_0} > 18$ per entrambi i muoni
  - Nella categoria HYB: $d_0/\sigma_{d_0} > 4$ per il DSA e $d_0/\sigma_{d_0} > 18$ per il dTMS.

## Utilizzo di ROOT vs uproot

Per l'analisi delle ntuple ROOT è possibile seguire due approcci alternativi:

- [uproot + Awkward Array](https://uproot.readthedocs.io/en/latest/basic.html): permette di leggere i dati dai file ROOT e manipolarli attraverso array a lunghezza variabile (jagged arrays), effettuando selezioni mediante maschere booleane sia a livello di particella sia a livello di evento.

- [ROOT RDataFrame](https://root.cern/doc/v638/classROOT_1_1RDataFrame.html): permette di analizzare i dati definendo una sequenza di operazioni, senza scrivere esplicitamente cicli sugli eventi. `Define` consente di definire nuove variabili o selezionare particelle, mentre `Filter` permette di selezionare interi eventi.

A differenza di uproot e awkward, che operano su array caricati in memoria, RDataFrame esegue le operazioni soltanto quando viene richiesto un risultato (lazy evaluation) e supporta nativamente il processamento parallelo degli eventi. Entrambi gli approcci sono validi e producono gli stessi risultati, ma RDataFrame è più efficiente specialmente per dataset di grandi dimensioni.
