# Roadmap del Digital Garden

I prossimi passi, in ordine di priorità. Il libro di matematica parte per
primo; la bio può procedere in parallelo. Ogni lavoro ha il suo branch e la
sua pull request. Questo file sta nella repo ma non viene pubblicato nel sito.

Le voci segnate con *(proposta)* sono suggerimenti ancora da confermare.

## 1. Libro: fondamenti di matematica per l'informatica

**Obiettivo:** un libro unico con gli argomenti matematici utili a capire
l'informatica, da usare anche come ripasso veloce. Livello da corso
universitario introduttivo, senza divagare sulla teoria.

I 5 grandi capitoli si scrivono e si pubblicano uno alla volta, ciascuno con
il suo branch e la sua pull request:

- [x] Esame dei materiali e impostazione del lavoro
- [x] 1. Logica e matematica discreta (con l'impianto del libro: progetto
      Quarto in `books/matematica/`, notazione comune, scheda nel sito)
- [x] 2. Analisi
- [x] 3. Algebra lineare
- [ ] 4. Probabilità e statistica
- [ ] 5. Cenni di calcolo numerico

**Come si procede:** Massimo dà un prompt con i contenuti del capitolo, Claude
lo realizza, il merge si fa solo dopo l'ok di Massimo. Le regole sono in
`CLAUDE.md`, sezione "Libro di matematica".

**Materiali:** repo privata
`massimovaresio/materiali-matematica-per-informatica`, da clonare in
`_sources/matematica/` (ignorata da git). I file li carica e li organizza
Massimo: non vanno spostati né rinominati. Sono solo una parte dei
riferimenti: si integrano con la conoscenza di Claude e con risorse online
affidabili. L'elenco ragionato è in `INVENTARIO.md`, nella stessa repo.

*(proposta)* Il libro `books/rclc/` tratta già la logica proposizionale e del
primo ordine: qui tenere le basi e rimandare a quei capitoli per il resto.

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
