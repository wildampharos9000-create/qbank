import math
R=8.314;k=8.617e-5
Da,Ta=1.05e-15,1000.0; Db,Tb=5.9e-14,1200.0
Q=R*math.log(Db/Da)/(1/Ta-1/Tb); print("Q kJ/mol",Q/1000,"eV",Q/96485)
D0=Da/math.exp(-Q/(R*Ta)); print("D0",D0, Db/math.exp(-Q/(R*Tb)))
D1100=D0*math.exp(-Q/(R*1100)); print("D1100",D1100)
T=-Q/(R*math.log(1e-13/D0)); print("T for 1e-13",T, T-273.15)
print("slope",Q/(R*math.log(10)))
from scipy.special import erf
for z in (0.35,0.40,0.392): print(z,erf(z))
print(math.exp(-0.9/(k*300)))
print("Al at 660C",math.exp(-0.75/(k*933)))
for d in (0.1,0.05,0.025):
    N=1/d**2
    print(d,N,1+math.log2(N*645.16/1e4))
def at(w): return 100*(w/12.011)/(w/12.011+(100-w)/55.845)
print(at(0.022),at(2.14))
