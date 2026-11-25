import math
# card 4: rectangular section, tau_max / tau_avg. tau(y)=V/(2I)*(h^2/4-y^2), I=b h^3/12, A=b h
b,h,V=1.0,2.0,1.0
I=b*h**3/12; A=b*h
tmax=V/(2*I)*(h**2/4); tavg=V/A
print("card 4: tau_max/tau_avg =",tmax/tavg,"-> option A (3/2)")
# card 7: suddenly applied load (h=0): sigma = sigma_st*(1+sqrt(1+2h/dst))
for hh in (0,):
    print("card 7: sudden-load factor =",1+math.sqrt(1+2*hh/1.0),"-> option B (2 times)")
# card 8: on the circle, plane angle theta maps to 2*theta; max shear at theta=45 deg from principal plane
print("card 8: angle on Mohr circle from principal point =",2*45,"deg -> not 0/30/45 -> option D")
# card 9: tau on plane at theta from principal planes: tau = (s1-s2)/2*sin(2 theta)
s1,s2=100.0,40.0
for th in (0,22.5,45,90):
    print("card 9: theta=%5.1f tau=%7.2f"%(th,(s1-s2)/2*math.sin(math.radians(2*th))))
print("card 9: zero shear (minimum magnitude) at theta=0 (and 90 = the other principal plane) -> option A for 'inclined to principal planes'")
# card 14: van der Waals for N2 (Cengel: a=0.175 m6 kPa/kg2, b=0.00138 m3/kg, R=0.2968)
R,a,bb=0.2968,0.175,0.00138
T,v=175.0,0.00375
print("card 14: ideal gas P =%.0f kPa, vdW P =%.0f kPa (neither is 12,331)"%(R*T/v,R*T/(v-bb)-a/v**2))
# v that gives 12331 at 175 K
from math import isclose
lo,hi=0.0015,0.01
f=lambda v:R*T/(v-bb)-a/v**2-12331
for _ in range(100):
    mid=(lo+hi)/2
    if f(lo)*f(mid)<=0: hi=mid
    else: lo=mid
print("card 14: v giving 12,331 kPa at 175 K =%.5f m3/kg (not in stem)"%lo)
# cards 15/18: 237.6 Btu/min in kW
print("cards 15/18: 237.6 Btu/min = %.3f kW (stem 4.175 kW)"%(237.6*1.05505585262/60))
# card 17: mercury critical pressure
print("card 17: 1640 kgf/cm2 = %.1f MPa; 1587 atm = %.1f MPa; CRC 172 MPa; printed 108 MPa = %.0f atm"%(1640*0.0980665,1587*0.101325,108/0.101325))
# cards 28/30: Brayton, r=8, k=1.4, T1=300, T3=1300, two-stage intercool+reheat, no regenerator
k=1.4; e=(k-1)/k; r=8.0; T1=300.0; T3=1300.0
eta0=1-r**-e
def staged(n):
    rs=r**(1/n)
    wc=n*T1*(rs**e-1)          # per cp, perfect intercooling back to T1
    wt=n*T3*(1-rs**-e)         # per cp, perfect reheat back to T3
    # heat in: first combustor from T2 (after n-th compression) to T3, plus (n-1) reheats
    T2=T1*rs**e
    qin=(T3-T2)+(n-1)*T3*(1-rs**-e)
    return (wt-wc)/qin, wt-wc
print("cards 28/30: simple Brayton eta = %.3f"%eta0)
for n in (2,3):
    eta,w=staged(n)
    print("cards 28/30: %d stages with intercooling+reheat, no regenerator: eta = %.3f (< %.3f), net work %.1f vs simple %.1f"%(n,eta,eta0,staged(1)[1],staged(1)[1]) if False else
          "cards 28/30: %d stages intercool+reheat, no regen: eta = %.3f (simple %.3f), net work/cp = %.1f K (simple %.1f K) -> efficiency DECREASES, option B"%(n,eta,eta0,w,staged(1)[1]))
