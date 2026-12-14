# Chapter 49 — Inertia and Equivalence

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch49_inertia_and_equivalence.cpp`](../examples/ch49_inertia_and_equivalence.cpp), [`ch49_output.txt`](../validation/ch49_output.txt).* Law IV maps mass to displacement volume and back, while engine acceleration is a source sum.

## 49.1 Displacement map

The instrument verifies the forward and inverse mass–volume map for electron, proton and deuteron, with $mc^2=P_{cf}V_{\rm disp}$. Additivity holds in mass. The electron and proton displacement-volume ratio is 1836.152673422, matching the CODATA mass ratio through the stored scale cancellation. Their exclusion-radius ratio is the cube root, 12.24530. These are computed correspondences within the implemented Law IV map.

The map has the closed form

$$V_{\rm disp}(m)=\frac{3m\ell_P^3c^2}{\Phi},\qquad P_{cf}=\frac{\Phi}{3\ell_P^3},\qquad P_{cf}V_{\rm disp}=mc^2. \tag{49.1}$$

The forward map is linear, so for any nonnegative mass weights $w_i$,

$$V_{\rm disp}\!\left(\sum_i w_i m_i\right)=\sum_iw_iV_{\rm disp}(m_i). \tag{49.2}$$

The inverse relation $m=P_{cf}V_{\rm disp}/c^2$ is exact within the same stored coefficients. The radius assigned to a spherical equivalent volume is $R_{\rm disp}=(3V_{\rm disp}/4\pi)^{1/3}$; hence $R_2/R_1=(m_2/m_1)^{1/3}$ for two inputs evaluated with a common coefficient. The cubic-root relation explains why the electron–proton volume ratio 1836.152673422 corresponds to a radius ratio of 12.24530.

Both $V_{\rm disp}$ and $P_{cf}$ contain the stored length scale with opposite powers. Substitution into their product cancels $\ell_P$ exactly. The volume itself scales as $\ell_P^3$, while the pressure coefficient scales as $\ell_P^{-3}$. Consequently, a common scale replacement changes the dimensional volume assignment but leaves the mass round trip and ratios among masses invariant. The instrument's $\ell_P\mapsto2\ell_P$ case checks the cancellation algebra directly.

This map defines an inertial bookkeeping correspondence. A second response law is needed to compare inertial resistance with acceleration under an external source. Write the acceleration of body $i$ under drive $D$ as $a_i=(g_i/m_i)D$. For two bodies, the differential ratio

$$\eta=\frac{2(a_1-a_2)}{a_1+a_2}=\frac{2(q_1-q_2)}{q_1+q_2},\qquad q_i=\frac{g_i}{m_i}, \tag{49.3}$$

depends only on the response ratios $q_i$, provided the drive is matched. If $g_i/m_i$ is assigned the same value for both bodies, $\eta=0$ is an algebraic identity. A differential measurement becomes discriminating when the response coupling is supplied independently of the inertial coefficient.

The differential analysis treats a directional response tensor $g=g_0(I+\delta\hat n\hat n^T)$. Isotropic orientation averaging gives $g_0(1+\delta/3)$. For $\delta=10^{-3}$, a 45-degree drive rotates by $-4.9975\times10^{-4}$ rad; principal-axis drive has zero rotation.

For unit drive direction $\hat D$, the scalar projection is

$$\hat D\cdot g\hat D=g_0\left[1+\delta(\hat n\cdot\hat D)^2\right]. \tag{49.4}$$

Uniform orientations satisfy $\langle\hat n\hat n^T\rangle=I/3$, producing the isotropic mean $g_0(1+\delta/3)$. The eigenvalue along $\hat n$ is $g_0(1+\delta)$; both perpendicular eigenvalues are $g_0$. For a drive at angle $\phi$ to $\hat n$, the response vector has components proportional to $((1+\delta)\cos\phi,\sin\phi)$ in the plane containing $\hat D$ and $\hat n$. The signed rotation is therefore

$$\Delta\phi=\tan^{-1}\!\left(\frac{\sin\phi}{(1+\delta)\cos\phi}\right)-\phi. \tag{49.5}$$

At $\phi=45^\circ$ and $\delta=10^{-3}$, this gives $-4.9975\times10^{-4}$ rad, close to the first-order expansion $-\delta/2$. At either principal orientation, the response remains parallel to the drive. Magnitude anisotropy and directional rotation are separate observables: a drive on an eigenaxis tests magnitude, whereas an oblique drive exposes rotation.

The engine acceleration sums $c^2\varpi_j\hat r_{ij}/r_{ij}^2$. Across tested probe strengths, the response is independent of probe strength. Engine source strength follows baryon count; Law IV mass includes binding differences.

For a fixed source configuration, the engine expression is

$$\mathbf a_i=c^2\sum_{j\ne i}\varpi_j\frac{\hat{\mathbf r}_{ij}}{r_{ij}^2}. \tag{49.6}$$

The sum excludes the test body's own index. Changing $\varpi_i$ therefore leaves $\mathbf a_i$ unchanged while changing the accelerations of other bodies through the source term. The single-source case reduces to $a=c^2\varpi/r^2$. The companion varies the test strength across three orders-of-magnitude intervals and obtains zero relative deviation at recorded precision.

The source coefficient is additive in baryon count in the engine implementation. An alpha and four free baryons therefore receive the same source coefficient by this definition. Law IV assigns masses through the displacement map. The mass deficit $4m_p-m_\alpha$ is $6.8973\times10^{-3}$ when normalized by $m_\alpha$, and $7.591288\times10^{-3}$ when normalized by $4m_p$; the latter is the binding fraction under the constituent-mass baseline. These comparisons expose the composition dependence between the engine's source convention and the mass map. The implementation-level acceleration result and the Law IV identity are distinct checks: their combination does not by itself establish an independently measured source-to-inertia correspondence.

The tensor construction and the source sum offer different discrimination channels. Tensor response predicts dependence on orientation relative to a material axis. Composition response compares $q_i=g_i/m_i$ across bodies with matched drive. The experimental design must separately control source geometry, test-body orientation, state, binding composition and calibration of the applied drive; otherwise an observed differential cannot be assigned uniquely to one response channel.

## 49.2 Scale sensitivity and tensor observables

Taking a logarithmic differential of equation (49.1), while treating $m$, $\ell_P$, $c$ and $\Phi$ as independent inputs, gives

$$\frac{dV_{\rm disp}}{V_{\rm disp}}=\frac{dm}{m}+3\frac{d\ell_P}{\ell_P}+2\frac{dc}{c}-\frac{d\Phi}{\Phi}. \tag{49.7}$$

The independence condition matters: if $\Phi$ is itself computed from the same measured constants, covariance terms must be retained before assigning an uncertainty. For two masses evaluated with common $\ell_P,c,\Phi$, the shared factors cancel exactly:

$$\frac{V_{{\rm disp},2}}{V_{{\rm disp},1}}=\frac{m_2}{m_1},\qquad \frac{R_{{\rm disp},2}}{R_{{\rm disp},1}}=\left(\frac{m_2}{m_1}\right)^{1/3}. \tag{49.8}$$

The volume ratio is a direct map identity, while the radius ratio follows by applying the same spherical-volume conversion to both entries. A shared calibration uncertainty in the common coefficient changes each absolute volume and radius but leaves these ratios unchanged. Differential uncertainty in the mass inputs remains in the ratios.

For the tensor response $g=g_0(I+\delta\hat n\hat n^T)$, the quadratic response along a unit direction $\hat D$ depends on the squared cosine $u^2=(\hat n\cdot\hat D)^2$. With $u=\cos\phi$, the in-plane output vector has components $g_0((1+\delta)\cos\phi,\sin\phi)$. The output angle is therefore the angle of the transformed vector, and the exact rotation in (49.5) may also be written

$$\tan(\phi+\Delta\phi)=\frac{\tan\phi}{1+\delta},\qquad \Delta\phi=-\frac{\delta}{2}\sin2\phi+O(\delta^2). \tag{49.9}$$

The first-order term vanishes on either eigenaxis and reaches magnitude $|\delta|/2$ at $45^\circ$. The scalar response and transverse rotation carry complementary information: $\hat D\cdot g\hat D$ measures the quadratic projection, while the direction of $g\hat D$ measures the off-axis component. A single-axis magnitude scan cannot reconstruct both eigenvalues and principal direction unless the scan spans independent orientations.

For isotropically distributed axes, rotational symmetry requires $\langle n_i n_j\rangle=C\delta_{ij}$. Taking the trace gives $1=3C$, hence $C=1/3$ and the averaged tensor is $g_0(1+\delta/3)I$. This average removes directional information from the mean while leaving orientation-dependent variance. Since $u$ is uniform on $[-1,1]$ for an isotropic axis relative to fixed $\hat D$, $\langle u^2\rangle=1/3$ and $\operatorname{var}(u^2)=1/5-1/9=4/45$. The directional response variance is consequently $g_0^2\delta^2(4/45)$ for the declared axis ensemble. A controlled rotation of one body can isolate the same angular dependence without requiring an ensemble assumption.

The point-source acceleration sum adds another scale transformation. If every source coefficient is multiplied by a common factor $s$, equation (49.6) gives $\mathbf a_i\mapsto s\mathbf a_i$; if every source distance is multiplied by $q$, the acceleration scales as $q^{-2}$. For a single source, logarithmic sensitivity is $d\ln a=d\ln\varpi-2d\ln r$. This scaling separates source calibration from geometric range calibration in a controlled comparison. The engine’s probe-strength invariance is a separate algebraic property: test-body source strength is absent from its own acceleration sum, while the test body continues to contribute as a source for other bodies.

## 49.3 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| CODATA masses and constants | Measurement chain | MEASURED-INPUT |
| Law IV volume map | Engine law | DERIVED |
| Numerical response | Companion | COMPUTED |
| Tensor anisotropy | Declared fixture | CONSTRUCTION |

## The next horizon

- Compute composite source response from a contact operator and compare with total displacement volume (K, N).

**Implementation.** The executed instrument met all 29 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch49_inertia_and_equivalence -Promote`.

**Exercises.** (1) Why does a radius ratio scale as the cube root of a volume ratio? Because spherical volume is proportional to $R^3$. (2) Average $\hat D\cdot g\hat D$ over isotropic axes using $\langle(\hat n\cdot\hat D)^2\rangle=1/3$.

## Results and connections

Chapter 50 separates a spatial pattern from its detector event process, extending the distinction between inertial response and recorded motion.
