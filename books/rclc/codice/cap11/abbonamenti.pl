% Un modello di decisione: il prezzo mensile di un abbonamento a una
% piscina dipende da età e numero di ingressi settimanali.
%  - prezzo base 40 euro;
%  - sotto i 18 anni o dai 65 in su: sconto di 15 euro;
%  - con almeno 3 ingressi a settimana: supplemento di 10 euro,
%    ma per chi ha già lo sconto età il supplemento è di soli 5 euro.
:- use_module(library(clpr)).

prezzo(Eta, Ingressi, P) :- {Eta >= 0, Eta < 18}, extra_ridotto(Ingressi, E), {P = 40 - 15 + E}.
prezzo(Eta, Ingressi, P) :- {Eta >= 18, Eta < 65}, extra_pieno(Ingressi, E), {P = 40 + E}.
prezzo(Eta, Ingressi, P) :- {Eta >= 65}, extra_ridotto(Ingressi, E), {P = 40 - 15 + E}.

extra_pieno(I, 0)   :- {I >= 0, I < 3}.
extra_pieno(I, 10)  :- {I >= 3}.
extra_ridotto(I, 0) :- {I >= 0, I < 3}.
extra_ridotto(I, 5) :- {I >= 3}.
