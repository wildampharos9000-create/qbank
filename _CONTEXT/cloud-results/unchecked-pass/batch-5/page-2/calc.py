"""Page 2 calc. Only arithmetic: Brayton cards 803 and 2557 (ideal air-standard, cp const, k=1.4),
and the nut-height card MD Elements 07|20 (assumption sweep, not settled)."""
import math
k=1.4; cp=1.005; e=(k-1)/k
T1=300.0; T3=1400.0; r=8.0

# simple Brayton, no regenerator
Tc=T1*r**e; Tt=T3/r**e
w=cp*((T3-Tt)-(Tc-T1)); q=cp*(T3-Tc)
eta_simple=w/q

# two-stage compression with intercooling back to T1, two-stage expansion with reheat to T3, no regenerator
rs=math.sqrt(r)
Tc1=T1*rs**e
Tt1=T3/rs**e
w2=cp*(2*(T3-Tt1)-2*(Tc1-T1))
q2=cp*((T3-Tc1)+(T3-Tt1))
eta_ic_rh=w2/q2
print(f"803/2557: simple Brayton eta={eta_simple:.3f}, w={w:.0f} kJ/kg; with intercool+reheat, no regen eta={eta_ic_rh:.3f}, w={w2:.0f} kJ/kg -> efficiency lower, net work higher -> option B (Decrease)")

# regenerator effectiveness 1 on the same intercooled/reheated cycle (exhaust Tt1 heats compressor air, ideal)
Treg=Tt1                      # air leaves regenerator at turbine exhaust T (ideal)
q3=cp*((T3-Treg)+(T3-Tt1))
print(f"803/2557 side check: with ideal regenerator added eta={w2/q3:.3f} (higher than simple {eta_simple:.3f}) -> the textbook caveat 'unless regeneration'")

# MD Elements 07|20: h/d where thread shear strength = bolt tensile strength, ISO coarse M12, k = share of pitch-circle area carrying shear
d,p=12,1.75
At=math.pi/4*(d-0.9382*p)**2; D2=d-0.6495*p
for tau in (0.5,0.6,0.75):
    print(f"07|20: M12 tau/sigma={tau}: h/d={At/(tau*math.pi*D2*0.5)/d:.2f} (spans 0.55 to 0.8 with the assumption; options 0.4/0.6/0.7/0.8 not settled)")
