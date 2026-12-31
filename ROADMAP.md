# Roadmap del Digital Garden

I prossimi passi, in ordine di priorità. Il libro di matematica parte per
primo; la bio può procedere in parallelo. Ogni lavoro ha il suo branch e la
sua pull request. Questo file sta nella repo ma non viene pubblicato nel sito.

Le voci segnate con *(proposta)* sono suggerimenti ancora da confermare.

## 1. Libro: fondamenti di matematica per l'IA e l'informatica

**Obiettivo:** un libro ampio e approfondito, costruito una sezione alla volta.
Non si apre una sezione finché la precedente non è conclusa.

- [ ] Impianto del libro: indice generale, notazione comune, progetto Quarto
      in `books/`
- [ ] Logica e matematica discreta
- [ ] Analisi
- [ ] Algebra lineare
- [ ] Probabilità e statistica

Per ogni sezione valgono le regole di `CLAUDE.md`: prima l'analisi dei
materiali e la proposta di struttura, poi la scrittura a blocchi di capitoli
dopo l'ok.

**Materiali:** repo privata
`massimovaresio/materiali-matematica-per-informatica`, da clonare in
`_sources/matematica/` (ignorata da git). I file li carica e li organizza
Massimo: non vanno spostati né rinominati. Sono solo tracce, che Claude amplia
con la propria conoscenza.

**Da dove ripartire** (il lavoro prosegue nel Codespace):

1. Leggere i materiali in `_sources/matematica/`, così come sono organizzati.
   *(proposta)* Si comincia da logica e matematica discreta, che dà il
   linguaggio usato nelle altre sezioni.
2. Chiedere a Massimo a cosa gli serve il libro (esame, ripasso o basi per
   l'IA) e da che livello parte.
3. Fase di analisi: scrivere `INVENTARIO.md` e `REPORT.md` nella repo dei
   materiali, con la proposta dei capitoli della sola prima sezione e
   dell'impianto comune (indice generale, notazione).
4. Fermarsi e aspettare l'ok. Prima non si crea nulla in `books/`.
5. Costruire a blocchi di capitoli, su un branch dedicato. Per l'impostazione
   tecnica si può prendere a modello `books/rclc/`.

*(proposta)* Il libro `books/rclc/` tratta già la logica proposizionale e del
primo ordine: qui tenere le basi e rimandare a quei capitoli per il resto.

**Da decidere:** l'ordine definitivo delle sezioni ed eventuali altre sezioni.

## 2. Bio e CV

**Obiettivo:** presentarsi nel sito e tenere il CV aggiornato in un solo punto.

- [ ] Pagina bio, che rielabora i contenuti della repo `massimovaresio`
- [ ] CV aggiornato dentro la pagina bio: è l'unica versione da modificare
- [ ] Pulsante per scaricare il CV in PDF
- [ ] Home: breve bio con rimando alla pagina bio
- [ ] *(proposta)* PDF generato da Quarto dallo stesso testo della pagina, a
      ogni pubblicazione, così pagina e PDF non possono divergere
- [ ] *(proposta)* README del profilo GitHub: link alla pagina bio al posto
      della copia del CV in PDF, che altrimenti resterebbe un secondo punto
      da aggiornare

**Da decidere:** quali recapiti mostrare nella pagina e nel PDF, che saranno
pubblici.

## Manutenzione *(proposte)*

- [ ] Fissare Quarto alla 1.11.9 anche nel Codespace, come nella pubblicazione
- [ ] Aggiungere a `CLAUDE.md` la regola su `_freeze/`: se cambia un file in
      `codice/`, va ricostruito il singolo capitolo che lo usa
- [ ] Prima del secondo libro, mettere in un file comune footer, licenza e tema
