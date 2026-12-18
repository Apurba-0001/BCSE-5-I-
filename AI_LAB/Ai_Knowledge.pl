disease(fever,cold).
disease(cough,flu).
disease(headache,migraine).
diagnosis(Symptom,Disease):-
 disease(Symptom,Disease).