% Symptom

symptom(alice,fever).
symptom(alice,cough).
symptom(alice,fatigue).
symptom(alice,body_aches).
symptom(bob,headache).
symptom(bob,nausea).
symptom(david,fever).
symptom(david,rash).

% Disease (ID, Common Name)

disease(influenza, 'Flu').
disease(dengue, 'Dengue Fever').
disease(common_clod, 'Common_Cold').

% Diagnosis Rules

has_disease(Patient,influenza):-
    symptom(Patient,fever),
    symptom(Patient,cough),
    symptom(Patient,fatigue),
    symptom(Patient,body_aches).

has_disease(Patient,dengue):-
    symptom(Patient,fever),
    symptom(Patient,rash),
    symptom(Patient,joint_pain),
    symptom(Patient,behind_eye_pain).

% Derived Rules

needs_urgent_care(Patient):-has_disease(Patient,dengue).
needs_urgent_care(Patient):-has_disease(Patient,influenza).
needs_urgent_care(Patient):-has_disease(Patient,common_cold).
