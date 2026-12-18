male(amit).
male(rohan).
female(sita).
female(priya).
parent(amit,rohan).
parent(sita,rohan).
father(X,Y):-
 male(X),
 parent(X,Y).
mother(X,Y):-
 female(X),
 parent(X,Y).

