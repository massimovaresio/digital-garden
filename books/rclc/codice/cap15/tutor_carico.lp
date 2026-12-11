% TEST aggiuntivo: nessun docente segue più di uno studente.
:- insegna(D, _, _), #count { S : tutor(D, S) } > 1.
