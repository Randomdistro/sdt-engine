"""Deep-dive arithmetic checks. Each line restates a repo formula (file:line in the label) with the
repo's own constants (laws.hpp measured::, CODATA 2022). Exploratory items are marked UNREGISTERED."""
import math
c=299792458.; hb=1.054571817646156e-34; h=2*math.pi*hb; al=7.2973525643e-3; a0=5.29177210544e-11
mp=1.67262192595e-27; me=9.1093837139e-31; Rp=8.414e-16; G=6.6743e-11; lP=1.616255e-35
a=7.5657e-16; T0=2.7255; Rc=9.527e26; B=2.8978e-3; kB=1.380649e-23; Gyr=1e9*365.25*86400; Mpc=3.0856775814913673e22
re=al*al*a0; u=a*T0**4
out=[]
def p(s=""): print(s); out.append(s)
# C1 closure inversion (propose-only seat): l_P from an observed koppa of the baryon and the FLM07 lock wake
Ob=G*mp/c**2; w_lock=hb/(mp*c)
p("C1 koppa_b,obs = G m_p/c^2 = %.5e m (OBSERVED via G, torsion balance); wake = R_p_lock/4 = hbar/(m_p c) = %.5e m"%(Ob,w_lock))
p("   l_P = sqrt(koppa_b,obs * wake) = %.6e m ; stored 1.616255e-35 ; ratio %.6f"%(math.sqrt(Ob*w_lock),math.sqrt(Ob*w_lock)/lP))
p("   with measured R_p/4 as wake: %.6e m ; ratio %.6f (0.2%% R_p uncertainty -> 0.1%% on l_P)"%(math.sqrt(Ob*Rp/4),math.sqrt(Ob*Rp/4)/lP))
# C2 f_transfer in the ratio frame (UNREGISTERED)
Peff=4*al*hb*c/(math.pi*(4*hb/(mp*c))**2*re**2); Pconv=Rc*u/lP
p("C2 P_eff = %.4e Pa (laws.hpp:473) ; P_conv(l_P) = N u = %.4e Pa ; f = %.4e (laws.hpp:485, stored 2.125e-17)"%(Peff,Pconv,Peff/Pconv))
for nm,l in (("Wien b/T0",B/T0),("photon-number peak",3.670e-3/T0)):
    s=math.sqrt(l**3/Rc); Pc=Rc*u/s
    p("   UNREGISTERED far-field s = sqrt(lambda^3/R) [%s] = %.4e m ; P_conv(s) = %.4e Pa ; f(s) = P_eff/P_conv = %.3f ; l_P/s = %.3e"%(nm,s,Pc,Peff/Pc,lP/s))
# C3 exclusion radius rescale (V_disp proportional to s) (UNREGISTERED)
Phi=Rc*u*lP**2; Vd=3*me*lP**3*c*c/Phi; Rex=(3*Vd/(4*math.pi))**(1/3)
s=math.sqrt((B/T0)**3/Rc); Rex2=Rex*(s/lP)**(1/3)
p("C3 R_excl_e (laws.hpp:838) = %.4e m with stored l_P; scaling V_disp ~ s gives %.4e m at s = %.3e m ; r_e = %.4e m"%(Rex,Rex2,s,re))
# C4 state28d P11 closure candidate
Pc=2.459e48
p("C4 state28d.hpp:174-179: stated candidate S ~ P_conv/R_torus = %.1e to %.1e Pa/m for R = 1e-10..2.8e-15 m ; the coded scale is 1e10 Pa/m (gap %.0e to %.0e)"%(Pc/1e-10,Pc/2.8e-15,Pc/1e-10/1e10,Pc/2.8e-15/1e10))
# C5 cosmology.hpp:122 'R_CMB = ln(1+z_rec)/sigma_0'
for nm,H0 in (("Planck 67.4",67.4e3),("SH0ES 73.04",73.04e3)):
    sig=H0/Mpc/c*1.0
    for z in (1089,1100):
        p("C5 ln(1+%d)/sigma_0 [%s] = %.4e m vs laws.hpp:198 R_CMB = 9.527e26 (ratio %.4f)"%(z,nm,math.log(1+z)/(H0/(Mpc*1e0)/c),math.log(1+z)/(H0/(Mpc*1e0)/c)/Rc))
# C6 two ages in cosmology.hpp
p("C6 cosmology.hpp: t_light_travel = R_CMB/c = %.2f Gyr (line 129-130) ; age_SDT_Gyr = 48.0 (line 135) ; ratio %.3f"%(Rc/c/Gyr,Rc/c/Gyr/48.0))
# C7 clock-rate form: Ruleset T16 sqrt(1-zR/r) vs depth_closure clock_rate = 1-z (laws.hpp:2859)
zS=1476.63/6.957e8
p("C7 solar surface z = %.4e ; first-order rate shift: sqrt(1-z) -> %.1f m/s ; (1-z) -> %.1f m/s (measured 633 m/s; laws.hpp:2856-2858)"%(zS,c*zS/2,c*zS))
# C8 electron body scale candidates
p("C8 laws.hpp:2476 r_electron_body_open = 3.0e-20 m ; laws.hpp:838 R_excl_e = %.3e m ; ratio %.2f"%(Rex,3.0e-20/Rex))
# C9 hop-count/age identity at any constant s
p("C9 N t_hop = R/c at constant s: "+", ".join("%.1e m -> %.4f Gyr"%(s_,(Rc/s_)*(s_/c)/Gyr) for s_ in (1e-35,1e-30,1e-18)))
open("deep_dive_checks_run.txt","w",encoding="utf-8").write("\n".join(out)+"\n")
