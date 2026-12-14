# Chapter 29 — Many-Electron Organisation

*Volume IV — Atomic Recurrence, Spectra and Material Organisation.*  
Edition of 18 November 2026. Shell radii $r_g$ are in $a_0$ units; energies are in Rydberg units. $w_{ij}$ is a pair price and $g(i)$ maps seat $i$ to a shell group.  
Executable companion: [`examples/ch29_many_electron_organisation.cpp`](../examples/ch29_many_electron_organisation.cpp). Output of record: [`validation/ch29_output.txt`](../validation/ch29_output.txt), 16 checks.

## 29.1 Seat geometry and energy functional

The engine many-electron construction assigns fixed angular seats and relaxes independent group radii. The seat sequence is two polar $n=1$ seats, two polar $n=2$ seats, then six $n=2$ lanes arranged as three $120^\circ$ directions and their antipodes. Each occupied group has one radius. For up to ten electrons, the number of independent radial variables is at most three.

The engine energy in Rydberg units is

$$E(\mathbf r)=\sum_i\left[\frac{n_i^2}{r_{g(i)}^2}-\frac{2Z}{r_{g(i)}}\right]
+\sum_{i<j}\frac{2w_{ij}}{d_{ij}},\qquad
d_{ij}^2=r_i^2+r_j^2-2r_ir_j\cos\theta_{ij}. \tag{29.1}$$

Pair prices encode the registered geometric rules: $8/7$ for the polar $s$ dyad; $7/8$ between unlike principal-index seats; $\pi/3$ for the $2s$–$2p$ relation; 1 for $p$ lanes at $60^\circ$; $(6/7)$ times the registered path-to-chord ratio plus $1/14$ at $120^\circ$; and $1/14$ at $180^\circ$. The functional and seat order are engine construction inputs. No element-specific screening coefficient is inserted.

## 29.2 Reference-model contract and stationary states

The optimization uses log-radii $u_g=\ln r_g$, which keep every radius positive. For one pair term, the derivative is

$$\frac{\partial}{\partial\ln r_i}\left(\frac{2w_{ij}}{d_{ij}}\right)
=-\frac{2w_{ij}r_i(r_i-r_j\cos\theta_{ij})}{d_{ij}^3}. \tag{29.2}$$

The analytic gradient is compared with a Richardson-extrapolated central difference on 360 SYNTHETIC log-radius fixtures across $Z=1,\ldots,10$ and $1\le N_e\le\min(10,Z+2)$. Worst relative difference, normalized by $\max(1,|E|)$, is $4.993\times10^{-7}$ against the registered $10^{-6}$ tolerance.

For each neutral state, the engine solver returns converged radii. An independent BFGS minimizer with Armijo backtracking starts from 40 SYNTHETIC log-radius vectors drawn over $r\in[0.05,6]$. Every element has at least 39 converged starts; all force discrepancies are below $10^{-8}$. For $Z=1,2$, one distinct minimum is found; for $Z=3,\ldots,10$, two distinct minima are found by the 40-start search. The lowest energy found matches the engine's returned energy within $10^{-7}$ Ry for every element. This is a finite multi-start comparison, not a proof over every admissible radius vector.

| $Z$ | Neutral energy (Ry) | Distinct minima found | Largest force discrepancy |
|---:|---:|---:|---:|
| 1 | -1.00000000 | 1 | $3.6\times10^{-15}$ |
| 2 | -5.87755102 | 1 | $4.2\times10^{-16}$ |
| 3 | -15.11177308 | 2 | $8.8\times10^{-11}$ |
| 4 | -29.46406523 | 2 | $1.5\times10^{-9}$ |
| 5 | -49.32608207 | 2 | $1.2\times10^{-12}$ |
| 6 | -75.56018764 | 2 | $1.3\times10^{-9}$ |
| 7 | -108.87600336 | 2 | $2.3\times10^{-13}$ |
| 8 | -149.62774997 | 2 | $2.2\times10^{-15}$ |
| 9 | -198.77322831 | 2 | $6.8\times10^{-16}$ |
| 10 | -257.02040333 | 2 | $1.6\times10^{-14}$ |

Table 29.1. Engine neutral minima and independent-start search. For $Z=10$, 39 of 40 starts converge; all other rows have 40 converged starts.

At each returned neutral state, a finite-difference Hessian in log-radii is formed from analytic-gradient differences with step $10^{-4}$. Positive leading principal minors establish positive definiteness for the one-, two- or three-dimensional radial state. For $Z=10$, the minors are $3.7478\times10^2$, $2.4538\times10^3$ and $1.3648\times10^5$.

## 29.3 First ionization energies

The relaxed first-ionization energy is the energy difference between the neutral minimum and the independently relaxed ion with one fewer electron. The engine computes all ten values before loading the comparison values.

| Element | Computed (eV) | Measured (eV) | Relative discrepancy |
|---|---:|---:|---:|
| H | 13.6057 | 13.5984 | +0.05% |
| He | 25.5454 | 24.5874 | +3.90% |
| Li | 5.1304 | 5.3917 | -4.85% |
| Be | 8.8334 | 9.3227 | -5.25% |
| B | 8.2500 | 8.2980 | -0.58% |
| C | 11.2791 | 11.2603 | +0.17% |
| N | 14.6434 | 14.5341 | +0.75% |
| O | 13.5511 | 13.6181 | -0.49% |
| F | 17.1657 | 17.4228 | -1.48% |
| Ne | 21.1595 | 21.5645 | -1.88% |

Table 29.2. Computed values versus the registered observed list. Mean absolute discrepancy is 1.94%; maximum discrepancy is 5.25%. Every discrepancy lies within the preregistered 10% window. The comparison covers ten elements under one functional and one optimization specification; independent spectral and structural observables provide further tests.

## 29.4 Vertical and relaxed ionization

Vertical ionization evaluates the ion energy at neutral radii; adiabatic ionization uses the ion’s separately minimized radii. Their difference is the relaxation energy:

$$E_{\rm relax}=E_{\rm ion}(\mathbf r_{\rm neutral})-E_{\rm ion}(\mathbf r_{\rm ion}). \tag{29.3}$$

| $Z$ | Vertical ionization (eV) | Adiabatic ionization (eV) | Relaxation (eV) |
|---:|---:|---:|---:|
| 2 | 26.6561 | 25.5454 | 1.1107 |
| 3 | 5.1306 | 5.1304 | 0.0001 |
| 4 | 9.0862 | 8.8334 | 0.2528 |
| 5 | 9.2906 | 8.2500 | 1.0405 |
| 6 | 12.8959 | 11.2791 | 1.6168 |
| 7 | 16.8880 | 14.6434 | 2.2446 |
| 8 | 16.5079 | 13.5511 | 2.9568 |
| 9 | 20.7585 | 17.1657 | 3.5928 |
| 10 | 25.6781 | 21.1595 | 4.5186 |

Table 29.3. Frozen and relaxed ionization energies. Minimization makes the relaxed ion energy no greater than the ion energy at the neutral geometry. The computed difference ranges from $0.0001$ to $4.5186\ {\rm eV}$ across the listed ions.

## 29.5 Reference-model contract and input ledger

| Element | Specification |
|---|---|
| State | Fixed angular seats and one radius per occupied group |
| Variables | One to three log-radii $u_g$ |
| Objective | Equation (29.1), Rydberg units |
| Optimizer | Engine solver plus independent BFGS/Armijo multi-start search |
| Stationarity | Analytic gradient, checked by Richardson finite differences |
| Stability | Finite-difference Hessian in log-radii |
| Known answer | One electron: $r=1/Z$, $E=-Z^2$ Ry |
| Domain | Up to ten electrons; neutral and singly ionized states for $Z=1..10$ |
| Validation | First ionization values for H through Ne; 10% registered window |

| Quantity | Provenance | Role |
|---|---|---|
| Pair prices and seats | Engine dodecardinal construction | CONSTRUCTION inputs |
| $Z$, $\mathrm{Ry}$ | Engine measured entries | MEASURED-INPUT scale |
| Neutral and ion radii/energies | Optimizer output | COMPUTED minima |
| Ionization comparison list | Registered observed values | OBSERVED |
| Random log-radius vectors | Fixed-seed start generator | SYNTHETIC search fixtures |

## 29.6 The next horizon

1. Derive seat order and pair prices from one directional contact-response operator, then retain fewer independent geometric coefficients (A, K).
2. Extend occupancy beyond ten electrons with a declared shell-state transition rule and validate new elements out of sample (A, Z).
3. Compare the same relaxed configurations with radii, excitation spectra and electron-density observables in addition to ionization energies (A, S).
4. Prove lower bounds or use deterministic global optimization to bound the minimum over the full log-radius domain (A, Z).
5. Derive the relation between frozen and relaxed protocols for photoionization and threshold measurements (A, P).

## 29.7 Implementation and verification

Build and run from the repository root:

```powershell
powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch29_many_electron_organisation -Promote
```

The instrument covers the one-electron limit, 360 gradient probes, 400 independent neutral starts, Hessian positivity, ten ionization comparisons and nine relaxation differences. **All 16 checks met.** Search-start fixtures print `[SYNTHETIC]`.

## 29.8 Exercises and answers

**Exercise 1.** Minimize $1/r^2-2Z/r$.  
*Answer.* Setting the derivative $-2/r^3+2Z/r^2$ to zero gives $r=1/Z$ and energy $-Z^2$ Ry.

**Exercise 2.** Derive the pair gradient in (29.2).  
*Answer.* Differentiate $2w/d$ with respect to $r_i$, use $\partial d/\partial r_i=(r_i-r_j\cos\theta)/d$, then multiply by $r_i$ for $\partial/\partial\ln r_i$.

**Exercise 3.** Why is vertical ionization at least the relaxed ionization energy?  
*Answer.* The relaxed ion is the minimum over radii; the vertical value evaluates the same ion energy at one specified radius vector.

**Exercise 4.** What do two distinct minima in the start search imply for numerical practice?  
*Answer.* Initial conditions can reach different basins; compare multiple starts and retain the lowest converged energy found.

## 29.9 Results and connections

Chapter 25 supplies the Rydberg and reduced-mass scale. Chapters 27–28 add mode response and line broadening. Chapter 30 compares atomic and nuclear organization using one frozen construction across observables.
