% I tre default semi-normali senza estensioni:  : p ∧ ¬q / p  ecc.
#defined -p/0. #defined -q/0. #defined -r/0.
p :- not -p, not q.
q :- not -q, not r.
r :- not -r, not p.
