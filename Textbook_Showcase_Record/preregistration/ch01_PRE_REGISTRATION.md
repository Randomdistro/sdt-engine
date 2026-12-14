# Chapter 1 (edition) — criteria registered before the instrument was extended

Registered 2026-11-17. The original tests V0-V3 and T1-T8 of `Textbook/examples/ch01_contact_boundary_continuity.cpp`
are carried unchanged. The edition chapter adds derivations that the original quoted without proof; each
added statement receives one criterion, with its expected value fixed here from the derivation.

| id | object | procedure | acceptance criterion |
|---|---|---|---|
| E1 | Boerdijk-Coxeter closed form | with a = 1, rho = 3 sqrt3 / 10, h = 1/sqrt10, theta = arccos(-2/3): d_j^2 = 2 rho^2 (1 - cos j theta) + j^2 h^2 for j = 1..4; and the three closed forms against `bc_radius_over_a`, `bc_rise_over_a`, `bc_twist_rad` | d_1^2 = d_2^2 = d_3^2 = 1 and d_4^2 = 8/3, absolute 1e-14; the three constants equal the header values, absolute 1e-14 |
| E2 | icosahedral gap closed forms | 2 / sin(2 pi / 5) - 2 and 8 / sqrt(10 + 2 sqrt5) - 2 | equal each other and `icosa_shell_gap_over_r`, absolute 1e-14 |
| E3 | diamond-limit packing closed form | pi sqrt3 / 16 | equals T5's computed packing and `packing_fraction_diamond`, absolute 1e-14 |
| E4 | anisotropy of relay reach as circumradius over inradius | normalise the neighbour vectors to unit length; enumerate facet planes from vertex triples (a plane is a facet when all vertices lie on one side within 1e-12); r_in = least facet distance from the origin; circumradius = 1 | 1 / r_in = sqrt3 (simple cubic), sqrt2 (face-centred cubic), sqrt3 (body-centred cubic), relative 1e-12; each equals T7's reach ratio |
| E5 | facet counts | unique facet planes of the three neighbour polytopes | 8 (octahedron), 14 (cuboctahedron), 6 (cube) |
| E6 | descriptor decomposition | s = xi - (tr xi / 3) I for xi = diag(1,1,1) and diag(2,1,0) | traces 3 and 3; Frobenius norm of s 0 and sqrt2, absolute 1e-14 |

Instrument validation (V4, before E4-E5 are applied to the neighbour polytopes): the facet routine is run on two
solids with known answers. The cube with vertices (+-1/2, +-1/2, +-1/2) has 6 facets, each at distance 1/2 from
the origin. The regular tetrahedron with unit circumradius, vertices (1,1,1)/sqrt3, (1,-1,-1)/sqrt3,
(-1,1,-1)/sqrt3, (-1,-1,1)/sqrt3, has 4 facets, each at distance 1/3 (inradius = circumradius / 3).
Criteria: facet counts exact; distances absolute 1e-14.
