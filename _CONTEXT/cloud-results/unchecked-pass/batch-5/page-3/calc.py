import math, itertools
# 973: rectangular wire spring deflection variants
G=12e6
for tonlb in (2000,2240):
    F=5*tonlb
    for (b,h) in ((0.5,1.5),(1.5,0.5)):
        for Dm_name,Dm in (('OD-radial0.5',3-0.5),('OD-radial1.5',3-1.5)):
            N=6
            # Spotts/Faires approx: d = 2.45 F D^3 N (b^2+h^2)/(G b^3 h^3)
            d1=2.45*F*Dm**3*N*(b*b+h*h)/(G*b**3*h**3)
            # exact-ish torsion of rect bar: beta
            r=max(b,h)/min(b,h)
            beta=1/3*(1-0.63/r*(1-1/(12*r**4)))  # J = beta*h*b^3 (b short)
            bs,hl=min(b,h),max(b,h)
            J=beta*hl*bs**3
            T=F*Dm/2
            L=math.pi*Dm*N
            ang=T*L/(G*J)
            d2=ang*Dm/2
            print(tonlb,b,h,Dm_name,'approx %.3f'%d1,'torsion %.3f'%d2)
# 1086: power for 38.1 mm shaft: back-solve rpm for 28.5 kW at tau? 
# Practice 4 : band brake
p=5.5e6; t=0.003; w=0.102; f=0.22; th=math.radians(300); r=0.305
T1=p*t*w; T2=T1/math.exp(f*th); print('P4 T1 %.0f T2 %.0f torque %.1f N-m'%(T1,T2,(T1-T2)*r))
T1=p*w*0.61/2; T2=T1/math.exp(f*th); print('P4 alt pbD/2 T1 %.0f T2 %.0f torque %.1f kN-m'%(T1,T2,(T1-T2)*r/1000))
