disease_symptoms(influenza,[fever, cough, fatigue, body_aches]).
disease_symptoms(dengue,   [fever, rash, joint_pain, behind_eye_pain]).
disease_symptoms(common_cold,[sneezing, runny_nose, sore_throat]).

intersection([], _, []).
intersection([H|T), L2, [H|R]) :-
	member(H, L2), !,
	intersection(T, L2, R).
intersection([_|T], L2, R) :-
	intersection(T, L2, R).
match_percent(Disease, PatientSymptoms, Percent) :-
	disease_symptoms(Disease,Required),

%Filter the patient's symptoms to only keep the ones that match
intersection(Required, PatientSymptoms,Matched),

%count the matches(Score) and the total reauired(Total)
length(Matched, Score),
length(Required,Total),
Percent is round((Score / Total) * 100).