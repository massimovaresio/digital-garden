% n regine su una scacchiera n x n, nessuna sotto attacco.
#const n = 6.
riga(1..n). colonna(1..n).

% GENERATE: in ogni riga esattamente una regina
1 { regina(R, C) : colonna(C) } 1 :- riga(R).

% TEST: non due regine nella stessa colonna o diagonale
:- regina(R1, C), regina(R2, C), R1 < R2.
:- regina(R1, C1), regina(R2, C2), R1 < R2, R2 - R1 = |C2 - C1|.

#show regina/2.
