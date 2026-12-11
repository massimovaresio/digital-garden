% Un esistenziale nella testa, reso con un simbolo di funzione:
% "ogni persona ha un genitore, che è una persona".
persona(ada).
persona(genitore_di(X)) :- persona(X).
