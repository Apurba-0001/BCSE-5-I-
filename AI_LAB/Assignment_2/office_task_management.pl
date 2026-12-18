% Employees and departments
employee(alice, hr).
employee(bob, it).
employee(carol, finance).

% Tasks and required department
task(payroll_review, hr).
task(server_maintenance, it).
task(budget_audit, finance).

% Task status
status(payroll_review, complete).
status(server_maintenance, in_progress).
status(budget_audit, pending).

% Rules
can_do_task(Person, Task) :-
    employee(Person, Dept),
    task(Task, Dept).

is_in_progress(Task) :-
    status(Task, in_progress).

has_active_task(Person, Task) :-
    can_do_task(Person, Task),
    is_in_progress(Task).