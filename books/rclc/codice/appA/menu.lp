% Simulazione 2, domanda 5: scegliere tre piatti.
piatto(lasagna, 9; risotto, 8; insalata, 5; tofu, 7; bistecca, 12).
vegetariano(risotto; insalata; tofu).
3 { scelto(P) : piatto(P, _) } 3.
:- #sum { C, P : scelto(P), piatto(P, C) } > 20.
:- not 1 { scelto(P) : vegetariano(P) }.
#show scelto/1.
