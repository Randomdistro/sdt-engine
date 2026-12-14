# Chapter 2 (edition) — criteria registered before the instrument was extended

Registered 2026-11-17. Tests V0-V3 and T1-T8 of `Textbook/examples/ch02_spherical_and_dodecardinal_geometry.cpp` are carried
unchanged, except that four assertions about the accuracy of alternative formulas are not carried (the informational notes
of those errors remain): T1 naive-arccos at delta = 1e-8, T2 haversine and naive-arccos at eps = 1e-8, T3 naive chord.
The edition chapter adds the following statements; each receives one criterion with its expected value fixed here.

| id | object | procedure | acceptance criterion |
|---|---|---|---|
| E1 | accuracy of the engine near antipodes | for the five eps of T2, absolute error of the engine's psi against pi - eps_true (error-free sum) | at most 2.3e-16 rad at every row (half the spacing 4.44e-16 of doubles in [2,4): the returned value is the correctly rounded psi) |
| E2 | dual tilings, Euler counts | cuboctahedral set: count nearest-neighbour pairs (60 deg), triangular holes (8) + square holes (6); icosahedral set: count nearest-neighbour pairs (63.43 deg) and mutually adjacent triples; F = 12 directions | V - E + F = 2 with (V, E, F) = (14, 24, 12) and (20, 30, 12), exact integers |
| E3 | finite-source cap | engine `law_III::solid_angle_cap(a, d)` against the cancellation-free form 2 pi x / (1 + sqrt(1 - x)), x = a^2/d^2, for (a, d) = (1,2), (1,10), (3,4); series Omega = pi x (1 + x/4 + x^2/8 + 5 x^3/64) at (1,10) | closed form, relative 1e-13; series, relative 1e-9 |
| E4 | equal Voronoi cells | equal-area grid in (mu, phi), 2000 x 4000 cells; each cell centre assigned to the direction of greatest dot product; area per direction | every direction owns pi/3 sr to a relative 2e-3, for each of the two sets |
| E5 | five-part components | the components C, F, S of the five-part form from coordinates (A on the xz-plane) satisfy C^2 + F^2 + S^2 = 1 and psi = atan2(sqrt(S^2+F^2), C) equals the engine's separation, for 200 random pairs | worst absolute difference 1e-12 |

Amendment before coding (same day): the pair (a, d) = (1, 100) was removed from E3 because a relative comparison of
2 pi (1 - sqrt(1 - x)) at x = 1e-4 is limited by cancellation (about 2e-12) whatever the physics; the reference form
is the cancellation-free one.

Instrument validation: E4 is run first on a grid-assignment problem with a known answer: two antipodal directions (+z, -z)
must each own 2 pi sr to relative 1e-3 (hemispheres), and the six axis directions must each own 2 pi / 3 sr to relative 2e-3.
