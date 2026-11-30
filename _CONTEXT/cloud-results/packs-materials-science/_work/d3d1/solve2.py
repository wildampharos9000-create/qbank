import math
NA=6.022e23
a=2*(0.072+0.140); print("MgO",a,4*(24.31+16.00)/((a*1e-7)**3*NA))
print("diamond APF",math.pi*math.sqrt(3)/16)
print("BCC apf",math.sqrt(3)*math.pi/8,"FCC",math.pi/(3*math.sqrt(2)))
# 5.32 eV kJ/mol
print(5.324*96.485)
# Mg a and R
print("Mg R if a=2R",0.3209/2)
# HCP Mg volume
a_,c_=0.3209,0.5211; V=3*math.sqrt(3)/2*a_*a_*c_; print(V, V*1e-21, 6*24.31/(V*1e-21*NA))
print("A/R ", 4/math.sqrt(3))
# Cr example details
a=4*0.125/math.sqrt(3); V=a**3; print(a,V,V*1e-21, 7.19*V*1e-21*NA/52.00)
print("Cu rho details", 4*63.55/((0.3620387e-7)**3*NA), (0.3620387e-7)**3)
print("Al",(0.4044651e-7)**3, "Fe",(0.2863657e-7)**3)
