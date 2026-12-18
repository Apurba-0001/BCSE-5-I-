is_a(four_wheeler, vehicle).
is_a(two_wheeler, vehicle).
is_a(car, four_wheeler).
is_a(motorcycle, two_wheeler).
is_a(electric_car, car).

belongs_to(Child, Parent):-
    is_a(Child, Parent).

belongs_to(Child, Ancestor):-
    is_a(Child, Mid),
    belongs_to(Mid, Ancestor).

category_requirement(vehicle, driver_licence).
category_requirement(four_wheeler, seatbelt).
category_requirement(two_wheeler, helmet).
category_requirement(electric_car, charging_cable).

has_requirment(Vehicle, Requirment):-
    category_requirement(Vehicle, Requirment).

has_requirment(Vehicle, Requirment):-
    belongs_to(Vehicle, Category),
    category_requirment(Category, Requirment).