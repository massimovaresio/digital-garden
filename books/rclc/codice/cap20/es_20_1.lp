% Esercizio 20.1: ontologia EL in forma normale.
% Gatto ⊑ Felino
subClass(gatto, felino).
% Felino ⊑ Mammifero ⊓ ∃mangia.Carne
subClass(felino, mammifero).
supEx(felino, mangia, carne, e1).
% Mammifero ⊓ ∃mangia.Carne ⊑ Carnivoro, con il nome ausiliario n1
subEx(mangia, carne, n1).
subConj(mammifero, n1, carnivoro).
ausiliario(n1).
% ABox: Gatto(tom)
inst(tom, gatto).
