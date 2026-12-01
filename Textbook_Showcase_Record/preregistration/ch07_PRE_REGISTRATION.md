# Chapter 7 (edition) - criteria registered before the instrument was extended

Registered 2026-11-17. Carried unchanged from `Textbook/examples/ch07_persistence_and_topology.cpp`: V0, V1, V2 (division routine and
formula on known results), T1 (unknot modes), T3 (structure of Delta_{p,q}, 34 coprime pairs), T4 (Conway polynomial and skein
relation), T5 (budget over 144 modes), T6 (smoothing rates of the engine). T2 is carried without the two assertions about a
quotation in an engine comment (equal to Delta_{2,5}, different from Delta_{2,3}); it keeps Delta_{2,3} = t^2 - t + 1 and not 1.

Derivations fixed here.
(a) Kinematics of a (p,q) mode: toroidal and poloidal circulations of angular rates Omega_T = v_T/(p R), Omega_P = v_P/(q a), so that
v_T = p Omega_T R and v_P = q Omega_P a. The budget v_T^2 + v_P^2 = c^2 and the lock v_T^2 : v_P^2 = p : q (equivalently R/a = sqrt(q/p))
give Omega_T = Omega_P = Omega = c / (a sqrt(q (p+q))), and v_T^2/p = v_P^2/q = c^2/(p+q) (the budget divided equally among the p+q
windings). The engine's smoothing rate omega^2_{m,n} = (m v_T/R)^2 + (n v_P/a)^2 then equals Omega^2 (p^2 m^2 + q^2 n^2).
(b) Conway recurrence for the two-strand torus links: nabla_{n+2} = nabla_n + z nabla_{n+1}, nabla_1 = 1, nabla_2 = z, z = t^(1/2) - t^(-1/2);
for odd n, nabla_n = Delta_{2,n}(t) t^(-(n-1)/2); nabla_5 = 1 + 3 z^2 + z^4.
(c) Classical values for T(p,q): genus (p-1)(q-1)/2, crossing number min(p(q-1), q(p-1)).

| id | object | procedure | acceptance criterion |
| --- | --- | --- | --- |
| E1 | Conway recurrence | t = 0.5, 2, 3.7: nabla_3, nabla_5, nabla_7 from the recurrence against Delta_{2,n}(t) t^(-(n-1)/2) from the exact polynomial; nabla_5 against 1 + 3 z^2 + z^4 | relative 1e-12 |
| E2 | genus and crossing number | (p,q) = (2,3), (2,5), (3,4), (2,7) | degree of Delta = 2 g with g = 1, 2, 3, 3; crossing numbers 3, 5, 8, 7 |
| E3 | mode kinematics | all 144 modes 1 <= p, q <= 12, a = 1, R = engine aspect ratio: Omega_T, Omega_P, the closed form Omega; v_T^2/p, v_P^2/q; engine harmonic_rate_sq against Omega^2 (p^2 m^2 + q^2 n^2), m, n <= 6 | Omega_T = Omega_P = closed form: relative 1e-14; equal division 1e-14; harmonic rates relative 1e-13 |
