% Esercizio A.20: ontologia EL in forma normale.
% Cane ⊑ Animale ⊓ ∃ha.Coda
subClass(cane, animale).
supEx(cane, ha, coda, e1).
% ∃ha.Coda ⊑ Codato
subEx(ha, coda, codato).
% Animale ⊓ Codato ⊑ Quadrupede
subConj(animale, codato, quadrupede).
% ∃vive_con.Quadrupede ⊑ Padrone
subEx(vive_con, quadrupede, padrone).
inst(fido, cane).
triple(ugo, vive_con, fido).
