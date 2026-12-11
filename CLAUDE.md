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
- Mai citare persone (docenti, autori di appunti) come autrici o fonti.
- Calcoli ed esercizi numerici verificati eseguendo codice; programmi ASP
  verificati con clingo quando possibile.
- Grafici generati con codice Python nelle pagine (execute: freeze: auto).
- Lingua: italiano.