parent(amit,rohan).
parent(rohan,raj).
grandparent(X,Z):-
 parent(X,Y),
 parent(Y,Z).

