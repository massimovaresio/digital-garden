% Lo stesso problema in ASP puro: gli istanti sono atomi.
#const h = 15.
lavoro(demolizione, 2). lavoro(impianti, 3). lavoro(intonaco, 2).
lavoro(pavimento, 4).   lavoro(pittura, 1).
precede(demolizione, impianti). precede(impianti, intonaco).
precede(intonaco, pittura).     precede(demolizione, pavimento).
squadra(1; 2).

1 { fa(L, S) : squadra(S) } 1 :- lavoro(L, _).
1 { inizio(L, T) : T = 0..h-D } 1 :- lavoro(L, D).

fine(L, T + D) :- inizio(L, T), lavoro(L, D).
:- precede(A, B), fine(A, FA), inizio(B, IB), IB < FA.
% stessa squadra: i lavori non si sovrappongono
:- fa(A, S), fa(B, S), A < B, inizio(A, IA), fine(A, FA),
   inizio(B, IB), fine(B, FB), IA < FB, IB < FA.

durata(M) :- M = #max { F : fine(_, F) }, M = 0..h.
#minimize { M : durata(M) }.
#show fa/2. #show inizio/2. #show durata/1.
