# Roadmap del Digital Garden

I prossimi passi, in ordine. Si lavora su un punto alla volta, ognuno con il
suo branch e la sua pull request. Questo file sta nella repo ma non viene
pubblicato nel sito.

Le voci segnate con *(proposta)* sono suggerimenti ancora da confermare.

## 1. Bio e CV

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

## 2. Libro: fondamenti di matematica per l'IA e l'informatica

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

**Da decidere:** l'ordine definitivo delle sezioni, eventuali altre sezioni e
i materiali di partenza.

## Manutenzione *(proposte)*

- [ ] Fissare Quarto alla 1.11.9 anche nel Codespace, come nella pubblicazione
- [ ] Aggiungere a `CLAUDE.md` la regola su `_freeze/`: se cambia un file in
      `codice/`, va ricostruito il singolo capitolo che lo usa
- [ ] Prima del secondo libro, mettere in un file comune footer, licenza e tema
