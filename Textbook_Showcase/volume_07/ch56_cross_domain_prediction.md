# Chapter 56 — Cross-Domain Prediction

*Volume VII. Edition of 18 November 2026. Companion and output: [`ch56_cross_domain_prediction.cpp`](../examples/ch56_cross_domain_prediction.cpp), [`ch56_output.txt`](../validation/ch56_output.txt).* Cross-domain calculation reuses a declared constitutive relation while retaining domain-specific material and boundary inputs.

## 56.1 Transport estimates

At 300 K, $10^5$ Pa and molecular scale $b=1.9\times10^{-10}$ m, the gas-transport calculation gives viscosity $2.3612\times10^{-5}$ Pa s, thermal conductivity $1.8429\times10^{-2}$ W/(m K) and diffusivity $1.7692\times10^{-5}$ m$^2$/s. A generic outflow fixture gives photo-radius 1.5915$\times10^4$ m. The tangent-to-radial column ratio is 3.141393, matching $\pi=3.141593$ in the declared geometry. A one-day thermal cycle gives penetration depth 0.1890835 m for diffusivity $1.30\times10^{-6}$ m$^2$/s.

The transport equations form a reference model: state variables are density, temperature, flow speed and molecular scale; material coefficients define the closure; boundary and cycle conditions define the solve. The output values are conditional on these inputs.

For molecular mass $m$, number density $n=P/(k_BT)$, and collision measure $\sigma_{\rm coll}=\tfrac67(2b)^2$, the hard-lock kernel is

$$\eta=\frac5{16}\frac{\sqrt{mk_BT/\pi}}{\sigma_{\rm coll}},\quad \kappa=\frac{75}{64}\frac{k_B\sqrt{k_BT/(\pi m)}}{\sigma_{\rm coll}},\quad D=\frac38\frac{\sqrt{k_BT/(\pi m)}}{n\sigma_{\rm coll}}. \tag{56.1}$$

At fixed composition and $b$, the collision measure is common to the three coefficients. With $\rho=mn$ and monatomic $c_p=5k_B/(2m)$, direct cancellation gives

$$\mathrm{Pr}=\frac{c_p\eta}{\kappa}=\frac23,\qquad \mathrm{Sc}=\frac{\eta}{\rho D}=\frac56,\qquad \mathrm{Le}=\frac{\kappa}{\rho c_pD}=\frac54=\frac{\mathrm{Sc}}{\mathrm{Pr}}. \tag{56.2}$$

The three ratios contain only two independent constraints. Their constant values across the 27-state sweep test the algebra and the shared-kernel implementation. At fixed pressure, $\eta$ and $\kappa$ scale as $T^{1/2}$; because $n\propto P/T$, diffusivity scales as $T^{3/2}P^{-1}$. The tests recover slopes $1/2$, $1/2$, $3/2$ and $-1$ for the corresponding temperature and pressure variations. These scaling laws define a compact set of cross-predictions: a collision measure inferred from one coefficient fixes the other two without another free factor.

For the declared argon-like state at $300$ K, $10^5$ Pa and $b=1.9\times10^{-10}$ m, the computed collision measure is $1.237714\times10^{-19}$ m$^2$. Fixing this value from viscosity predicts conductivity $1.842890\times10^{-2}$ W m$^{-1}$ K$^{-1}$ and diffusivity $1.769174\times10^{-5}$ m$^2$ s$^{-1}$ exactly within the kernel. At $1000$ K, the same frozen measure predicts conductivity $3.364642\times10^{-2}$ W m$^{-1}$ K$^{-1}$ by the square-root temperature scaling. These equalities are internal kernel predictions; a material test would supply measured coefficients independently.

## 56.2 Optical and hydrodynamic coupling

For steady spherical outflow at constant speed $v$ and production rate $Q$, continuity gives $n(r)=Q/(4\pi vr^2)$. With constant extinction cross-section $\sigma_{\rm ext}$ and no destruction, outward radial optical depth is

$$\tau(r)=\int_r^\infty n(r')\sigma_{\rm ext}\,dr'=\frac{Q\sigma_{\rm ext}}{4\pi vr}. \tag{56.3}$$

The photospheric radius at $\tau=1$ is $r_{\rm photo}=Q\sigma_{\rm ext}/(4\pi v)$. The collision mean free path is $\ell=1/(n\sigma_{\rm coll})$, so

$$\mathrm{Kn}(r_{\rm photo})=\frac{\ell}{r_{\rm photo}}=\frac{\sigma_{\rm ext}}{\sigma_{\rm coll}}. \tag{56.4}$$

Production rate and flow speed cancel. Optical thickness therefore does not, by itself, determine whether the gas is in a continuum regime; the ratio of the two cross-sections controls the local Knudsen number at the defined photosphere. For the generic fixture $Q=10^{28}$ s$^{-1}$, $v=500$ m s$^{-1}$ and $\sigma_{\rm ext}=10^{-20}$ m$^2$, the radius is $1.5915\times10^4$ m.

The tangent column at impact radius $b$ integrates $Q\sigma_{\rm ext}/[4\pi v(b^2+l^2)]$ along line coordinate $l$. Over an infinite path, the integral is $Q\sigma_{\rm ext}/(4vb)$; the outward radial column at $r=b$ is $Q\sigma_{\rm ext}/(4\pi vb)$, giving ratio $\pi$. Truncation at $|l|=10^4b$ gives 3.141393, differing by $6.4\times10^{-5}$ from the infinite-path ratio. The geometry factor is independent of the shared prefactor and follows from the line-of-sight integral.

The cancellation in (56.2) can be checked by writing each kernel as a constant times its dimensional factors. With $s=\sigma_{\rm coll}$,

$$\eta\propto m^{1/2}T^{1/2}s^{-1},\qquad \kappa\propto m^{-1/2}T^{1/2}s^{-1},\qquad D\propto m^{-1/2}T^{3/2}P^{-1}s^{-1}. \tag{56.5}$$

Since $\rho=mn=mP/(k_BT)$ and $c_p=5k_B/(2m)$, the ratio $c_p\eta/\kappa$ cancels mass, temperature, cross-section and Boltzmann factors, leaving $(5/2)(5/16)/(75/64)=2/3$. For $\eta/(\rho D)$ the same cancellation leaves $(5/16)/(3/8)=5/6$. Then $\mathrm{Le}=\mathrm{Sc}/\mathrm{Pr}=5/4$. This algebra shows why the three ratios contain only two independent values: the third is an identity once the definitions share the same $\eta,\kappa,D,\rho,c_p$.

Dimensional checks provide a separate invariant from coefficient ratios. In (56.1), $\sqrt{mk_BT}$ has momentum units; division by area gives pressure-time, the unit of dynamic viscosity. The conductivity numerator $k_B\sqrt{k_BT/m}$ has power-per-length-per-temperature units after division by area. The diffusivity numerator is a speed and the denominator $n s$ has inverse-length units, leaving area per time. These checks constrain implementation dimensions without selecting the numerical hard-lock coefficients.

The photosphere and Knudsen relation also expose a useful similarity law. Under $Q\mapsto aQ$ and $v\mapsto g_vv$, $r_{\rm photo}$ scales as $a/g_v$, while density at a fixed multiple $x=r/r_{\rm photo}$ scales as $g_v/a$ when cross-sections remain fixed. At the photosphere, $n(r_{\rm photo})\sigma_{\rm coll}r_{\rm photo}=\sigma_{\rm coll}/\sigma_{\rm ext}$, so $\mathrm{Kn}=\sigma_{\rm ext}/\sigma_{\rm coll}$ is invariant under source-rate and speed changes. The cross-section ratio sets the local continuum scale at this radius.

For the slab response, substituting $T=e^{-qx}\cos(\omega t-qx)$ into the diffusion equation requires $q^2=\omega/(2\alpha_{\rm th})$. Therefore $\delta=q^{-1}=\sqrt{2\alpha_{\rm th}/\omega}$, and the phase lag accumulated over depth $x$ is also $x/\delta$. Doubling the cycle frequency reduces penetration depth by $1/\sqrt2$; multiplying thermal diffusivity by four doubles the penetration depth. The amplitude and phase share one scale, providing a paired response check for a measured periodic boundary.

## 56.3 Thermal response and cycle frequency

For a semi-infinite medium with diffusivity $\alpha_{\rm th}$ and angular frequency $\omega$, the periodic boundary solution has attenuation length

$$\delta=\sqrt{\frac{2\alpha_{\rm th}}{\omega}},\qquad T(x,t)=e^{-x/\delta}\cos\left(\omega t-\frac{x}{\delta}\right). \tag{56.6}$$

Substitution gives $\partial_tT=\alpha_{\rm th}\partial_x^2T$. With $\alpha_{\rm th}=1.30\times10^{-6}$ m$^2$ s$^{-1}$ and a one-day period, $\delta=0.1890835$ m. The numerical finite-difference discrepancy, normalized by the local amplitude of the time derivative, is $1.66\times10^{-7}$.

A lumped reservoir driven by $u(t)=\sin(\omega t)$ obeys

$$t_{\rm th}\frac{dT}{dt}+T=u(t). \tag{56.7}$$

In steady periodic response the transfer factor is $H=(1+i\omega t_{\rm th})^{-1}$. Consequently the gain and phase lag are

$$|H|=\frac{1}{\sqrt{1+(\omega t_{\rm th})^2}},\qquad \phi=\tan^{-1}(\omega t_{\rm th}). \tag{56.8}$$

The time integration recovers these expressions at $\omega t_{\rm th}=0.1,1,10$ to $6.5\times10^{-12}$. At unity ratio, gain is $1/\sqrt2$ and lag $\pi/4$. A single relaxation time predicts both amplitude and phase response over the frequency sweep; fitting the gain at each frequency independently would remove that joint constraint.

## 56.4 Reference model contract

Each calculation declares a state space, constitutive kernel, boundary conditions and domain: a dilute monatomic gas for transport, constant-speed spherical flow for the optical column, and a semi-infinite slab or single reservoir for thermal response. Synthetic settings remain CONSTRUCTION inputs. The resulting coefficients and response functions are computed from those declared closures, and the cross-domain values share only the inputs named in the ledger.

## 56.5 Input ledger

| Quantity | Provenance | Label |
|---|---|---|
| Boltzmann constant | CODATA | MEASURED-INPUT |
| $\pi$ | Mathematical constant | DERIVED |
| Material settings and generic outflow | Declared fixtures | CONSTRUCTION |
| Transport quantities | Companion | COMPUTED |

## The next horizon

- Derive coefficients from contact microphysics (K), then compare with measured material and outflow data (A, S).

**Implementation.** The executed instrument met all 33 registered checks. Build: `powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch56_cross_domain_prediction -Promote`.

**Exercises.** (1) Identify the dimensions of diffusivity. (2) Which inputs must change between a gas and a stellar plasma? The constitutive coefficients, composition and boundary state.

## Results and connections

Chapter 57 indexes the engine declarations used by the cross-domain calculations and links reader equations to implementation symbols.
