# Chapter 55 — Framework Correspondence

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch55_framework_correspondence.cpp`](../examples/ch55_framework_correspondence.cpp), [`ch55_output.txt`](../validation/ch55_output.txt).* Correspondence maps relate mathematical forms; provenance identifies how each quantity entered the calculation.

## 55.1 Two-layer comparison

The instrument classifies eight observable-to-native mappings across three source classes: one construction, two derived correspondences and five candidate comparisons. A mapping records the observable, source class, discrimination status, native-to-equivalent relation, input chain and retained premises. This schema prevents a shared measured input from appearing as an independent prediction.

The eight rows cover four logical combinations: one A/none-known mapping, two B/none-known mappings, three A/candidate mappings, and one B/candidate mapping; the plate-amplitude row occupies class C/candidate. Candidate values include a convention separation of 0.428571 at depth 0.3, a solar-surface convention difference of $2.1231\times10^{-6}$, an alpha source-mass comparison of $6.8973\times10^{-3}$, and the detector-statistics contrast across reference rules. Each row states the input chain and retained approximation, making the target observable and possible comparison scale explicit.

Correspondence becomes a practical comparison after each row has a frozen native calculation, a comparison formula at matched order, independent input provenance and a measurement protocol. A row built from an input that already encodes the target observable establishes algebraic reconstruction. An independent prediction requires a separately fixed input chain and a held-out observable. The table carries those distinctions into later tests without combining provenance and discrimination into one score.

Numerical correspondences include the circular period $T=2\pi\sqrt{r^3/(c^2\mathrm{Om})}$ with $\mathrm{Om}=R/k^2$, the circular speed $v_{\rm orb}=c\sqrt{\mathrm{Om}/r}$ and Law V's movement budget. The solar native period is 365.2049 days against a measured sidereal year of 365.256363 days, relative difference $-1.410\times10^{-4}$. The comparison record names the stored solar source-strength input.

The circular relation follows from the native stationary central response $a=c^2\mathrm{Om}/r^2$ and the kinematic condition $a=v_{\rm orb}^2/r$:

$$v_{\rm orb}=c\sqrt{\frac{\mathrm{Om}}{r}},\qquad T=\frac{2\pi r}{v_{\rm orb}}=2\pi\sqrt{\frac{r^3}{c^2\mathrm{Om}}}. \tag{55.1}$$

With the engine orbital convention $\mathrm{Om}_\odot=R_\odot/k_\odot^2=1477.0459$ m at $r=1$ AU, these formulas give 29.7889 km/s and 365.2049 days. This convention differs from the mass-derived $GM_\odot/c^2=1476.625039$ m used in the stellar-structure chapter. The measured sidereal year is read only after that native calculation; the relative period difference is $-1.410\times10^{-4}$. Since $k_\odot$ is stored from a surface-speed relation scaled to planetary orbital speeds, the comparison shares an observational chain. The numerical agreement is a consistency correspondence for that input chain, while input provenance determines the evidential class.

The movement-budget relation is a separate map. Let $v_{\rm tr}$ denote translational speed and $v_{\rm pers}$ the persistent share:

$$v_{\rm pers}^2+v_{\rm tr}^2=c^2,\qquad \gamma=\frac{c}{v_{\rm pers}}=\frac{1}{\sqrt{1-v_{\rm tr}^2/c^2}}. \tag{55.2}$$

Defining $E=\gamma mc^2$ and $p=\gamma mv_{\rm tr}$ gives

$$E^2-(pc)^2=\gamma^2m^2c^4\left(1-\frac{v_{\rm tr}^2}{c^2}\right)=m^2c^4. \tag{55.3}$$

The identity follows algebraically from the adopted budget and definitions. It is checked across 20 speeds from $0.01c$ to $0.999c$; at the highest speed, subtracting two large terms leaves a relative roundoff of $4.9\times10^{-14}$ when scaled to the invariant difference, while the discrepancy relative to $E^2$ is below $3\times10^{-16}$. The cancellation scale is part of the numerical interpretation.

The provenance table uses one axis for input ancestry and a separate axis for discrimination. Class A denotes a derivation without a matched target input; B denotes a shared measured input carried through its chain; C denotes a calibrated parameter. “None known” means the compared observable functions coincide under the stated premises. “Candidate” marks a different prediction at an explicit scale for which a matched measurement can distinguish the forms. These labels answer different questions: a result can be derived yet non-discriminating, or calibrated and discriminating after the calibration is frozen.

## 55.2 Circular scaling and budget response

The circular identities expose how a source-length uncertainty propagates into orbital observables. With $\mathrm{Om}=R/k^2$, the acceleration law is $a=c^2\mathrm{Om}/r^2$. Equating this magnitude with $v_{\rm orb}^2/r$ gives equation (55.1). The speed ratio and period can then be written

$$\frac{v_{\rm orb}}{c}=\sqrt{\frac{\mathrm{Om}}{r}},\qquad \frac{T}{r/c}=2\pi\sqrt{\frac r{\mathrm{Om}}}. \tag{55.4}$$

The movement-budget domain $v_{\rm orb}\le c$ requires $r\ge\mathrm{Om}$. At fixed $\mathrm{Om}$, speed falls as $r^{-1/2}$ and period grows as $r^{3/2}$. Logarithmic perturbations give

$$d\ln v_{\rm orb}=\tfrac12(d\ln\mathrm{Om}-d\ln r),\qquad d\ln T=\tfrac32d\ln r-\tfrac12d\ln\mathrm{Om}. \tag{55.5}$$

The derivatives distinguish a source-scale perturbation from a radius perturbation. A fractional source-scale shift changes the speed by half that fraction and the period by minus half; a fractional radius shift changes the speed by minus half and the period by three halves. Matched measurements of speed and period therefore provide a consistency pair for the same circular branch, subject to common input provenance.

The persistent-share variable in (55.2) is $v_{\rm pers}=c\sqrt{1-\beta^2}$ with $\beta=v_{\rm tr}/c$. The exact energy and momentum definitions imply the invariant in (55.3). Expanding the energy about $\beta=0$ gives

$$\frac{E}{mc^2}=1+\frac12\beta^2+\frac38\beta^4+\frac5{16}\beta^6+O(\beta^8),\qquad \frac{p}{mc}=\beta+\frac12\beta^3+\frac38\beta^5+O(\beta^7). \tag{55.6}$$

The leading terms recover low-speed kinetic energy and momentum; higher terms follow from the same movement budget. Equation (55.6) supplies kinematic coefficients, while Chapter 27 applies the energy expansion to a closed atomic rung and separates a kinetic correction from the route-dependent spectral response. The correspondence is composable across chapters: the budget fixes the total series, and the closed-route model determines how that series enters a transition.

## 55.3 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Exact SI constants | Measurement chain | MEASURED-INPUT |
| Stored solar geometry and source-strength fit | Shared input | OBSERVED |
| Equation mappings | Derivation | DERIVED |
| Classification table | Companion | COMPUTED |

## The next horizon

- Replace candidate rows with same-chain predictions and measured comparison data (K, A, C).

**Implementation.** The executed instrument met all 19 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch55_framework_correspondence -Promote`.

**Exercises.** (1) Why can a shared input not independently test an output built from that input? (2) Separate provenance from discrimination for a formula correspondence.

## Results and connections

Chapter 56 carries a declared relation across domains while retaining each domain’s material and boundary inputs.
