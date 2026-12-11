% Costanti, intervalli, pooling e letterali condizionali.
#const n = 4.
num(1..n).                       % num(1). num(2). num(3). num(4).
pari(X) :- num(X), X \ 2 = 0.    % \ è il resto della divisione
coppia((a; b), (1; 2)).          % pooling: coppia(a,1) coppia(a,2) coppia(b,1) coppia(b,2)
tupla(a; b, 1).                  % attenzione: tupla(a) e tupla(b,1)!

% letterale condizionale nel corpo: tutti i numeri pari sono minori di 5
tutti_piccoli :- piccolo(X) : pari(X).
piccolo(X) :- num(X), X < 5.

#show pari/1. #show coppia/2. #show tupla/1. #show tupla/2. #show tutti_piccoli/0.
