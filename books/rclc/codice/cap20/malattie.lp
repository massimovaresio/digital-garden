% Una piccola ontologia EL, già in forma normale, con la sua ABox.
% Polmonite ⊑ Infezione ⊓ ∃colpisce.Polmone  (spezzato in due assiomi)
subClass(polmonite, infezione).
supEx(polmonite, colpisce, polmone, e1).
% Polmone ⊑ Organo
subClass(polmone, organo).
% ∃colpisce.Organo ⊑ Malattia
subEx(colpisce, organo, malattia).
% Infezione ⊓ ∃colpisce.Polmone ⊑ MalattiaRespiratoria, normalizzato con N1:
%   ∃colpisce.Polmone ⊑ N1   e   Infezione ⊓ N1 ⊑ MalattiaRespiratoria
subEx(colpisce, polmone, n1).
subConj(infezione, n1, malattia_respiratoria).
ausiliario(n1).   % nome introdotto dalla normalizzazione
% ∃haDiagnosi.MalattiaRespiratoria ⊑ PazientePneumologia
subEx(ha_diagnosi, malattia_respiratoria, paziente_pneumologia).

% ABox: Polmonite(d1), haDiagnosi(paola, d1)
inst(d1, polmonite).
triple(paola, ha_diagnosi, d1).

