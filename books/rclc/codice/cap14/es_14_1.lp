p(a,1). p(a,2). p(b,1).
solo_x(N) :- N = #count { X : p(X, Y) }.
coppie(N) :- N = #count { X, Y : p(X, Y) }.
#show solo_x/1. #show coppie/1.
