% Un piccolo programma per vedere che cosa produce il grounder.
persona(ada; bo; cy).
amico(ada, bo). amico(bo, cy).
invitato(ada).

invitato(Y) :- invitato(X), amico(X, Y), not litiga(Y).
litiga(cy) :- not tranquillo.
{ tranquillo }.
