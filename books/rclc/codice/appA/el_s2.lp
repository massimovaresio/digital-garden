% Simulazione 2, domanda 8: forma normale di
% Tesi ⊑ Documento ⊓ ∃haRelatore.Docente ;  Documento ⊓ ∃haRelatore.Docente ⊑ Accademico
subClass(tesi, documento).
supEx(tesi, ha_relatore, docente, e1).
subEx(ha_relatore, docente, n1).
subConj(documento, n1, accademico).
ausiliario(n1).
inst(t1, tesi).
