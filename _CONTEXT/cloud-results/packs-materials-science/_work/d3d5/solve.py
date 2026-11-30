import math
R=lambda x,n=3: round(x,n)
print("WE2 CE_IIW 4140 (C.40 Mn.85 Cr.95 Mo.20 Ni0 Cu0 V0):", 0.40+0.85/6+(0.95+0.20)/5)
print("   1020 (C.20 Mn.45):",0.20+0.45/6)
print("   cast CE: C3.4 Si2.0 P0.2:",3.4+(2.0+0.2)/3, " C3.6 Si2.4 P.15:",3.6+(2.4+.15)/3)
print("   eutectic C at Si=2,P=.2:",4.3-(2.2)/3)
# plate weights
rho=0.2836
print("WE3 plate 3/16x6x20ft lb", 3/16*72*240*rho, "1/2x4x8 ft lb", .5*48*96*rho, "kg",.5*48*96*rho*0.45359, "1/2x4x4",.5*48*48*rho)
print(" steel lb/ft2 per in", 490/12, " 3/4x3x20 ft x2 lb", 2*0.75*36*240*rho)
print("cast iron 14x12x18 in", 14*12*18/1728*640, " SG7.2 plate 1/2x2x6 ft", .5*24*72*7.2*62.4/1728, " 5 in3", 5*7.2*62.4/1728)
print("WE4 HB300 UTS ksi", 0.5*300, "MPa",3.45*300)
# polymer
fr=[(10000,0.05,0.10),(20000,0.15,0.20),(30000,0.25,0.30),(40000,0.25,0.25),(50000,0.20,0.10),(60000,0.10,0.05)]
Mn=sum(M*x for M,x,w in fr); Mw=sum(M*w for M,x,w in fr)
print("sum x",sum(x for _,x,_ in fr),"sum w",sum(w for *_,w in fr),"Mn",Mn,"Mw",Mw,"PDI",Mw/Mn)
m_PVC=2*12.011+3*1.008+35.45
print("PVC mer",m_PVC,"DP at Mn",Mn/m_PVC)
m_PE=2*12.011+4*1.008
print("PE mer",m_PE, "DP for M=250000",250000/m_PE)
rc,ra,rs=1.000,0.870,0.965
print("WE6 cryst %",100*rc*(rs-ra)/(rs*(rc-ra)))
rs2=0.940
print(" cryst for .940", 100*rc*(rs2-ra)/(rs2*(rc-ra)))
# composites
Ef,Em,Vf=69.0,3.4,0.30
Vm=1-Vf
up=Em*Vm+Ef*Vf; lo=1/(Vm/Em+Vf/Ef)
print("WE7 upper",up,"lower",lo,"Ff/Fm",Ef*Vf/(Em*Vm),"Ff/Fc",Ef*Vf/(Em*Vm+Ef*Vf))
sf,sm=3.5,0.06  # GPa fibre strength; matrix stress at fibre fracture strain
print(" density", 2.5*Vf+1.2*Vm)
print(" lc", 2000*0.010/(2*20),"mm")
print(" K0.2 Ecd", 0.2*Ef*Vf+Em*Vm)
print(" Vf40 up/lo", Em*.6+Ef*.4, 1/(.6/Em+.4/Ef))
# electrochem
F=96485
E0=0.340-(-0.763)
def nern(cz,cc): return E0-(0.05916/2)*math.log10(cz/cc)
print("WE8 E0",E0," E(Zn 0.1 / Cu 0.001)",nern(0.1,0.001)," E(1,1)",nern(1,1), "Fe/Cd E0",-0.403-(-0.440))
print(" dG kJ/mol",-2*F*E0/1000)
# corrosion rate
W=2500; rho=7.87; A=100; t=1000
cpr=87.6*W/(rho*A*t); mpy=534*W/(rho*(A/6.4516)*t)
print("WE9 CPR mm/yr",cpr,"mpy",mpy,"check",cpr/0.0254)
# Faraday current
print(" Fe oxid current density: rate 1 mm/yr ->? A/m2:", )
rate_mm_yr=0.278; dens=7.87e3; M=55.85e-3; n=2
mass_flux=rate_mm_yr*1e-3*dens/(365*24*3600) # kg/m2/s
print("  i A/m2",mass_flux/M*n*F)
# anode
m=10000; M=65.38; n=2
Q=m/M*n*F
print("WE10 Q",Q," t yr @0.2A, 100%",Q/0.2/(3.1536e7)," 90%",0.9*Q/0.2/3.1536e7)
# PBR
def pbr(Mox,rm,n,Mm,rox): return Mox*rm/(n*Mm*rox)
print("WE11 Al",pbr(101.96,2.70,2,26.98,3.97),"Mg",pbr(40.30,1.74,1,24.31,3.58),"Cr",pbr(151.99,7.19,2,52.00,5.22))
# area effect
print("WE12 area ratio 10:1 -> relative anode current density",10,"; 1:10 ->",0.1)
# glass transition etc none; hardenability none
# stress hardness etc
print("Cu-Zn alloy density rule of mixtures 70Cu30Zn wt: ",1/(0.7/8.96+0.3/7.13))
print("Brass 30Zn wt->at% ", (30/65.38)/(30/65.38+70/63.55)*100)
print("---- polymer corrected")
M=[10000,20000,30000,40000,50000,60000]; x=[.05,.15,.25,.25,.20,.10]
Mn=sum(a*b for a,b in zip(x,M)); w=[a*b/Mn for a,b in zip(x,M)]
Mw=sum(a*b for a,b in zip(w,M))
print("Mn",Mn,"w",[round(v,4) for v in w],"sum",sum(w),"Mw",Mw,"PDI",Mw/Mn, "DPn PVC",Mn/62.496,"DPw",Mw/62.496)
