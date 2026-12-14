# Chapter 31 — Molecular Bonding and Reactions

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.* Edition of 18 November 2026. $E(R)$ is configuration energy versus separation, $R_*$ is a stationary separation, $k=E''(R_*)$, $D=E(\infty)-E(R_*)$, and $\mu$ is reduced mass. Executable companion: [`examples/ch31_molecular_bonding_and_reactions.cpp`](../examples/ch31_molecular_bonding_and_reactions.cpp). Output: [`validation/ch31_output.txt`](../validation/ch31_output.txt), 22 checks.

## 31.1 Bond criterion and a closed reference family

A local bond minimum requires $E'(R_*)=0$ and $E''(R_*)>0$. Dissociation energy compares the relaxed separated structures with the relaxed minimum. An inward force alone specifies neither a stationary separation nor the local stiffness.

For the inverse-radius family $E=-A/R$, $E'=A/R^2>0$. A lower endpoint at a hard contact radius is an endpoint constraint; the derivative remains nonzero there. A separate short-range term supplies an interior stationary point. The Mie reference family

$$E(R)=-\frac A R+\frac B{R^m},\quad m>1,\quad A,B>0$$

has

$$R_*=(mB/A)^{1/(m-1)},\quad k=\frac{A(m-1)}{R_*^3},\quad D=\frac A{R_*}(1-1/m),\quad \frac{kR_*^2}{D}=m. \tag{31.1}$$

The Showcase evaluated four parameter sets; closed-form and numerical stationary radii agreed within $1.1\times10^{-16}$ relative error, and depth and dimensionless curvature ratio within $2.2\times10^{-16}$. The positive curvature establishes a local restoring response within this one-coordinate family.

## 31.2 Isotope response

For a fixed curve near its minimum, the harmonic coordinate obeys $\mu\ddot x=-kx$, giving $\omega=\sqrt{k/\mu}$. Thus

$$\frac{\omega_a}{\omega_b}=\sqrt{\frac{\mu_b}{\mu_a}}. \tag{31.2}$$

For H$_2$, HD and D$_2$, the stored masses give reduced masses $8.363110\times10^{-28}$, $1.114897\times10^{-27}$ and $1.671792\times10^{-27}$ kg. The H$_2$/D$_2$ frequency ratio is 1.413863. Both isotope ratios reproduce across five constructed curve families to $2.2\times10^{-16}$ relative error. Isotope scaling follows from inertia and local curvature; the ratio alone does not determine the full curve.

## 31.3 Parameter freedom and an additional observable

Given $(R_*,k,D)$ with $m=kR_*^2/D>1$, inversion of (31.1) gives

$$A=\frac{kR_*^3}{m-1},\qquad B=\frac{AR_*^{m-1}}m. \tag{31.3}$$

The companion mapped 1000 synthetic triples with $m>1$ and recovered the target observables to $10^{-10}$. The ratio $m$ must exceed one for this family. Three fitted quantities therefore do not provide an independent family test. A fourth observable can resolve curve shape. At matched $R_*=1$, $k=20$, $D=2$, the Mie and Morse references give third derivatives $-280$ and $-134.16$, a factor 2.09 apart. Anharmonicity, an overtone, or thermal expansion can supply such a comparison when measured for a selected molecule.

For the Morse reference $E=D(1-e^{-a(R-R_*)})^2$, $k=2Da^2$ and $E'''(R_*)=-6Da^3$. Numerical differentiation reproduced the values $k=9$ and $E'''=-40.5$ for $D=2,a=1.5$ within the registered tolerance.

## 31.4 Route-dependent barrier

Endpoint energies do not determine a reaction barrier. The constructed two-coordinate reference surface is

$$E(x,y)=(x^2-1)^2+2(y-0.3x^2)^2-g\exp[-(x^2+y^2)/w^2],\quad w=0.15. \tag{31.4}$$

The route minimizes over $y$ for each $x\in[-1,1]$. At $g=0$, endpoint energies are zero and the barrier is 1. With $g=0.4$, the endpoint shift is $-3.7\times10^{-22}$ while the relaxed barrier is 0.859377, a reduction of 0.140623. The top of the relaxed route shifts as the local term changes the saddle neighborhood. A rate prediction additionally needs mode populations and coupling along the route.

## 31.5 Reference-model contract and input ledger

State: separation $R$ for (31.1), or $(x,y)$ for (31.4). Governing law: declared Mie/Morse energy and constrained relaxation. Solver: analytic stationary-radius formula; finite-difference derivatives; 2001-point route with Newton relaxation in $y$. Ledger: minima and curvature, endpoint energy, and route barrier. Known-answer checks: identities (31.1)–(31.3), exact Morse derivatives and endpoint-preserving localized term. Sensitivity: curve shape controls anharmonic response; route-local perturbation controls the barrier. Domain: one-dimensional pair coordinate and the stated parameterized two-coordinate surface.

| Quantity | Provenance |
|---|---|
| Mie and Morse coefficients; route parameters | CONSTRUCTION: synthetic reference families |
| $m_p,m_d$ | MEASURED-INPUT: stored mass bindings |
| Reduced masses and isotope ratios | DERIVED from stored masses |
| Stationary radii, curvature, depths, derivative and barrier values | COMPUTED by Showcase companion |

## 31.6 The next horizon

- **K:** derive a molecular contact and wake energy from the engine response; remove the free curve coefficients.
- **A:** map a seated atomic state to molecular stiffness and anharmonicity; remove independent mode parameters.
- **P:** compute a reaction path with mode populations and excitation transport; remove the imposed route surface.
- **A:** compare a preselected fourth observable against measured molecular data; remove curve-family freedom.

## 31.7 Implementation and verification

Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch31_molecular_bonding_and_reactions -Promote`. The recorded run met 22/22 checks. Parameterized reference curves and route fixtures print `[SYNTHETIC]`.

## 31.8 Exercises with answers

1. **Derive $R_*$ for the Mie family.** Set $E'=A/R^2-mB/R^{m+1}=0$, giving $R_*^{m-1}=mB/A$.
2. **What does isotope substitution change in the harmonic ratio?** Reduced mass; $\omega_a/\omega_b=\sqrt{\mu_b/\mu_a}$.
3. **Why are three fitted observables insufficient for the Mie family test?** The three parameters reproduce $R_*,k,D$ when $kR_*^2/D>1$.
4. **Name a fourth shape-sensitive observable.** Third derivative at the minimum, overtone spacing, or thermal expansion.
5. **Why can equal endpoint energies accompany unequal barriers?** A route-local change can alter the saddle region while leaving endpoints fixed.

## 31.9 Results and connections

The chapter separates equilibrium, local stiffness, isotope scaling, curve shape and pathway structure into distinct observables. Chapter 32 carries the same constitutive question into condensed phases, where one material state must account for coexistence and transport.
