trait_behaviors(creative, [imaginative, innovative, artistic, original]).
trait_behaviors(social, [friendly, communicative, outgoing, cooperative]).
trait_behaviors(disciplined, [organized, punctual, focused, consistent]).

intersection([], _, []).

intersection([H|T], L2, [H|R]) :-
    member(H, L2), !,
    intersection(T, L2, R).

intersection([_|T], L2, R) :-
    intersection(T, L2, R).

match_percent(Trait, ObservedBehaviors, Percent) :-
    trait_behaviors(Trait, Required),

    % Filter observed behaviors to only keep matching ones
    intersection(Required, ObservedBehaviors, Matched),

    % Count the matches and total required behaviors
    length(Matched, Score),
    length(Required, Total),

    % Calculate percentage
    Percent is round((Score / Total) * 100).