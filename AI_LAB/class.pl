student(ravi).
student(priya).
student(amit).
teacher(ria).
teaches(ria, ravi).
teaches(ria, priya).
cr(arka).
mentor(X, Y) :- teacher(X), teaches(X, Y).