# Formulation audit of Textbook_Showcase (read-through, 2026-11-19)

Method: each chapter read in full; equations re-derived by hand or recomputed; numbers checked against closed forms and the chapter's own output; cross-references checked. Nothing has been edited. Severity: A = formula or number wrong; B = cross-reference or internal inconsistency; C = wording/precision.


# CONSOLIDATED LIST (priority order; details per chapter below)

Scope: all 64 chapters read in full (Chapters 1-64). Every equation was re-derived by hand or recomputed (Python, scipy and mpmath for Bessel, Voigt, Casimir, SVD, Bouguer-integral, Lane-Emden and disc-rotation checks; the engine header was read, not changed). Nothing in the chapters or the engine was edited by this audit; only this file was written.

## A. Wrong equations, steps or numbers (fix needed)
1. Ch. 40, (40.4) and Exercise 2: sign error in the local-duration integral (tau = -(Om ln delta + delta)/c + const; as printed it decreases as delta falls). The quoted 6.713608 Om/c is correct.
2. Ch. 56, Sect. 56.2 similarity paragraph: density at fixed x = r/r_photo scales as b/a (v/Q), not b^2/a.
3. Ch. 16, Exercise 2 answer: uses "j = -d_t u"; the relation from (16.3) is d_x j = -d_t u (result (16.4) is right).
4. Ch. 61, Sect. 61.1 (twice): C_d(3.3 turns) = -3.157e-2 holds for d = 0.05, not for (61.4) with d = Omega = 1 (-0.6314); d is not stated. The correlation rho(sin 2 phi, t) is -0.0975, quoted as +0.0975.

## B. Text damaged by the wording sweep and not restored (needs the restore you planned)
- Ch. 29: "P" -> "r" in 9 places, including the run command (-rromote) and the "(A, r)" task code.
- Ch. 30: "h" -> "a" throughout (Tae, wita, lengta, aas ...), also inside LaTeX (\aat for \hat, \matabb for \mathbb, \alpaa for \alpha) and in the companion link / run command (ca30_...).
- Ch. 35: "f" -> "a" throughout, including \arac for \frac and \leat for \left in (35.1)-(35.5).
- Ch. 55: "c" -> "l" and "b" -> "o" throughout, including \fral for \frac, \oeta for \beta, "l^2" for "c^2", "v_oro" for "v_orb", the header links and the run command.
- Ch. 26: "hhis" (line 56). Ch. 63: heading "Exercises with  nswers".
- A residue scan of all 64 chapters found no other damaged chapter (Ch. 4, 6, 36, 50, 51, 54 read clean).
- Equations in Ch. 30, 35, 55 were checked by decoding the damaged tokens; none contained a numerical error.

## C. Internal inconsistencies and misdescribed numbers (author decision)
1. Solar source length: Ch. 3 (Tables 3.3, 3.4), Ch. 39, Ch. 40 and Ch. 55 use Om_sun = 1477.046 m (k_sun = 686.30); Ch. 3 Table 3.2 uses k_sun = 686.404; Ch. 36 and Ch. 37 use varpi_sun = 1476.625039 m (= GM_sun/c^2). Ch. 39's limb deflection (8.4924e-6 rad, 1.75169 arcsec) and delay (1.2365726e-4 s) correspond to 1477.046 m; with 1476.625 m they are 8.4900e-6 rad (1.75118 arcsec) and 1.2362202e-4 s. Ch. 55's period offset -1.41e-4 is the same difference.
2. Ch. 48: durations 1098.6 and 830.43 Myr use the observed 147 Mpc, not the computed 145.8332 Mpc (1089.9 and 823.8 Myr); scale not stated.
3. Ch. 51: "18.06 sigma from the local mixture fixture" is the distance to the bound |S| = 2; against the fixture it is 13.3 sigma. Also n = 72.85 (not 72.86).
4. Ch. 60: "near fourth-order scaling" for 17.532 and 16.370 describes geometric contraction (v^-4 = 16) over four more fixed-point iterations.
5. Ch. 45: 4.507595e-12 is for z_o = 0; the matched surface-to-1-AU value is 4.486705e-12.
6. Ch. 1: Exercise 3 and Sect. 1.10 cite "Table 1.3" where Table 1.4 is meant.
7. Ch. 4: Example 4.2 cites "Table 4.1" for lattice sums; Table 4.2 is meant.
8. Ch. 49: the two alpha comparisons (6.8974e-3, 7.591393e-3) use different baselines.
9. Ch. 52: n_E at d/lambda = 100 is 2.999718 (recomputed), quoted 2.999775. Ch. 35: iteration counts need case-specific e_0. Ch. 38: peak at 2.90 h_R (quoted 2.89). Ch. 35: second-moment comparison (0.1975 vs 0.25) is not like for like (full-disc value 0.2253).
10. Ch. 14: RK4 order 4.00116 holds for the first halving only (second ratio 12.5, rounding floor).
11. Ch. 13: chi at depth is (1 - z)^2 in (13.20) and 1 - z in (13.25), unconnected.
12. Ch. 44: "z(1100) = 1100" should read z(T(1100)) = 1100.

## D. Presentation (no change to results)
- Figure numbering not by order of appearance: Ch. 13 (1, 4, 3, 2), 17, 18, 22, 24, 25 (2 before 1), 20 (2, 3, 1, 4); Ch. 2 table 2.2 before 2.1.
- Edition line: Ch. 1-11 say 17 November 2026, Ch. 12-64 say 18 November 2026.
- Ch. 47-64: unnumbered closing sections, exercises run together, "Volume N. Edition of ..." header form; Ch. 42 contains a process remark about the WSL mount; Ch. 64 uses "outstanding" and its file name differs from its title.
- Minor wording/precision notes: Ch. 1 (Floquet criterion, "void of Section 1.9"), Ch. 2 (Table 2.2 law as bound, VOS atan2, 4 pi d^2), Ch. 4 (direction of F), Ch. 5, 6, 8, 9, 11, 12, 22, 27, 29, 33, 54, 58, 59.

## E. Chapters with no finding of type A, B or C (all equations verified)
5, 7, 8, 9, 10, 11, 12, 15, 19, 21, 23, 24 (order only), 26 (typo only), 28, 31, 32, 33, 34, 36, 37, 38, 41, 42, 43, 46, 47, 50, 53, 54, 57, 58, 59, 62, 63, 64.

---

## Chapter 1
- [B] Ex. 3 answer says "matching Table 1.3"; the cell counts are in Table 1.4.
- [B] Sect. 1.10 says the T6 magnitudes "carry the measured inputs of Table 1.3"; Table 1.3 is the lattice comparison. The inputs are listed in Sect. 1.8 (no table number) and Table 1.4.
- [C] Table 1.3 caption: "the void of Section 1.9" - Section 1.9 is the next-horizon list (one bullet mentions the void); the void content sits in Chapter 22.
- [C] Sect. 1.6: stability "when |mu_i| <= 1" - multipliers on the unit circle also need to be non-defective (semisimple); as written, a Jordan block at |mu|=1 would pass.
- Verified correct: dihedral/deficit, BC helix constants and d_1..d_4, icosahedral gap, diamond packing, coordination sequences, Table 1.2 reaches and A, Table 1.4 volumes/radii/cell counts, Exercises 1-7 arithmetic.

## Chapter 2
- [B] Table 2.2 appears (caption, Sect. 2.3) before Table 2.1; the edition numbers tables by order of appearance.
- [C] Sect. 2.3: "The measured values lie within the leading-order laws of Table 2.2" - the arccos column at delta = 1e-6 (1.8e-4) exceeds u/psi^2 = 1.1e-4. The laws hold as order-of-magnitude bounds (rounding in C can be a few u), not as strict upper bounds; the sentence should say so or the row should be quoted against a stated constant.
- [C] Sect. 2.4: the Van Oosterom-Strackee form is written tan(Omega/2) = |triple|/(1+...); for triangles with Omega > pi the denominator is negative, so atan2 of (|triple|, denominator) is required.
- [C] Sect. 2.7: "number of cells at relay distance d is 4 pi d^2 to leading order ... differs by lattice-dependent terms" - Ch. 1 gives 4n^2+2, 10n^2+2, 6n^2+2 for hop shells; the leading coefficient itself differs from 4 pi (4, 10, 6 against 12.57), so the difference is not only lower-order terms.
- Verified correct: (2.1)-(2.3), error laws of Table 2.2 and the engine column of Table 2.1, chord example, octant/pole triangles, L'Huilier, cap (2.5)-(2.6) and Table 2.3, series coefficients and next term 7x^4/128, pair-angle censuses (cuboctahedral 4/2/4/1; seat set 6/12/6/4 = 28 pairs), tangency, coverage 0.803848, hole angles (35.2644, 45, 37.3774 deg), Euler counts, (2.8)-(2.11), Exercises 1-8.

## Chapter 3
- [B] Two values of the solar speed ratio are used: Table 3.2 (Earth row) uses k_sun = 686.404 (gives k_Earth = 10065.41), while Om_sun = 1477.046 m, z_sun = 2.123108e-6 and Tables 3.3/3.4 correspond to k_sun = 686.30 (R_sun/Om_sun = 686.30^2). They differ by 0.015 per cent. The Input ledger (3.9) discloses it, but Sections 3.5 and 3.7 do not; a reader checking z_sun = 1/k^2 gets 2.1229e-6 for 686.404 against the quoted 2.123108e-6.
- Verified correct: hop-count table, (3.2) and Table 3.2 rows, (3.5)-(3.7) algebra, (3.6) identity and its five executed ratios, Table 3.3, (3.8)-(3.9) closed forms and validations, every entry of Table 3.4 (Delta_1 = 1.2366e-4 s recomputed independently, Delta_2, Delta_3, the 6.2e-7 and 1.8e-7 differences, 37.07 km, 247.31 microseconds), candidate comparison (3, 4 coefficients, z/2, Delta_2/(3 Delta_1) = 2.651e-7, zero at r = Om and 2 Om), Exercises 1-8 (Ex. 7 value 7.97e-7 vs 8.0e-7 stated; within the stated 0.3 per cent).

## Chapter 4
- [B] Example 4.2: "Table 4.1 gives S_pt(R) = 15.2659, ..." - Table 4.1 is the kernel-exponent table; the offsets S - R are in Table 4.2, and the sums S_pt(R), S_sph(R) themselves appear only in this paragraph (they follow from Table 4.2 as R + offset).
- [C] Sect. 4.6 / Prop. 4.4: F = -(kappa eps/l)(s/3) s-hat "points toward the centre" and "more content arrives from the side with the longer ray". F is the first moment of the ray lengths, i.e. it points toward the source-rich side from which content arrives; the push the target receives is the arrival direction reversed (away from that side). The text should say which of the two the symbol F denotes, because Chapters 9-12 use it as a push.
- Verified correct: (4.2)-(4.8), Table 4.1 magnitudes (N^2/2 = 1.74e123, N^3/3 = 6.8e184, ln N + gamma = 142.8), disc-target -3a^2/4D^2, Table in 4.5 (series values at d = 1,2,3,10,100), pi/24, shell population 4 pi d^2 + pi/3, (4.9)-(4.11) with c_k and D = 0.114928 (summed independently to 0.1149), theta-function form (4.10) and the functional-equation step Z(1)/pi = Z(1/2), all entries of Table 4.2, (4.12)-(4.16) including the atanh form and series, Table 4.3, (4.17)-(4.18), Example 4.1 magnitudes (u_CMB, epsilon, Phi, P_conv, grad P = 8.610e20), Example 4.4 direct sums, Exercises 1-9.

## Chapter 5
- No formula or number errors found. Verified: (5.2) against 1/3, 1/5, 1/15, 1/7, 1/105; proof by Gaussian radial moments (E[rho^(2m)] = (2m+1)!!); 165 = C(11,3) monomials; (5.4) algebra and both worked matrices (variances 4/15 and 4/5, 0.8); (5.5) speeds and aspect ratios for (1,1), (2,3), (1,2); Fig. 5.2 families; Exercises 1-8; internal consistency of banner lines and theorem ranges between Sections 5.1 and 5.3.
- [C] Table 5.1 operator (6) is the four-term budget v_T^2+v_P^2+v_C^2+v_t^2 = c^2 while (5.5) uses the two-term form for Law VI; the text says Law VI inherits T10 "mode by mode" without stating that v_C and v_t are set to zero for the (p,q) modes. One sentence would remove the apparent mismatch.

## Chapter 6
- [C] Results item 3, Sect. 6.4 and Sect. 6.11 state that the first five redundancies of Table 6.2 hold "to 1e-11 or better"; the R_inf row is 1.1e-11, which is not better than 1e-11. Use "to about 1e-11" or "to 2e-11".
- Verified correct: dimension matrix and null vector of S_1, theta = 1.9237e-32, ranks and counts for S_1..S_4, l_P m_e c/hbar = 4.185462e-23, l_P m_p c/hbar = 7.685148e-20, a_0/l_P and R_p/l_P, the three inconsistent test relations, Table 6.2 relations and the a_rad difference 4.4e-6, (6.2)-(6.4) derivations, n_gamma = 410.727 cm^-3, <E> = 2.701178 k_B T = 6.344133e-4 eV, Wien roots, Table 6.3 wavelengths and frequencies, ratios 1.266388 and 1.759781, role counts in Table 6.4 (sum 47), T_release = 2970.8 K, Exercises 1-8.

## Chapter 7
- [C] Result 4 and Sect. 7.6: "the trefoil lies one crossing change from the unknot through the Hopf link" / "the change passes through a link of two components". In the skein triad (7.6) the Hopf link is the smoothing L_0 at the same crossing, not an intermediate state of the crossing change (a crossing change passes through a singular, self-intersecting curve). The identity (7.6) is correct; the wording attaches the Hopf link to the wrong operation.
- Verified correct: (7.2) and Table 7.1 (polynomials, genus, crossing numbers min(p(q-1), q(p-1))), values at t = -1 (3, 5, 3), Milnor statement, Proposition 7.1 and its converse, (7.4) and the executed values (varpi a/c = 1/sqrt(15)), (7.5) and the ratio 2/3, Conway recurrence (7.7) through nabla_7 (checked against determinant 7 at z = 2i), skein check at t = 4, Exercises 1-8.

## Chapter 8
- [C] Exercise 5: the floor "changes the radius by 12 orders for rho < 1e-12". The change relative to the exact radius is unbounded as rho -> 0 (the exact radius is 0 at rho = 0 while the floor returns 5e-13); "12 orders" describes the floor's size against unit scale, not the change. Reword.
- Verified correct: (8.2)-(8.3) (8 pi b^3/7), polar-axis path values (0.197396 = atan 0.2), Proposition 8.1 incl. ||P||_1 = 2fd - 1, Table 8.1 magnitudes (checked by mode sums: 0.0796, 0.1123, ~5e2 at f = 0.55), (8.5) symbol and lambda_max = 16, Table 8.2 vertex counts and thresholds (1/12 vs 1/8), E3 values 1,1,2,3,5, mu_2 = 0.990392640 and its 200-step power 0.145038, relaxation count 103.6 vs 103.8, Proposition 8.4 truncation coefficient (f/2 - 1/12) and Table 8.4 orders, Table 8.5 (all twelve values), (8.8) both forms, Table 8.6 against 8u/rho^2, Exercises 1-9.

## Chapter 9
- No formula or number errors found. Verified: tractions U/6, (1+rho)U/6, U/3 and the 2/3 cosine-recoil factor; (9.7) leading and next terms (R/3 - s^2/15R - s^4/105R^3; R/3 - 2s^2/15R - s^4/35R^3), anisotropy (9.8) with the 2/7 correction, Table 9.1 (all nine entries recomputed from Phi and Pi_par), edge values 1/4, 1/8, 1/2 and ratio 1/4, scale 1.6e-33; sphere in a beam (1, 1, 1 + 4 rho/9) and Table 9.2; (9.9)-(9.10); G(x) table (six values); cascade shells (equal volume, first shell 0.2599 R, t(R) = R/3), r_* values and shell counts for electron and proton, ratio sqrt(m_p/m_e) = 42.8504; Exercises 1-8.
- [C] Sect. 9.8 describes the medium as "inviscid, non-solid, superfluid, crystalline-like"; "non-solid" and "crystalline-like" in one clause reads as contradictory to a reader who has not met the lattice chapters. Optional wording.

## Chapter 10
- No formula or number errors found. Verified: (10.2) lens formula (unit discs 1.2283697; Fig. 10.3 case (1, 0.6, 1.1) recomputed as 0.3813), convolution identity and its proof, the reduction (10.4) -> (10.5) (sin g cos g dg = u du / r^2), Cauchy mean S/4 for cube (1.5), cylinder (3 pi/2), sphere (pi), orientation-mean coefficient U S1 S2/(64 pi r^2) and Ex. 7 (0.17905), cap-overlap formula (10.6) on its known cases (hemispheres at 90, 60 deg), Table 10.2 (all five rows: caps, unions, overstatements 36.0, 20.6, 2.4 per cent), seven-circle geometry (weights sum to 1, tangency, 7/9), Table 10.4 closed forms (six values), Exercises 1-8.

## Chapter 11
- [C] Sect. 11.4, after (11.8): "the pressure responds quadratically to proton mass and Bohr-radius scale" - the exponents are +2 for m_p and -2 for a_0; the sentence should say "quadratically to the proton mass and inverse-quadratically to the Bohr radius".
- Verified correct: (11.4)-(11.6) (P_eff = 5.2273e31 Pa from all three forms; the closed form re-derived algebraically), R_lock = 8.412356e-16 m, R_int, V_int, (11.8) exponents (2,3,-3,-1,-2), Table 11.1 incl. f = 2.12419e-17 and ladder offsets 4.71e16 and 3.76e45, (11.9), (11.10)-(11.13) (F_C(a_0) = 8.2387e-8 N; algebra of the count law and v = Z alpha c), R_p/R_lock = 1.00019538 and its square 1.00039080, Table 11.2 (all seven (r/l_P)^2), (11.14)-(11.17) (H_lock = 2.26866e39, H(R_p) = 2.26910e39, G_equiv = 6.6743e-11, G_out(R_p) offset -1.954e-4), Table 11.3 relative differences, gravity-class force at a_0 (3.6315e-47 N), r_0 = 3.659176e-15 m. G_equiv = l_P^2 c^3/hbar is the definition of the Planck length read for G; the chapter labels it CONSTRUCTION with shared input, which is correct.

## Chapter 12
- [C] Header says "Edition of 18 November 2026"; Chapters 1-11 say 17 November 2026. Check which date is intended for the edition line.
- [C] (12.1)-(12.3): the momentum integral weights the direction n-hat toward the sources; content arriving from n-hat travels along -n-hat. The result p = +m v is stated for the displaced content / the form, which is consistent with the prose, but the sign convention of n-hat is not stated at (12.1).
- [C] Table 12.2 "reduction fraction" does not say relative to what; the values equal reduction / V_joint (= B / (M c^2) with M the joint mass), not reduction / V_parts (1.1846e-3 for the deuteron).
- Verified correct: (12.1)-(12.3) algebra, Table 12.1 (cube root 12.2453, coefficient-6 values 3.665306e-58 m^3 and 4.43957e-20 m), (12.5)-(12.6) and the b = 2.5 volumes (56.0999, 9.34998, 65.4498), (12.7)-(12.8) and a_floor = 1.10061e-10 m/s^2, all three rows of Table 12.2 recomputed from measured masses (volumes, reductions, fractions 1.186e-3, 3.020e-3, 2.748e-3), Exercises 1-6.

## Chapter 13
- [B] Figures appear in the order 13.1, 13.4, 13.3, 13.2 (13.4 in Sect. 13.3, 13.3 in Sect. 13.4, 13.2 in Sect. 13.5). The edition numbers figures by order of appearance.
- [C] Two different "persistence allocations" at depth are written without a bridge: (13.20) takes chi_depth^2 = (1 - z)^2 (complementary loading 2z - z^2), while (13.25) takes v_circ^2 = c^2 (1 - Om/r), i.e. chi^2 = 1 - z for the circular branch. They are different loadings (depth closure vs translation budget at beta^2 = z), but nothing says so or says how they compose; a reader will take chi to be one quantity. Next-horizon item 4 touches this; a sentence at (13.25) would remove the ambiguity.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (13.3), (13.8)-(13.9), (13.10)-(13.13) (Lagrangian, momentum, Legendre transform, invariant), (13.14) rationalised form and series coefficients (1/2, 3/8, 5/16, 35/128), (13.15)-(13.16) (gamma^3 and gamma), all four rows of Table 13.1, (13.17)-(13.19) with the worked headings (70.2011 deg at beta = 0.8; tan = 1.5625 at beta = 0.6), (13.20)-(13.23), (13.24) (d gamma/dt = -gamma^3 beta^2 c-dot/c), (13.27), Exercises 1-6.

## Chapter 14
- [C] Sect. 14.5: "Step halving from 4e-3 to 2e-3 to 1e-3 gives errors 1.7924e-11, 1.1193e-12 and 8.9563e-14, corresponding to observed order p = 4.00116". Only the first halving gives order 4 (ratio 16.01, order 4.0013); the second ratio is 12.50 (order 3.64) because the error is approaching the double-precision floor. State the order from the first halving and say the second is at the rounding floor, or add a coarser step.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (14.1)-(14.3) (Fourier matrix, trace, determinant, eigenvalues), band edge (14.4) and kappa_c = 0.111341, 0.442911, attenuation -0.5 ln(1-2s) = 0.111572, 0.458145, group velocity (14.5) both forms incl. 1.006231 and the (kappa = 0.6) phase/group pairs (0.984719, 1.019943) and (0.698403, 1.535922), D = (1-s)/(2s) by expansion of lambda_+, (14.7) from the direction autocorrelation (variances 8960, 2331.111, 1000), Table 14.1, wave-branch bounds on s (2e-28 at 500 nm, 1e-34 at 1 m), ray equation (14.8) and the exact circle for n = 1/y, acoustic ratios 0.577350, 0.456435, 0.436436, (14.11), Exercises 1-6.

## Chapter 15
- No formula or number errors found. Verified: recoil term -2s(R-L) and balance (15.3); (15.4)-(15.6) with the pair energy identity (both signs re-derived); eccentric fixture (v scaled by 0.7 gives e = 0.51, a = d/1.51); Table 15.1 observed orders (VV 1.999, 2.000; RK4 3.835, 3.921, Ex. 5); (15.7) = eps/3 and its numerical values; Exercises 1-6.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 16
- [B] Exercise 2 answer: "Since j = -d_t u at leading order, ..." is not what (16.3) gives; the first equation of (16.3) is d_t u = -d_x j, so the relation used is d_x j = -d_t u. As written the substitution is dimensionally and algebraically wrong, although the result (16.4) is right.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (16.1); (16.2) re-derived from (14.1) in u, j; (16.3)-(16.5) (telegraph, mu_pm, D = 1/(2 gamma), consistent with Ch. 14's (1-s)/(2s) under s = gamma eps); Table 16.1 (mu_+ for k = 0.5 and 2.0; orders 0.985-1.112); (16.9)-(16.10) matrix, trace, determinant, and the expansion to mu^2 + 2 gamma mu + k^2 = 0; Table 16.2 drift orders (2.000); transport kernel (16.6)-(16.8) recomputed at T = 300 K, P = 101325 Pa, m = 6.6e-26 kg, b = 1.8e-10 m (eta = 2.6242e-5, kappa = 2.0586e-2, D = 1.9502e-5), Pr = 2/3, Sc = 5/6, Le = 5/4, the four scaling rules, ratio 7/6; Exercises 1, 3-6.

## Chapter 17
- [B] Figure 17.2 (three-radii ladder, Sect. 17.1) appears before Figure 17.1 (flowchart); numbering is not by order of appearance.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (17.1)-(17.3) (Bohr-ladder identities, T = 2 pi n^3 a_0/(Z^2 alpha c)); stored lengths and ratios (1 : alpha : alpha^2; a_0/r_e = 18778.865; r_e/R_int and R_int/R_lock = 1.8302); alpha c/a_0 = 4.134137e16 rad/s; (17.4)-(17.5) with fixed L (kappa^2 = (3-p) omega^2; p = 1, 2, 2.9 give 1.414214, 1, 0.316228; p = -1 gives the isotropic oscillator's 2 omega), p = 3 linear growth and p = 3.5 sinh prediction (4.92e-5), RK4 order 3.99989 from the three errors, (17.6), Exercises 1-6.

## Chapter 18
- [B] Figure 18.2 (voids diagram, Sect. 18.1) appears before Figure 18.1 (flowchart); same ordering fault as Ch. 17.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: void geometry (cube edge sqrt2 R, rho_t = 0.224745, rho_o = 0.414214, simple-cubic 0.732051), prices 0.045408, 0.426407 and ratio 9.3906; (18.4) from the four-vector set (re-derived; axis 1/9, diagonal 7/27, mean 1/5, relative range 0.7407); (18.5)-(18.6) (R_lock = 0.841236 fm, C_g = 1.000195379, W_eff = 3.000782 = 4 C_g - 1); look-elsewhere probabilities (0.156 and 0.17 per cent, uniform model); (18.7) varpi_b = 1.241873e-54 m and the legacy value 1.242116e-54 m with ratio 1/C_g; V_int, P_eff and the identity chain; Exercises 1-5.

## Chapter 19
- No formula or number errors found. Verified: (19.2)-(19.3) (E_e^max = 1.292581 MeV recomputed from the three rest energies; T_e^max = 0.781582; proton recoil 0.000751), (19.4) and the three shifts (-0.019972, -0.028960, -0.059917 eV; relative to Q 2.55e-8, 3.70e-8, 7.66e-8), the cut-capacity argument for (19.5) (bilinear in (a, b), corner minima give min(3Z, 3N, ZN)), all four rows of Table 19.1 recomputed, the domain statement (equal to 3 min(Z,N) whenever max(Z,N) >= 3; maxima 1, 2, 2, 4 against 3, 3, 3, 6 for the four small pairs), sample counts 1,817,439 + 182,561 = 2,000,000, Exercises 1-4.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 20
- [B] Figures 20.2 and 20.3 (Sect. 20.1) appear before Figure 20.1 (flowchart, after Impression 20.1); same ordering fault as Ch. 17 and 18.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (20.1)-(20.4) (matrix inverse, wedge), the six independent decompositions (He-4, Li-6, Li-7, Be-9, B-10, C-12), Fe-56 (20, 4), Pb-208 (36, 44), U-238 (36, 54); helion grammar (20.5) incl. He-3 (0,0), H-1 and H-2 invalid; Table 20.1 internal consistency (7,658 + 5,228 = 12,886; 108 + 2 = 110); (20.6) and the U-236 example ((38,52) -> (18,18) + (20,32)); the seven split counts sum to 19,427,330; (20.7) and the overlay identities; 7,139 wedge points for 3 <= Z <= 120 (7,140 with Z = 2); Exercises 1-4. The 287-record aggregates themselves (7,658, 5,228, 2,560) were not recomputed here (the engine's isotope list was not opened).

## Chapter 21
- No formula or number errors found. Verified: (21.1)-(21.3) (four cut corners 3Z + 3N, 3Z, ZN, 3N; regime split), (21.4) = N + 2 and 7,140 wedge points (Z = 2..120), every entry of Table 21.1 (capacity, internal contacts, slack, free slots for He-4, C-12, O-16, Ca-40, Fe-56, Pb-208), slack maximum 132 at U-234 (3Z - (N + 2) with Z = 92, N = 142), module slot pairs (alpha (2,2), deuteron (2,2), triton (1,4)), Table 21.2 distances (2 sqrt 2, 4 sin(theta/2), star spacing 3.265986, icosahedral 2.102924), Exercises 1-5. The mean slack 74.33 was not recomputed (isotope list not opened).
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 22
- [B] Figure 22.2 (Sect. 22.1) appears before Figure 22.1 (flowchart, after Impression 22.1); same ordering fault as Ch. 17, 18, 20.
- [C] Sect. 22.2: the recorded resistance-unit changes 3, 2, 1, -1, -2, ... skip 0 (the sequence is q - 1 - n for n < q - 1 and q - 2 - n for n >= q - 1). No expression is given, so the reader cannot reproduce it; one line stating the rule would make the sign change at n = 2 -> 3 checkable.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (22.1)-(22.2) and B + R = F; (22.3)-(22.4) arithmetic (20, 28, 50, 82, 126, 184) and the twelve sub-shell sums; all six rows of Table 22.1 recomputed from the onset rule; Euler argument and (22.5) (n(n - 5) <= 0); every row of Table 22.2 (V, E, F = 2 - V + E, 3V - 6); (22.6) = (n + 1)/6; equality case F = 2V - 4 (triangulation, n = 5 gives the icosahedral counts 12, 30, 20); the nine odd-odd natural nuclides (H-2, Li-6, B-10, N-14, K-40, V-50, La-138, Lu-176, Ta-180) all satisfy (22.7); Exercises 1-5.

## Chapter 23
- No formula or number errors found. Verified: Table 23.1 (B/E, B/A for d, t, He-3, He-4), spread (e_max - e_min)/mean = 1.114911, added-contact energies 2.2246, 6.2572, 10.2890, Table 23.2 (S_n(t) = 6.257230, S_n(He-4) = 20.578010, S_p(He-4) = 19.814203, S_p(He-3) = 5.493423), mirror identity (23.3) = 0.763807 MeV, bulk radius R(1) = 0.930032 fm, R(4) = 1.4763 fm and ratios 0.8811, 1.0044, (23.7) algebra (N_L + N_H - N_P = -nu), (23.8), logarithmic differential of (23.4), Exercises 1-4. The typed alpha entry (28.296000) differs from the mass-derived 28.295616 by 3.84e-4 MeV as stated; Table 23.1 uses the typed value.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 24
- [B] Figure 24.2 (Sect. 24.1) appears before Figure 24.1 (flowchart, after Impression 24.1); same ordering fault as Ch. 17, 18, 20, 22.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (24.1)-(24.3) (addition theorem; Q:Q = 6 w w r^2 r^2 P_2 per pair, Q:Q/(6 S_2^2)); known answers (Q = diag(-2,-2,4); P_2, P_3, P_4 at cosine 0 = -1/2, 0, 3/8); every entry of Table 24.1 recomputed from the pair-angle cosines of the four solids (tetrahedron I_3 = 0.556, I_4 = 0.259, I_6 = 0.395, I_5 = 0; cube I_4 = 0.259, I_6 = 0.395; octahedron I_4 = 0.583, I_6 = 0.125; icosahedron I_6 = 0.440 with I_2..I_5 = 0); the cancellation set (Q = 0 for h^2 w_a = s^2 w_r; I_4 = 0.600 recomputed); Table 24.2 (alpha ring I_2 = 0.250, pair 1.000, bent triton I_2 = 7/16 = 0.4375 recomputed from the centroid-shifted points); (24.4); the five inversion classifications; Exercises 1-4. The bent-triton I_3 = 0.4539, I_4 = 0.3403 and the alpha-ring I_4 = 0.688 were not recomputed.

## Chapter 25
- [B] Figure 25.2 (Sect. 25.1) appears before Figure 25.1 (flowchart, after Impression 25.1); same ordering fault as Ch. 17, 18, 20, 22, 24.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (25.1)-(25.3) (z = (Z alpha/n)^2, k = n/(Z alpha), z k^2 = 1; v_rot ratio 1/sqrt Z, 0.707107 at Z = 2; (25.3) returns Z alpha c/n); Lyman-alpha and Balmer-alpha ratio 5/27 (121.568446 / 656.469606 = 0.185185); reduced-mass factor and remainder x^2/(1 + x); both isotope ratios (1.000272099, 1.000090507) recomputed from the mass ratios; Balmer-alpha shifts 0.17858, 0.23797, 0.05939 nm from lambda(inf) = 656.1124 nm and the additivity check; He-3 n = 2 -> 3 wavelengths (164.0281 nm infinite nucleus, 164.0579 nm finite, difference 0.02985 nm); (25.9)-(25.10); approximation scale 53.25 ppm (Z = 1) and 47,926 ppm (Z = 30); Exercises 1-4.

## Chapter 26
- [C] Sect. 26.2, line 56: "hhis is a property of the declared power-law family" - a stray letter ("hhis" for "This"); looks like residue of the wording-sweep damage reported for this file.
- [C] Sect. 26.3: Figure 26.3 (with its caption) is inserted inside the sentence that introduces (26.9) ("... the Ritz combination (26.9) [figure] holds with maximum relative discrepancy ..."), splitting it. Move the figure after the paragraph.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (26.1)-(26.3) (1/2 m_e v^2 = Ry Z^2/n^2), (26.4) with slopes 2/3, 1, 2, 4 and radii at p = 2.9 (n^20: 1.049e6, 3.487e9, 1.1e12) and p = 3.5 (n^-4: 0.0625 at n = 2), (26.5), bisection half-widths h_12 = 1.6865e-2 and h_14 = 4.2162e-3 from the [1e-30, 1e30] bracket (ratio 4, order 1), (26.6)-(26.7), (26.8)-(26.9), (26.10) with (137 alpha)^2 = 0.999475, Exercises 1-4. Table 26.1 duplicates the new table added to the chapter earlier and is consistent with (26.4).

## Chapter 27
- [C] After (27.7): "The upper estimate is conservative because later ratios decrease toward beta^2 from below." The ratios (2j+1)/(2j+2) beta^2 of (27.6) increase toward beta^2 from below as j grows; they do not decrease. The bound holds because every ratio is at most beta^2.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (27.1) values (5.325e-5, 1.331e-5, 4.793e-2); (27.2) = 9.0565e-5 eV at n = 2; (27.3) for the 2P pair (4.5283e-5 eV; ratios 2 and 6); (27.4) series, coefficients C(2j, j)/4^j (1/2, 3/8, 5/16, 35/128) and ratio (27.6); (27.5) = (3/4) K_0 beta^2; the tail bound (27.7) (geometric majorant); (27.8); the stationary-perturbation result (27.10) re-derived (delta r = -eps E_1'/H; second-order term E_2 - E_1'^2/(2H)); Table 27.1 (7.245e-4, 3.946e-7, 3.440e-9 eV; ratios 1.9e4, 1836, 114.7); Exercises 1-4. Hydrogen's measured hyperfine splitting is larger than the order estimate by a coefficient of order ten; the chapter correctly presents the entries as orders with no coefficients.

## Chapter 28
- No formula or number errors found. Verified: (28.3) transform and FWHM = Gamma; convolution rules and sqrt(1.25); Voigt numerical FWHM 1.637595 (recomputed with scipy; approximation 1.637596, difference 3.4e-7); (28.8) amplitudes |x_2/x_1| = 0.235443, |x_3/x_1| = 0.083634 at e = 0.51 (recomputed from Bessel functions); RK4 order 4.35 from the first halving pair; (28.10)-(28.11) (exact recoil T = dE^2/(2 M_i c^2); 5.5398e-8 eV and ratio 5.432e-9 for the 1 -> 2 gap 10.198715 eV, which includes the reduced-mass factor); Exercises 1-5.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 29
- [A-text] The file still carries the "P -> r" damage reported in the wording-sweep incident (not restored): line 17 "rair prices" (Pair), line 45 "rositive leading principal minors" (Positive), line 100 "rrovenance" (Provenance), line 102 "rair prices and seats", line 103 "MEASURED-INrUT", line 104 "COMrUTED", line 113 "rrove lower bounds" (Prove), line 114 "(A, r)" (should be (A, P)), line 121 "-rromote" in the run command (-Promote). The run command as printed would not execute.
- [C] Sect. 29.4 caption: "The observed difference ranges from 0.0001 to 4.5186 eV" - these are computed relaxation energies; "observed" collides with the OBSERVED label (measurements). Use "computed".
- [C] Table 29.3: relaxation for Z = 3 and Z = 5 differ from vertical minus adiabatic by 1e-4 (5.1306 - 5.1304 = 0.0002 vs 0.0001; 9.2906 - 8.2500 = 1.0406 vs 1.0405) - rounding of the printed values only.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (29.1) and the one-electron limit (r = 1/Z, E = -Z^2 Ry); (29.2); He neutral energy -288/49 = -5.87755102 Ry recomputed in closed form (polar dyad price 8/7, r = 7/12), He first ionization 25.5454 eV; every relative discrepancy in Table 29.2 recomputed (mean absolute 1.94 per cent, maximum 5.25 per cent) and every adiabatic value in Table 29.2 matches Table 29.3; relaxation differences in Table 29.3; counts (360 gradient probes, 400 starts = 10 x 40, nine relaxation differences); Exercises 1-4.

## Chapter 30
- [A-text] The file is heavily damaged by an "h -> a" substitution (not restored; I corrected only the heading earlier). Counts of residue tokens: "Tae" (The) x13, "lengta" (length) x6, "aat" (hat; inside LaTeX as "\aat n", should be "\hat n") x6, "aas" (has) x6, "ca30_" (ch30_) x5, "wita" (with) x4, "Saowcase" (Showcase) x3, "Caapter" x3, "caecks" (checks) x2, "alpaa" (inside LaTeX "\alpaa", should be "\alpha") x2, plus "taen", "taat", "taose", "tais", "powersaell", "\matabb R^3" (should be "\mathbb R^3"), "aigaer", "waich", "Waat", "aow", "aave", "taeir", "eaca", "Way does", "pataways", "aorizon" (horizon), "Tae next aorizon" (section 30.6 heading).
- Consequences beyond wording: the companion and output links in the header and the run command in 30.7 point to "ca30_atomic_nuclear_correspondence" (files are ch30_...), so the links and the command are broken; the LaTeX in (30.1) (\aat n), in 30.2 (\matabb) and in 30.4 (\alpaa) will not render.
- Formula and number checks (done on the text as it stands): (30.2) similarity-fit formulas are the standard Umeyama/Horn forms; Proposition 30.1 and its proof are correct; Table in 30.3 verified by recomputation (cube I_4 = 0.2593, I_6 = 0.3951; icosahedron I_4 = 0, I_6 = 0.4400; cuboctahedron face normals (8 + 6 = 14 directions) I_4 = 0.001323, I_6 = 0.2608); the seat sequence of I_2 verified at N_e = 5 (7/12 = 0.5833, with the centroid shift), N_e = 10 (0.01000) and N_e = 2, 3, 4 (collinear, 1.000); scale ratios a_0/R_p = 6.29e4 and r_e/R_p = 3.349; H-D Balmer-alpha difference 0.17858 nm (Ch. 25). No numerical errors found.
- [C] Section 30.6 is a bulleted list headed "A, N, A, K" without numbering; other chapters number the next-horizon items. Section 30.8 has numbered exercises with questions and answers run together (no separate answer lines).

## Chapter 31
- No formula or number errors found. Verified: (31.1) re-derived (R_* = (mB/A)^(1/(m-1)), k = A(m-1)/R_*^3, D = (A/R_*)(1 - 1/m), k R_*^2/D = m); (31.3) inversion; third derivatives at k = 20, D = 2, R_* = 1 (Mie m = 10: -280; Morse a^2 = 5: -134.16; ratio 2.09); Morse k = 2 D a^2 and E''' = -6 D a^3 (k = 9, E''' = -40.5 for D = 2, a = 1.5); reduced masses (8.36311e-28, 1.114897e-27, 1.671792e-27 kg) and the H2/D2 frequency ratio 1.413863; (31.4): barrier 1 at g = 0, endpoint shift about -4e-22 (the Gaussian at the endpoints), relaxed barrier 0.859 recomputed by scanning x (top of the route near x = 0.22-0.23), reduction 0.140623; Exercises 1-5.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 32
- No formula or number errors found. Verified: Voigt-matrix eigenvalues (C11 + 2 C12 once, C11 - C12 twice, C44 three times) and the stability conditions (32.1) (the first condition C11 > |C12| is partly redundant given the other two, but the set is correct); isotropic reference (3, 1, 1) with A = 1; (32.2) and G_V - G_R = 3 (d - 2 C44)^2 / [5 (4 C44 + 3 d)] (re-derived); the bound (G_V - G_R)/G_H <= 2 (sweep value 1.9996 is consistent); (32.3); (32.4) with delta = 1 (amplitudes e^-1 = 0.367879, e^-2 = 0.135335; phase lags 1, 2 rad); Exercises 1-5.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 33
- No formula or number errors found. Verified: (33.1)-(33.2) incl. the x = 4 values (1/2, 1/16, 16 pi); r_e/R_p = 3.34911 and Om_H/R_lock = 3.34976; the six planetary Om values (mean 1476.791063 m; spread 1.403e-3 of the minimum); the 24.6-fold radius range (Saturn/Mercury); Earth-surface Om = 4.434139e-3 m (= GM/c^2), x = 1.4368e9; lunar-to-Earth ratio 1.00976 over a radius ratio of 59.7; (33.5) with the worked derivative at S = 0.4 (0.0230296); Exercises 1-5.
- [C] Sect. 33.3: the text says the Jupiter offset (+1.0e-3) is not decomposed. It equals the planet-to-Sun mass ratio M_J/M_sun = 9.55e-4 (Kepler's third law with M + m); Saturn would then be +2.9e-4 but the table shows -4e-4. Stating the Jupiter match and the Saturn mismatch would give the reader the decomposition already in hand.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 34
- No formula or number errors found. Verified: (34.1)-(34.2), a, e, p, turning points a(1 -+ e), Binet solution; the fixture (r_a = 1.51 gives eps = -1/2 and e = 0.51); (34.3)-(34.4) with the worked case kappa = 0.002, L^2 = 0.91 (exact 6.9160e-3 rad; leading term 6.9115e-3); hyperbolic periapsis 0.4142742 and deflection 2 arcsin(1/e) = 1.571296 rad for e = 1.41385996; Exercises 1-5 (e = sqrt 2 gives pi/2).
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 35
- [A-text] The file is damaged by an "f -> a" substitution (not restored). Residue includes "Edition oa" (header), "oa" (of), "aace-on" (face-on), "arom" (from), "aractions" (fractions), "uniaorm", "quantiaies", "aixed" (fixed), "ainite", "reaerence", "aorce" (force), "diaaerences", "oaaset", "reaine", "aail", "aater", "aactors", "aixtures", "eaaects", and the section heading "35.6 Implementation and veriaication". It also broke the LaTeX: "\arac" for "\frac" (in (35.1), (35.3), (35.4), (35.5) and the inline expressions) and "\leat" for "\left" (in (35.2) and (35.5)); those equations will not render. The meaning of every equation was checked by reading "\arac" as "\frac" and "\leat" as "\left".
- [C] Sect. 35.1: "The weighted second moment is 0.197531 R^2, while a uniform disc has R^2/4 = 0.25 R^2." 0.197531 = 16/81 is the second moment of the seven channel centres alone ((1/2)(8/9)(4/9) R^2, weights times squared centre distance per coordinate). Including each channel's own spread (rho^2/4 per coordinate for a disc of radius rho = R/3) gives 73/324 = 0.2253 R^2. The two numbers are not like for like; say which is meant.
- [C] Sect. 35.3: the iteration counts 4, 9, 33, 233, 2680 cannot be reproduced from (35.5) with one initial error: N |ln beta| = ln(e_0/tol) = 18.4, 20.7, 22.9, 24.6, 26.9 for the five cases, i.e. e_0 differs from case to case (roughly 0.1, 1, 8, 45, 500). State e_0 for each case or the rule that sets it.
- Verified correct: weights w_0 = 1/9 and w_1 = 4/27 (sum 1); (35.2); (35.3) (segment area arccos t - t sqrt(1 - t^2), derivative -2 sqrt(1 - t^2)/pi, maximum 2/pi = 0.637); gamma^-3 = 0.512 and gamma^-1 = 0.8 at 0.6 c; Gauss-Legendre moments 2, 2/3, 2/11; contraction ratio beta in (35.5) and the 1/(1 - beta) growth; Exercises 1-5.
- [C] Header date "Edition oa 18 November 2026" (see Ch. 12 note).

## Chapter 36
- No formula or number errors found; the text is not damaged. Verified: 8 systems x 4 epochs = 32 comparisons; the stated maxima (8.149 arcsec, Mercury at 3650 d; 2.5e-6 relative distance, Mercury) are the table maxima; Mercury's non-monotonic row; 731 = 7300/10 + 1 rows at ten-day spacing; the barycentre-drift figure (1.4127e-5 AU = 8.615e-8 x v x 7300 d requires v about 0.0225 AU/day = 38.9 km/s, a plausible Mercury speed at J2000); the 1-km Mercury perturbation (about 2.6 arcsec from mean-motion phase over 83 orbits, recomputed); the 0.02 per cent Jupiter and Neptune-omitted entries against the prose (1.0, 1.3 and 6.19 arcsec); Exercises 1-5. The ephemeris-derived numbers themselves were not reproduced (no Horizons data opened).
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 37
- No formula or number errors found. Verified: P_conv x 4 pi R_sun^2 = 1.4967e67 N, times c = 4.487e75 W = 1.172e49 L_sun; G_eff = c^2 varpi_b / m_p = 6.6730e-11 and (37.3) = R_lock/R_p = 0.999805 (re-derived from varpi_b = 4 l_P^2/R_p, consistent with Ch. 11 Table 11.3); varpi_sun = 1476.625 m (= GM_sun/c^2), N_b = 1.18903e57, structural mass 1.9888e30 kg; Lane-Emden pairs (sqrt 6, 2 sqrt 6), (pi, pi), (3.653754, 2.714055), (6.896849, 2.018236); n = 3 mean density 1.4101e3, central density 7.640e4 (rho_c/rho_mean = 54.18), central pressure 1.245e16 Pa (coefficient 11.05 G M^2/R^4); the 1/16 and 4 scalings; (37.5): F_CMB = 3.1289e-6 W/m^2, r_domain = 3.1202e15 m = 20857.3 AU; chain rate 8.9485e37 /s, neutrino rate 1.7897e38 /s, 1-AU flux 6.364e14 /m^2 s; Exercises 1-5.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 38
- No formula or number errors found. Recomputed with scipy (Bessel functions): the large-radius ratio at R = 200 h_R (1.000112553 against the 9/(8 y^2) value 1.000112500); the disc/scalar speed-squared ratios at R/h_R = 0.5, 1, 2.2, 5, 10, 20 (0.758, 1.052, 1.319, 1.247, 1.059, 1.012); the exponential-disc speeds at 5, 8.178, 11, 16, 25 kpc for h_R = 2.6 kpc and varpi = 7.636328e13 m (181.2, 173.2, 155.6, 127.0, 97.3 km/s); the disc peak at 2.15 h_R = 5.6 kpc. Table of Om_eff = v^2 r/c^2 (five rows) and ratios to varpi_bar (0.745, 1.169, 1.931, 3.187, 3.847); point-source speed at 25 kpc (94.3 km/s) and the factor 3.85; Exercises 1-5.
- [C] Sect. 38.1: "The computed peak is 1.345 at 2.89 h_R"; a fine-grid maximum is at 2.90 h_R (value 1.3452). The difference is grid size only.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 39
- [B] The solar source length used here is not the one given in Ch. 37. Recomputing: the one-way delay 1.2365726e-4 s and the limb deflection 4 varpi/R = 8.4924e-6 rad (1.75169 arcsec) both correspond to varpi = 1477.046 m (the engine koppa length Om_sun, as in Ch. 3), R_sun = 6.957e8 m and r_2 = 1.524 AU. With varpi_sun = 1476.625039 m, the value stated in Ch. 37 (and equal to GM_sun/c^2), the same formulas give 1.2362202e-4 s and 8.4900e-6 rad (1.75118 arcsec). Ch. 39 calls the quantity varpi_sun and states neither its value nor the choice; Ch. 3's ledger discloses the 1477.046 m origin, Ch. 39's does not.
- [C] The grazing ray uses r_2 = 1.524 AU here and 1.523679 AU in Ch. 3 (Table 3.4: 1.236552e-4 s); the 1.7e-5 relative difference between 1.2365726e-4 and 1.2365518e-4 s is that endpoint difference.
- [C] Sect. 39.1: "matching the second-order term to 6.0e-5 relative; the remainder is 5.9e-15 s". Ch. 3 gives the third-order term as 1.8e-16 s, so this remainder is 33 times the next term and reflects the quadrature accuracy (about 5e-11 of the delay), not the expansion. Ch. 3's quadrature reached 2e-15 of the delay.
- Verified correct: (39.1)-(39.3) (4 varpi/b), the Bouguer form (39.4) (constant index gives pi - pi = 0); second-order bending coefficient c_2 = pi (a + 2) recomputed by numerical Bouguer integration with n = 1 + 2z + a z^2 (a = 2, 3, 4 give 12.564, 15.704, 18.844; c_1 = 4.000002); Delta c_2 = pi; limb values pi x^2 = 1.41e-11 rad = 2.92e-6 arcsec; second-order delay difference Delta_2/3 = 3.3e-11 s; round trip 247.314 microseconds; Exercises 1-5. The cubic coefficient c_3 = 77.54 for the full active profile was not recomputed.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 40
- [A] Equation (40.4) has the wrong sign. With dt = -(Om + delta)^2/(c delta^2) d delta from (40.2) and C = delta/(Om + delta), C dt = -(Om + delta)/(c delta) d delta, so tau = -(Om ln delta + delta)/c + constant, or equivalently tau = [(Om ln delta + delta)/c] evaluated from delta to delta_0. As printed, tau = (Om ln delta + delta)/c + constant decreases as delta falls, contradicting the following sentence ("the local duration grows logarithmically, adding Om ln 10 / c per decade in delta"). Exercise 2 drops the same minus sign ("integrate (Om + delta) d delta/(c delta)" without noting the direction). The quoted value 6.713608 Om/c is correct: Om ln(0.5/1e-3) + (0.5 - 1e-3) = 6.2146 + 0.4990 = 6.7136, with initial delta_0 = 0.5 Om.
- [B] Sect. 40.3: the Sun's angular-impulse scale 4.4281e11 m^2/s corresponds to Om_sun = 1477.046 m (the engine koppa length), not to the 1476.625 m of Ch. 37 (which gives 4.4268e11). Same two-value issue as noted at Ch. 39.
- Verified correct: formal speed 2c at r = Om/4; (40.1) and the 1e-6 acceleration ratio at 0.01 R; (40.2); (40.3) re-derived (the bracket's derivative is r^2/(r - Om)^2, Exercise 1) and the RK4 time ct/Om = 1010.928216 recomputed from the closed form with delta_0 = 0.5 Om; late-time products (about 1.0018 at delta = 1e-4, quoted 1.00155 at ct/Om = 1e4); the 6.713608 integral; the Milky Way scale c varpi_bar = 2.2893e22 m^2/s; Exercises 1, 3-5.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 41
- No formula or number errors found. Verified: (41.2) chain rule; (41.3) identities (a_c, a_v, 2 a_k); the two routes both giving c = e^(S/2) with a_{P_l} = 1 and 2; the count of non-positive sin S on [0.1, 6.2] (fraction (6.2 - pi)/6.1 = 0.5014, i.e. about 501 of 1000 points); Exercises 1-5. The sampled values 1.4884 and 0.416 were not recomputed (they depend on the sampling grid).
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 42
- No formula or number errors found. Verified: rank 63 and nullity 107 - 63 = 44; 5 + 58 = 63 rows by arity and 63 - 5 = 58 relations outside the pairwise span; the row space has dimension 63 and is the orthogonal complement of the null space; Exercise 1 (rank 2, nullity 1, null vector (1, -1, 1)); Exercises 2-5. The frozen inventory (EXACT_CONSTRAINTS2.json) was not opened, so the matrix-level counts (107, 63, 44, arities) are taken from the output of record.
- [C] Sect. 42.6: "The runner used direct Python because the configured WSL mount was unavailable; captured output is preserved in the working record." This is process commentary about the tooling, not part of the finished account; the edition's writing rule excludes statements about how the run was produced. The sentence can go.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 43
- No formula or number errors found. Recomputed (numpy SVD): condition numbers 4.356e2, 2.802e5, 2.745e8 for Delta = 1, 0.1, 0.01; largest singular value 2.339 at Delta = 0 with two singular values zero (to rounding); duplicated sampling leaves 2.8023e5; adding the ten later samples gives 5.9584e4 (factor 4.70). (43.1) and the two-channel case (J = (1/2, 1/2), lambda = -1/2, F* = 1/4, dF*/db = 1/2 = -lambda); Exercises 1-5. The four-channel optimum (F* = 0.15862572) was not recomputed (its quadratic and constraint matrices are not printed).
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 44
- [C] Sect. 44.4: "satisfy z(1100) = 1100 and T(1100) = 3000.7755 K" - as printed, z(1100) = 1100 is wrong for the inverse map z(T) = T/T_CMB - 1 (it would give 1100/2.7255 - 1 = 402.6). The intended statement is z(T(1100)) = 1100, i.e. z(3000.7755 K) = 1100.
- [C] Sect. 44.5 (heading "The next horizon") opens with the model-contract paragraph (State, Rule, Solver, Ledger, Domain) that other chapters place in the input-ledger section; the heading then covers both.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).
- Verified correct: (44.1)-(44.2) (x_nu/x_lambda = 0.568253; b = 2.897772e-3 m K; a = 7.565733e-16; stored-constant offsets 7.87e-5 and 4.40e-6); two-component mixture (component energies 4.1748e-14 J/m^3 each; T_u = 3.2412 K; T_n = 1.5^(1/3) T_1 = 3.1199 K; spread 1.374 K); octave calibration (D = 1.3370e7 m, T_W(44) = 3812.86 K, CMB peak 10.4501 octaves above 760 nm and 10.0907 above 975 nm, Earth diameter 43.9306 octaves, factor 0.9530); T(1100) = 3000.7755 K and the peak wavelengths 965.750 nm (stored b) and 965.674 nm (computed b); Exercises 1-5. The best single-Planck fit (T = 3.8544 K, discrepancy 0.1623) was not recomputed.

## Chapter 45
- [C] Sect. 45.1: "At solar surface depth z_e = 2.123108e-6, relative difference is 2.123112e-6 and absolute difference is 4.507595e-12." The absolute figure equals z_e^2/(1 - z_e), i.e. it is for z_o = 0 (observer at infinity). For the matched surface-to-1-AU case of Sect. 45.3 (z_o = 9.873442e-9) the absolute difference is (z_e - z_o) z_e/(1 - z_e) = 4.486705e-12, which is what the velocity-equivalent entry 0.001345059 m/s implies (c x 4.4867e-12 = 1.3450e-3). Say which observer the first number refers to.
- Verified correct: (45.1)-(45.3); relative differences z_e/(1 - z_e) = 42.86 per cent at 0.3 and 1 per cent at 0.0099; the composition test at depths (0.30, 0.12, 0.02): B multiplies exactly (0.88/0.70 x 0.98/0.88 = 1.4), additive discrepancy -0.02922078 for B and 0.018 for A; the scaled-pair differences 1.0001e-4, 1.0010e-3, 1.0101e-2; z_B(0.999, 0) = 999; Table in 45.3 (c z_A = 633.5317 m/s, c z_B = 633.5330 m/s, difference 0.001345 m/s); Exercises 1-5.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 46
- No formula or number errors found. Verified: (46.1) (alpha m_p/(4 m_e) = 3.349763; /C_g = 3.349109), (46.2)-(46.3), constant-rate crossing ln 3.349763 = 1.208890 and the r(S) = -1 - S/2 case 2(sqrt(1 + ln R_0) - 1) = 0.9724668, ln C_g = 1.9536e-4, end state 1/3.349763 = 0.298529, crossing coordinates 2.41777941, 1.20888970, 0.60444485 for r = -0.5, -1, -2; Exercises 1-5.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 47
- No formula or number errors found. Verified: 760/780/975 nm temperatures (3812.8578, 3715.0923, 2972.0738 K from b = 2.897771955e-3 m K); 2.7255 x 1090 = 2970.795 K and 2.7255 x 1090.8 = 2972.9754 K; 1 MeV photon (1.239842e-12 m; 2.337211e9 K; T_0/T_E = 1.166134e-9 and its square 1.359868e-18); (47.1)-(47.4); log2(R_CMB/l_P) = 205.1970; b/R_CMB = 3.0416e-30 K; landmark span 2.0675 and smallest separation 3.033e-4 (975 nm against the 1090.8 release); loading ratio 1844.15/3073.58 = 0.6000007; (47.5)-(47.9) (slope -p; two-anchor slope ln(r_2/r_1)/ln(E_1/E_2)); Exercises 1-4.
- [C] Layout: the sections after 47.4 are unnumbered ("The next horizon", "Results and connections"), the implementation paragraph and the four exercises are run together in a paragraph (other chapters give a numbered Implementation section and separate question/answer lines), and the header line "Volume VI. Edition of 18 November 2026" differs from the pattern of the other chapters.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 48
- [B] Sect. 48.2, last paragraph: "The loaded speed c/sqrt(5.25) gives a compatibility duration 1098.6 Myr; the separate c/sqrt(3) convention gives 830.43 Myr." These durations are L/c_s with L = 147 Mpc, the observed scale (4.5359e24 m / 1.308402e8 m/s = 3.4670e16 s = 1098.6 Myr; 4.5359e24 / 1.730937e8 = 830.4 Myr), not the computed 145.8332 Mpc of the previous paragraph, which gives 1089.9 Myr and 823.8 Myr. The paragraph does not state which scale it uses, and the preceding sentence says the observed 147 Mpc "enters only in the subsequent comparison". Name the scale.
- Verified correct: (48.1)-(48.3); the 2 ln 2 example (Exercise 1); cycle counts 9e8 for C = 0.9; two-reservoir solution (separation 6.081006 at tau = 2 for k = +0.7; 405.519997 at tau = 1 for k = -0.7; sum 700); (48.6) by differentiating the logarithms; (48.7) with ln 7/1.4 = 1.389936; the release-acoustics chain: n_gamma = 16 pi zeta(3)(k_B T_0/hc)^3 = 4.107268e8 /m^3, n_b0 = 6.1e-10 n_gamma = 0.2505434, N = 902.17, c_s = c/sqrt(5.25) = 1.308402e8 m/s, L_eq = c_s/(2 Gamma) = 4.98791e21 m, L_0 = N L_eq = 4.499941e24 m = 145.833 Mpc (ratio 0.9921 to 147 Mpc); scaling n_b ~ eta^4 and (48.10); duration ratio sqrt(1.75) = 1.322876; Exercises 1-2. Gamma_esc (needs the stored coefficient kappa) was not recomputed.
- [C] Layout as Ch. 47: unnumbered "The next horizon" and "Results and connections" sections, exercises run into one paragraph with two items, header "Volume VI. Edition of ...".
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 49
- [C] Sect. 49.1, paragraph on the alpha: the two comparison numbers use different baselines. 6.8974e-3 is (4 m_p - m_alpha)/m_alpha, with four free protons; 7.591393e-3 is B/(m_alpha c^2) = 28.2956/3727.379, relative to the alpha mass, while the text says it is "against its four free constituents" (for 2 p + 2 n the binding fraction is 7.534e-3). Name the baseline of each.
- Verified correct: (49.1)-(49.2); radius ratio 12.2453; (49.3); (49.4)-(49.5) and (49.9) (rotation -4.9975e-4 rad at 45 deg and delta = 1e-3; first-order term -(delta/2) sin 2 phi, re-derived); isotropic mean g_0 (1 + delta/3); var(u^2) = 1/5 - 1/9 = 4/45; (49.7) logarithmic differential; (49.8); scalings of (49.6); Exercises 1-2. The alpha figure 6.8974e-3 was reproduced from masses.
- [C] Layout as Ch. 47-48 (unnumbered "The next horizon" and "Results and connections"; one-paragraph exercises; header "Volume VII. Edition of ...").
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 50
- No formula or number errors found; the text shows no damage. Verified: (50.1) and the equal-aperture form 2|A|^2 (1 + cos psi); (50.2) and V = 0.8 at r = 0.5; threshold-rule statistics (n = floor(mu + phi): variance f(1 - f) = 0.2331 at f = 0.37, Fano 0.011443 against the bound 1/(4 mu) = 0.012273; simulated 0.011452; Poisson 1.002335; ratio about 87.5); total-variation limit 1/pi from (1/2)<|cos psi|>; (50.3) coherence factor and its three values (0.820869, 0.169225, 2.675e-9 at 1, 3, 10 micrometres; 1/sigma_k = 1.59 micrometres); (50.6); (50.7)-(50.8) re-derived from the conditional multinomial (variance mu p_b (1 - p_b) + sigma_N^2 p_b^2; covariance p_b p_c (sigma_N^2 - mu)); Exercises 1-2.
- [C] Layout as Ch. 47-49.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 51
- [B] Sect. 51.1, first paragraph: "The instrument's sampled target gives S = -2.81200 +- 0.04497, an 18.06-standard-deviation separation from the local mixture fixture". 18.06 = (2.812 - 2)/0.04497 is the distance to the local bound |S| = 2 in units of the target's own uncertainty. Against the local mixture fixture (1.97000 +- 0.04469) the separation is (2.812 - 1.970)/sqrt(0.04497^2 + 0.04469^2) = 13.28 sigma. Either name the bound as the reference or quote 13.3.
- [C] Results line and (51.5): n = 2 (5/(2 sqrt 2 - 2))^2 = 72.853 (to 5 s.f.), which rounds to 72.85, not 72.86 (stated twice). The integer planning count 73 is unaffected.
- Verified correct: deterministic vertices S = +-2 (16 assignments) and the convexity bound; the cosine table gives E_00 = E_01 = E_10 = -1/sqrt 2 and E_11 = +1/sqrt 2, so S = -2 sqrt 2; (51.4) values 13.34 (400 m, 100 ns) and 0.3336 (10 m); (51.6)-(51.7) and sigma_S = sqrt(2/n) (four terms of 1/2); sigma = sqrt(2/1000) = 0.0447 against the simulated 0.04497; interval variance u_s^2 + u_o^2 and d ln v_min = d ln D - d ln delta; Exercises 1-2.
- [C] Layout as Ch. 47-50.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 52
- [C] Sect. 52.2: "At d/lambda = 100, the local magnitude exponent -d ln|B|/d ln d is 2.999775". Recomputed with the mode sum (52.1)-(52.2) in 40-digit arithmetic and the exponent (52.6) n_E = 3 + x E'(x)/E(x) at x = 0.01: 2.999718; the small-x series E/E_0 - 1 = -1.410 x^2 + 0.868 x^4 gives the same (3 - 2.82e-4). The quoted value corresponds to a coefficient of 1.125 x^2 rather than 1.410 x^2; it may come from a finite-difference step. The qualitative statement ("close to the cutoff-free value 3") is unaffected.
- Verified correct (recomputed with mpmath for the E(x) values): (52.1) normalisation 3/(pi lambda^4), g(0) = 1/(pi lambda^3), g'(q) = -q^2 e^(-lambda q)/(2 pi) so g'(0) = 0 and g'''(0) = -1/pi; the Euler-Maclaurin step (h^3 g'''(0)/720) giving E_0 = -pi^2/360 = -2.741556778e-2 and P = -a pi^2 hbar c/(120 d^4) (equal to -pi^2 hbar c/(240 d^4) at a = 1/2); E(x) at x = 0.08, 0.06, 0.04, 0.03 and the correction coefficient -1.409 x^2; the sign change at d/lambda = 0.81402 (x = 1.228473); lambda/d = 0.084402 for the 1 per cent deficit and the second-separation deficit 2.508e-3; the small-d limit B -> 1/(pi lambda^3), (d/lambda)^3/pi; thermal pressure 1.3916e-14 Pa and its ratio 1.0704e-11 to the ideal-plate pressure at 1 micrometre; (52.5) and d_* = 5.52863e-4 m; (52.6)-(52.8) re-derived; Exercises 1-2.
- [C] Layout as Ch. 47-51.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 53
- No formula or number errors found. Verified: (53.1)-(53.2) with q = k + p - m; every row of the table recomputed (D = 0.5, 1.999998, 4.980095, ln 10^12 = 27.631021, chi - 1 = 9.99999999999e11; speeds 1e-12 -> 1e-24, 1e-3 -> 1e-6, 0.0631 -> 0.00398); the boundary-case remark (displacement increases by ln 10^6 = 13.8155 over chi = 1e6 .. 1e12); chord displacement 2 rho |sin(alpha/2)| and the pivot example 2 x 3 x sin 0.35 = 2.0573869; (53.4)-(53.5) with the cutoff rule chi_max >= [(q - 1) eps]^(-1/(q-1)); endpoint-work integrability (a < 1); Exercises 1-2. The predicate counts (25, 25, 24, 24, 18 of 40) are taken from the output of record.
- [C] Layout as Ch. 47-52.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 54
- [C] Sect. 54.5: "For branch (b), the second derivative is -1/(1+z)." This is the redshift derivative of ln F_b (the second of the two local sensitivities), not a second derivative; "the second sensitivity" or "the redshift derivative" would read correctly.
- No formula or number errors found; the text shows no damage. Verified: R_CMB/c = 100.70 Gyr, 48 Gyr = 0.4767 of it (factor 2.10); R = ln(1 + z)/sigma_0 with sigma_0 = 7.285991e-27 /m gives 9.612932e26 m (z = 1100) and 9.599151e26 m (z = 1089), 0.902 and 0.757 per cent above the stored boundary; (54.1)-(54.2); branch (b) brighter by 2.5 log10(1 + z); hybrid offsets 5 log10(1 + z) = 0.206963, 0.880456, 1.505150, 2.385606 mag at z = 0.1, 0.5, 1, 2; the reparameterisation d' = d/(1 + z); (54.3) with z/(1 + z) = 0.0909, 0.3333, 0.5, 0.6667; sensitivities and the Jacobian (54.5); Exercises 1-2.
- [C] Layout as Ch. 47-53.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 55
- [A-text] The file is heavily damaged (not restored) by a letter substitution that maps c -> l and b -> o (and breaks some other letters): "Correspondenle" (Correspondence; also in the chapter title), "Novemoer", "lomparison" (x9), "ooservaole" (x7), "lorrespondenle" (x8), "ealh", "oudget", "estaolishes", "oranlh", "lhelked", "Classifilation taole" (table), "Exerlises". The substitution also reaches LaTeX and filenames: "\fral" for "\frac" (x17) and "\tfral" for "\tfrac" (x3); "\oeta" for "\beta" (x11); "l" for "c" in the equations ("l^2" for "c^2" x9, "v = l sqrt(Om/r)", "E = gamma m l^2"); "v_{\rm oro}" for "v_{\rm orb}" (x7); "lh55_framework_lorrespondenle.lpp" for "ch55_framework_correspondence.cpp" (header links, x5 occurrences of "lh55"); and the run command "Textoook_Showlase\tools\so_run.ps1 ... lh55_..." in the implementation paragraph. None of the equations in this chapter will render or run as printed.
- Formula and number checks (done on the decoded text): (55.1) circular speed and period; Om_sun = 1477.0459 m at 1 AU gives 29.7889 km/s and 365.2049 d, relative difference -1.410e-4 against 365.256363 d (recomputed; the offset is the Om_sun = 1477.046 against GM/c^2 = 1476.625 difference noted at Ch. 3 and 39); (55.2)-(55.3) invariant E^2 - (pc)^2 = m^2 c^4; (55.4)-(55.5) logarithmic perturbations (speed +-1/2, period -1/2 and +3/2); (55.6) series (1 + b^2/2 + 3b^4/8 + 5b^6/16; b + b^3/2 + 3b^5/8); row accounting (1 + 2 + 3 + 1 + 1 = 8 rows; one construction, two derived, five candidate); candidate values 0.428571, 2.1231e-6 and 6.8974e-3 agree with Ch. 45 and 49. No numerical errors found in the decoded equations.
- [C] Header date "Edition of 18 Novemoer 2026" (see Ch. 12 note; the month is also damaged).

## Chapter 56
- [A] Sect. 56.2, similarity paragraph: "Under Q -> aQ and v -> bv, r_photo scales as a/b, while the density at a fixed multiple x = r/r_photo scales as b^2/a." With n(r) = Q/(4 pi v r^2) and r = x r_photo = x Q sigma_ext/(4 pi v), n(x r_photo) = 4 pi v/(Q sigma_ext^2 x^2), which scales as v/Q, i.e. as b/a, not b^2/a. (The same expression gives n(r_photo) sigma_coll r_photo = sigma_coll/sigma_ext, as the paragraph states next, so the following sentence is right.)
- [C] The paragraph uses "b" both for the molecular scale (b = 1.9e-10 m in Sect. 56.1) and for the speed scaling factor (v -> bv); a different letter for the factor would avoid the clash.
- Verified correct: collision measure sigma = (6/7)(2b)^2 = 1.237714e-19 m^2 at b = 1.9e-10 m; viscosity, conductivity and diffusivity at 300 K, 1e5 Pa for the argon mass 6.6335e-26 kg (recomputed by scaling the Ch. 16 values: kappa = 1.84289e-2, D = 1.76917e-5, eta = 2.3612e-5); 1000 K conductivity 3.364642e-2 W/(m K) (square-root scaling); (56.1)-(56.2) with Pr = 2/3, Sc = 5/6, Le = Sc/Pr = 5/4; the scalings (56.5) and dimensional remarks; (56.3)-(56.4) and r_photo = 1.5915e4 m for Q = 1e28/s, v = 500 m/s, sigma_ext = 1e-20 m^2; the tangent-to-radial ratio pi and its truncated value 2 atan(1e4) = 3.141393 (difference 6.4e-5 relative); (56.6)-(56.8) with delta = 0.1890835 m for alpha = 1.3e-6 m^2/s and a one-day period, q^2 = omega/(2 alpha), gain 1/sqrt 2 and lag pi/4 at unit omega t_th; Exercises 1-2.
- [C] Layout as Ch. 47-54.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 57
- No formula or number errors found. Checked against the engine header (read-only): laws.hpp has 2917 lines; 128 [[nodiscard]] declarations; 160 "inline constexpr double" declarations (177 inline constexpr in all); 19 namespace names inside sdt::laws (measured, law_I, law_II, lock_geometry, law_III, law_IV, law_V, bridge, atomic, nuclear, coulomb_identity, law_VI, winding, topology, confinement, traction, mass_ratio, angular, depth_closure); 14 headers in Engine/include/sdt, lattice_structure.hpp has 74 lines; the stored l_P is defined at line 99, l_P3 at line 160, N at line 264 (the disclosure block of lines 100-119 is what other chapters cite as laws.hpp:111-119). Domain probes: clock_rate(1.5) = -0.5, clock_rate(-0.1) = 1.1, depth_from_c_far(1.5c, c) = 1 - sqrt 1.5 = -0.224745, NaN for gamma(1.1c) and v_circ(1.2c); interior-acceleration values (7.70545e-7 and 3.08218e-6 m/s^2 are consistent with a linear interior law g = v^2 r/R^2); the dimensional check of the point-source and interior forms.
- [C] Layout as Ch. 47-56.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 58
- No formula or number errors found. Verified: chord d = 2 r sin(psi/2) and (58.1) (equal to (2.2)); the five-part form (58.3) (equal to (2.3)); near-antipodal haversine error of order 2u/eps^2 (1.157 per cent at eps = 1e-7, consistent with Table 2.1); one double-precision unit in [1, 2) is 2.2204e-16, which at r = 1e7 m is 2.2204e-9 m; pole behaviour (acos returns 0, atan2 returns 1e-9); branch-cut jump 2 pi - 0.0200 = 6.2632 rad; (58.4) (r(t) >= |b|, polar angle pi/2); (58.5) and the sqrt(eps) onset of cancellation; h = 1 - delta^2/4 at the antipode; the unwrapping condition (steps below pi); Exercises 1-2. The 200-angle quantisation figure (relative step error 8.274e-8 for a 1e-10 rad increment) was not reproduced: a half-ULP rounding error of 1.1e-16 on a 1e-10 increment is 1.1e-6 in the worst case, so 8.274e-8 must be a mean over many angles; the sentence does not say which statistic it is.
- [C] Layout as Ch. 47-57.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 59
- [C] Sect. 59.1: "a position difference of 5.996e-4" between full-history and latest-only resume. The two endpoints differ by 2.998e-4 in each coordinate, so 5.996e-4 is the sum of the absolute component differences; the Euclidean separation is 4.240e-4. The text should say which measure is meant (the second statement calls it a "combined position difference").
- [C] Sect. 59.1: "eight distinct reasons because the two radius-zero cases and the central-body case share the same geometric reason". The ten listed cases (zero radius, non-finite radius, one body, 65 bodies, incompatible integrator, unknown version, Cartesian frame, non-finite polar angle, origin-centred body, zero-magnitude velocity) reach eight reasons only if two pairs merge (one body and 65 bodies under "invalid body count"; zero radius and the central body under one geometric reason); the sentence describes a three-way merge with "two radius-zero cases" that are not in the list. Name the merged pairs.
- Verified correct: ten refused + two accepted cases; the SHA-256 hash has 64 hex digits; endpoint coordinates differ by 2.99797e-4 per axis; 8 bodies x 3 components x 6 permutations = 144 components; (59.1) and the sufficiency argument (augmented state of h + 1 stored states); the non-associativity remark; Exercises 1-2.
- [C] Layout as Ch. 47-58.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 60
- [B] Sect. 60.1, first paragraph: "refinement from n = 4 to n = 8 changes maximum error from 0.13778 to 0.007858, ratio 17.532, near fourth-order scaling." Section 60.3 shows that n here is the number of fixed-point iterations of the retarded-time solve, whose error contracts by v = 0.5 per iteration (e_j = v^j e_0). Four more iterations therefore reduce the error by v^-4 = 16 (17.532 includes the nonlinearity of the force response); this is geometric convergence, not an order-four resolution scaling. The same applies to the visibility count ratio 16.370. The first paragraph should say that n is the iteration count and that the factor is v^-4.
- Verified correct: ratios 17.532 and 16.370 from the printed values; 8.144 per cent = 16288/200000 and 0.4975 per cent = 995/200000; (60.1) order estimator; unit-disc shadow area pi - [arccos 0.3 - 0.3 sqrt 0.91] = 2.161670741; the tensor-product decomposition (60.3) (identity checked algebraically); (60.2) and the closed form (60.4) t_r = (t - x_o)/(1 - v), error e_j = v^j e_0 and position error v^(j+1)|e_0|; the azimuth-shift spread ratio 9.187e-2/1.639e-2 = 5.6; the table's plateau remarks; Exercises 1-2.
- [C] Layout as Ch. 47-59.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 61
- [B] Sect. 61.1 (twice: first paragraph and after (61.4)): "At 3.3 turns and Omega = 1, the computed value is -3.157065e-2, matching the closed form -3.157043e-2." Evaluating (61.4) as printed with Omega = 1 and d = 1 gives C_d = -0.631409. The quoted -3.1570e-2 equals this times 0.05, so it is the value for the example's drift d = 0.05 (d/Omega = 0.05). The chapter does not state d at this point; state d = 0.05 or quote the per-unit-drift value -0.6314.
- [C] Sect. 61.1 and 61.3: "rho(sin 2 phi, t) = 0.0975". For phi = Omega t over four turns the correlation is -0.0975 (recomputed; sign negative, consistent with (61.12), whose first identity is -1/Omega). The magnitude 0.0975 is right.
- Verified correct (several recomputed numerically): (61.2) gains at Q = 50 (1.0009 at r = 0.03, 1.0101 at r = 0.1, 50 and phase pi/2 at resonance); (61.3) and the example values (0.249999594, 0.350000406, half-sum 0.300000000, half-difference 0.05000041); the 3.5-turn projection is zero to 1.7e-15 (seven full periods of cos 2 phi); (61.5) SE = sqrt(2/3600) = 0.023570 and [(X^T X)^-1]_00 = 5.5556e-4 = 2/M; (61.6)-(61.9) least-squares and generalised least-squares forms; the residualised-estimator (Frisch-Waugh) form (61.8) and information fraction in [0, 1]; (61.10) calibration model; (61.11) transfer function and the sensitivities (61.14) (re-derived); (61.12) integrals; (61.13) Cramer-Rao form with the weighted projector; Exercises 1-2.
- [C] Layout as Ch. 47-60.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 62
- No formula or number errors found. Verified: (62.1) with W = [[1,-1,0],[1,0,-1]] and C_x = diag(1, 4, 9) x 1e-6 gives [[5, 1],[1, 10]] x 1e-6; correlation 1/sqrt 50 = 0.1414; var(y1 - y2) = 13e-6, 15e-6 without the covariance (15.38 per cent overstatement); Phi(-0.6) = 0.27425 and the truncated mean 0.529581 (quoted 0.52957); the f = x^2 ratio sqrt 3 = 1.732 (consistent with m = 0.05, sigma = 0.1: first-order 0.0100, exact 0.01732); Exercises 1-3. The Monte-Carlo and polynomial-fit figures (1.294e-5; RMSE 0.01487, 0.08676, 0.02262) were not reproduced.
- [C] Layout: the sections "Implementation and verification", "Exercises with answers" and "Results and connections" are unnumbered in Ch. 62-64 (and the next-horizon section too); other chapters number them.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 63
- [C] Heading "Exercises with  nswers" (double space, missing letter "A"): residue of the wording-sweep damage; should read "Exercises with answers".
- No formula or number errors found (the chapter has none to check beyond the manifest description). The manifest and digests were not recomputed here.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

## Chapter 64
- [C] Exercise 3 asks "What makes an outstanding task executable?"; "outstanding" is among the words the edition's writing rule excludes in prose (use "remaining" or "open task" is also excluded; "next task" or "listed task" would do).
- [C] The file name is ch64_open_derivations_and_research_frontier.md while the chapter title is "The Research Programme" (and the companion is ch64_research_programme.py); the other chapters' file names follow their titles.
- Verified consistent: the eight closure codes (K, P, N, A, S, Z, C, B) and the dependency statement (K upstream of P, N, A, S, Z; C and B depend on K and Z) agree with Exercise 1 and with the codes used in the next-horizon lists of Chapters 1-63.
- [C] Header date "Edition of 18 November 2026" (see Ch. 12 note).

---
# FIX STATUS (2026-11-20)
Applied (by hand edits; some already present when I started, applied by someone else in parallel): Ch40 (40.4) and Ex. 2; Ch56 scaling (b/a, notation); Ch16 Ex. 2; Ch61 drift value, sign; Ch29/30/35/55/26/63 text restored; edition date unified to 18 November; Ch1, 4, 44, 45, 48, 49, 51, 52, 60 items.
Applied by me this pass: Ch42 process sentence removed; Ch64 "outstanding" -> "listed"; Ch8 Ex. 5; Ch27 ratio wording; Ch29 "computed"; Ch54 "redshift derivative"; Ch59 (L1/Euclidean; merged-reason pairs); Ch22 sign rule; Ch1 semisimple condition; Ch6 "about 1e-11"; Ch33 Jupiter mass ratio; Ch12 table fraction; figure order (Impression + flowchart moved ahead of the first figure in Ch17, 18, 20, 22, 24, 25; labels swapped to appearance order in Ch13 (13.2 <-> 13.4, files unchanged) and Ch2 (Tables 2.1 <-> 2.2), with FIGURE_INDEX, REGISTER and the Ch2 flowchart updated).
Not changed (author decisions or low value): solar source length 1477.046 vs 1476.625 m across chapters; layout of Ch47-64 closing sections; Ch64 file name; remaining small wording notes (Ch2, 4, 5, 9, 11, 58).
