# Regole per il lavoro sui libri di studio

## Struttura della repo
- I libri sono progetti Quarto di tipo `book` in `books/<nome-libro>/`,
  ognuno con il proprio `_quarto.yml`, pubblicati in una sottocartella del sito.
- Il sito collega ogni libro con una scheda nel listing della sezione pertinente.
- I materiali di partenza stanno in `_sources/<progetto>/`: sono cloni di repo
  private separate. `_sources/` è in .gitignore e non va MAI committata
  nella repo del garden. Commit dei materiali, INVENTARIO.md e REPORT.md
  solo nella repo privata del progetto.

## Metodo di lavoro: sempre in due fasi
1. Analisi: inventario dei materiali (INVENTARIO.md) e report di confronto
   o proposta di struttura (REPORT.md). Nessuna modifica ai libri.
2. Costruzione: solo dopo l'ok esplicito dell'utente, a blocchi di capitoli,
   su un branch dedicato, con verifica `quarto render`/`quarto preview`
   prima di ogni commit.

Eccezione: per il libro di matematica il prompt dell'utente sul capitolo vale
come ok e sostituisce `REPORT.md`.

## Schema di ogni capitolo
- "In breve": riassunto di 3–5 righe.
- Contenuto con definizioni, esempi svolti, eventuali grafici.
- "Punti chiave": elenco di ciò che va saputo.
- "Da collegare": rimandi a capitoli, esercizi e domande collegate.
- Esercizi con soluzione in callout collassati
  (::: {.callout-tip collapse="true"}).

## Regole sui contenuti
- Formule in LaTeX: $...$ in linea, $$...$$ a parte.
- Rielaborare sempre con parole proprie: mai copiare il testo delle slide
  o dei libri di partenza.
- Mai citare docenti o autori di appunti come autori o fonti. Libri e siti
  pubblicati invece si citano, autori compresi.
- Calcoli ed esercizi numerici verificati eseguendo codice; programmi ASP
  verificati con clingo quando possibile.
- Grafici generati con codice Python nelle pagine (execute: freeze: auto).
- Lingua: italiano.

## Libro di matematica (`books/matematica/`)
Regole specifiche, in aggiunta a quelle generali.
- Libro unico sui fondamenti di matematica per l'informatica. I 5 grandi
  capitoli sono parti del libro Quarto, ognuna divisa in più pagine:
  logica e matematica discreta; analisi; algebra lineare; probabilità e
  statistica; cenni di calcolo numerico.
- Scopo: gli argomenti utili a capire l'informatica e un ripasso veloce.
  Niente teoria che non serva a questo.
- Livello: corso universitario introduttivo. Spiegazioni chiare, lineari
  e intuitive; formule, brevi esercizi e grafici dove aiutano.
- Un solo grande capitolo alla volta, seguendo il prompt dell'utente sui
  contenuti. Non anticipare i capitoli successivi.
- Per ogni grande capitolo: branch dedicato, sito generato senza errori con
  `scripts/render.sh`, formule controllate con `scripts/verifica_katex.py`,
  pull request. Il merge si fa solo dopo l'ok dell'utente.
- I materiali in `_sources/matematica/` sono una guida parziale e contengono
  errori: verificare ogni formula ed esempio. Integrare con la propria
  conoscenza e con risorse affidabili trovate online, citando le fonti usate
  senza copiarne i testi.
- Grafici interattivi solo quando muovere un parametro chiarisce il concetto.
  Devono funzionare in un sito statico, senza un server Python: per esempio
  Plotly con slider.
- La pubblicazione non esegue Python: `_freeze/` va committata insieme alle
  pagine.
