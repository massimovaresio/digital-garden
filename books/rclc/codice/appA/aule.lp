% Simulazione 1, domanda 6: tre seminari in due aule e due fasce orarie.
seminario(s1; s2; s3).
aula(grande; piccola).
fascia(mattina; pomeriggio).
1 { tiene(S, A, F) : aula(A), fascia(F) } 1 :- seminario(S).
% un'aula ospita al più un seminario per fascia
:- tiene(S1, A, F), tiene(S2, A, F), S1 < S2.
% s1 ha molti iscritti: aula grande
:- tiene(s1, piccola, _).
#show tiene/3.
