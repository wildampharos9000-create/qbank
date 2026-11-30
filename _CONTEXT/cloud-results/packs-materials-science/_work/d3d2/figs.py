import math, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle
from scipy.special import erf
OUT="/home/user/qbank/_CONTEXT/cloud-results/packs-materials-science/Materials Science and Engineering/Images/"
plt.rcParams.update({"font.size":10,"axes.titlesize":10})
R=8.314; kB=8.617e-5
def save(fig,name):
    fig.savefig(OUT+name,dpi=150,bbox_inches="tight",facecolor="white"); plt.close(fig)
def arrow(ax,p,q,c="k",lw=1.5,style="-|>",ls="-"):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle=style,mutation_scale=12,color=c,lw=lw,linestyle=ls))

# 01 point defects
fig,ax=plt.subplots(figsize=(6.4,4.6))
n=9;m=7
pos={}
for i in range(n):
    for j in range(m):
        pos[(i,j)]=np.array([i,j],float)
vac=(2,5); sub=(6,5); intr_site=np.array([4.5,1.5]); selfint=np.array([2.5,2.5]); 
# displace neighbours of vacancy (toward vacancy) and substitutional (away), interstitials (away)
def push(p,c,amp,rad=1.6):
    d=p-c; r=np.linalg.norm(d)
    if 0<r<rad: return p+amp*d/r*(rad-r)/rad
    return p
for key in pos:
    if key==vac or key==sub: continue
    p=pos[key].copy()
    p=push(p,np.array(vac,float),-0.12)
    p=push(p,np.array(sub,float),0.10)
    p=push(p,intr_site,0.22,1.5)
    p=push(p,selfint,0.30,1.7)
    ax.add_patch(Circle(p,0.32,fc="#9ecae1",ec="#3b6a8f",lw=1))
ax.add_patch(Circle(np.array(vac,float),0.32,fc="none",ec="k",lw=1.2,ls="--"))
ax.add_patch(Circle(pos[sub],0.40,fc="#fdae6b",ec="#a63603",lw=1))
ax.add_patch(Circle(intr_site,0.17,fc="#74c476",ec="#238b45",lw=1))
ax.add_patch(Circle(selfint,0.30,fc="#9ecae1",ec="#08306b",lw=2))
def lab(t,xy,xt):
    ax.annotate(t,xy=xy,xytext=xt,fontsize=9,arrowprops=dict(arrowstyle="-",lw=0.8),ha="center")
lab("vacancy",(2,5),(0.2,7.2)); lab("substitutional\n(larger atom)",(6,5),(7.6,7.35))
lab("interstitial\nimpurity",(4.5,1.5),(7.3,-1.1)); lab("self-interstitial",(2.5,2.5),(0.2,-1.0))
ax.set_xlim(-1,9.2);ax.set_ylim(-1.7,8.3);ax.set_aspect("equal");ax.axis("off")
save(fig,"4.2-01-point-defects.png")

# 02 vacancy concentration Cu
T=np.linspace(300,1356,300); f=np.exp(-0.90/(kB*T))
fig,(a1,a2)=plt.subplots(1,2,figsize=(9,3.6))
a1.semilogy(T,f,"b"); a1.axvline(1356,ls=":",c="gray"); a1.text(1340,2e-14,"melting\n1356 K",ha="right",fontsize=8)
a1.plot([1273],[math.exp(-0.9/(kB*1273))],"ro"); a1.annotate("1000 C: 2.7e-4",(1273,2.7e-4),(640,3e-6),arrowprops=dict(arrowstyle="->"),fontsize=8)
a1.set_xlabel("T (K)");a1.set_ylabel("N_v / N");a1.set_title("(a) Fraction of vacant sites, Cu, Q_v = 0.90 eV");a1.grid(alpha=.3,which="both")
a2.semilogy(1000/T,f,"b"); a2.set_xlabel("1000 / T (1/K)");a2.set_ylabel("N_v / N");a2.set_title("(b) Arrhenius form: straight line, slope = -Q_v/k")
a2.grid(alpha=.3,which="both")
save(fig,"4.2-02-vacancy-concentration.png")

# 12 interstitial hole sizes
R_g=0.3646*math.sqrt(2)/4; R_a=0.1241
vals=[("FCC octahedral\n(gamma-Fe)",0.414*R_g),("FCC tetrahedral\n(gamma-Fe)",0.225*R_g),("BCC octahedral\n(alpha-Fe)",0.155*R_a),("BCC tetrahedral\n(alpha-Fe)",0.291*R_a)]
fig,ax=plt.subplots(figsize=(6.6,3.8))
b=ax.bar([v[0] for v in vals],[v[1] for v in vals],color=["#6baed6","#bdd7e7","#fd8d3c","#fdd0a2"],ec="k")
ax.axhline(0.071,c="r",ls="--");ax.text(3.45,0.0735,"carbon radius 0.071 nm",color="r",ha="right",fontsize=9)
for r,v in zip(b,vals): ax.text(r.get_x()+r.get_width()/2,v[1]+0.0012,f"{v[1]:.3f}",ha="center",fontsize=9)
ax.set_ylabel("hole radius (nm)");ax.set_ylim(0,0.085);ax.tick_params(axis="x",labelsize=8)
ax.set_title("Largest sphere that fits in each interstitial site of iron")
save(fig,"4.2-12-interstitial-holes.png")

# 03 edge dislocation via displacement field
nu=0.3; bb=-1.0
def u(x,y,th):
    r2=x*x+y*y
    ux=bb/(2*math.pi)*(th+x*y/(2*(1-nu)*r2))
    uy=-bb/(2*math.pi)*((1-2*nu)/(4*(1-nu))*math.log(r2)+(x*x-y*y)/(4*(1-nu)*r2))
    return ux,uy
fig,ax=plt.subplots(figsize=(6.2,6.0))
N=6
pts=[]
for i in range(-N,N+1):
    for j in range(-N,N+1):
        x,y=i+0.5,j+0.5
        th=math.atan2(y,x)
        ux,uy=u(x,y,th); pts.append((x+ux,y+uy))
for (px,py) in pts: ax.add_patch(Circle((px,py),0.17,fc="#9ecae1",ec="#3b6a8f",lw=0.8))
# Burgers circuit: unwrapped angle
corners=[(3.5,-3.5),(3.5,3.5),(-3.5,3.5),(-3.5,-3.5),(3.5,-3.5)]
path=[];th0=math.atan2(-3.5,3.5);prev=th0;thc=th0
steps=[]
for a,b2 in zip(corners[:-1],corners[1:]):
    for s in np.linspace(0,1,8):
        steps.append(((a[0]+(b2[0]-a[0])*s),(a[1]+(b2[1]-a[1])*s)))
unw=[];ang=None
for (x,y) in steps:
    t=math.atan2(y,x)
    if ang is not None:
        while t-ang>math.pi: t-=2*math.pi
        while t-ang<-math.pi: t+=2*math.pi
    ang=t; unw.append(t)
# make first angle start at -pi/4, ensure increasing through 2pi: CCW
P=[]
for (x,y),t in zip(steps,unw):
    ux,uy=u(x,y,t); P.append((x+ux,y+uy))
P=np.array(P)
ax.plot(P[:,0],P[:,1],"r-",lw=1.8,zorder=5)
arrow(ax,(P[-1,0],P[-1,1]-0.0),(P[0,0],P[0,1]),c="darkgreen",lw=2.2)
ax.text((P[0,0]+P[-1,0])/2,P[0,1]-0.55,"b (closure gap)",color="darkgreen",ha="center",fontsize=10)
ax.text(0,0.0,r"$\perp$",fontsize=22,ha="center",va="center",color="k",zorder=6)
ax.text(0.0,6.1,"extra half-plane above the core",ha="center",fontsize=9)
ax.text(0,-6.3,"Burgers circuit (red): 7 steps on each side, closure gap = b",ha="center",fontsize=9)
ax.set_xlim(-7,7);ax.set_ylim(-7,6.8);ax.set_aspect("equal");ax.axis("off")
save(fig,"4.2-03-edge-dislocation.png")

# 04 dislocation line, top view of slip plane
fig,ax=plt.subplots(figsize=(6.6,4.8))
ax.add_patch(Polygon([[0,0],[10,0],[10,7],[0,7]],closed=True,fc="white",ec="k"))
th=np.linspace(0,math.pi/2,60); Rr=5
xs=Rr*np.cos(th); ys=Rr*np.sin(th)
ax.add_patch(Polygon(np.column_stack([np.r_[0,xs],np.r_[0,ys]]),closed=True,fc="#fdd0a2",ec="none"))
ax.plot(xs,ys,"r-",lw=2.5)
ax.text(1.4,1.5,"slipped\nregion",ha="center",fontsize=10)
ax.text(7.5,4.5,"unslipped\nregion",ha="center",fontsize=10)
for y0 in (1.0,2.2,3.4):
    pass
arrow(ax,(0.3,-0.9),(2.6,-0.9),c="darkgreen",lw=2);ax.text(1.5,-1.5,"b (slip direction)",color="darkgreen",ha="center")
ax.annotate("edge dislocation\n(line perpendicular to b)",(Rr,0.0),(7.6,1.0),arrowprops=dict(arrowstyle="->"),fontsize=9,ha="center")
ax.annotate("screw dislocation\n(line parallel to b)",(0.0,Rr),(3.0,6.1),arrowprops=dict(arrowstyle="->"),fontsize=9,ha="center")
ax.annotate("mixed",(Rr*math.cos(0.6),Rr*math.sin(0.6)),(7.6,3.0),arrowprops=dict(arrowstyle="->"),fontsize=9,ha="center")
ax.text(5.0,7.4,"slip plane seen from above; dislocation line in red",ha="center",fontsize=9)
ax.set_xlim(-0.8,10.8);ax.set_ylim(-2.1,8.0);ax.set_aspect("equal");ax.axis("off")
save(fig,"4.2-04-dislocation-line-mixed.png")

# 05 grain boundaries
def lattice(theta,xr=(-6,6),yr=(-6,6),a=1.0,b=1.0):
    pts=[]
    c,s=math.cos(theta),math.sin(theta)
    for i in range(-14,15):
        for j in range(-14,15):
            x,y=i*a,j*b
            X,Y=c*x-s*y,s*x+c*y
            if xr[0]<=X<=xr[1] and yr[0]<=Y<=yr[1]: pts.append((X,Y))
    return np.array(pts)
def merge(Lp,Rp,minD=0.55):
    keep=[p for p in Rp if np.min(np.linalg.norm(Lp-p,axis=1))>minD]
    return np.array(keep)
fig,axs=plt.subplots(1,3,figsize=(11.5,4.3))
for ax,(ang,title) in zip(axs[:2],[(4,"(a) Low-angle boundary, 8 deg misorientation"),(20,"(b) High-angle boundary, 40 deg")]):
    th=math.radians(ang)
    Lp=lattice(th/1.0,xr=(-6,0)); Rp=lattice(-th,xr=(0,6)); Rp=merge(Lp,Rp,0.62)
    for p in Lp: ax.add_patch(Circle(p,0.2,fc="#9ecae1",ec="#3b6a8f",lw=.7))
    for p in Rp: ax.add_patch(Circle(p,0.2,fc="#fdae6b",ec="#a63603",lw=.7))
    ax.axvline(0,c="r",ls="--",lw=1)
    ax.set_xlim(-6.2,6.2);ax.set_ylim(-6.2,6.2);ax.set_aspect("equal");ax.axis("off");ax.set_title(title)
# twin
ax=axs[2]
a,b=1.0,1.45; phi=math.radians(32)
lines_pts=[]
base=lattice(0,xr=(-7,7),yr=(-7,7),a=a,b=b)
# mirror across line through origin at angle phi
def mirror(p):
    c,s=math.cos(2*phi),math.sin(2*phi)
    return np.array([c*p[0]+s*p[1],s*p[0]-c*p[1]])
n_=np.array([-math.sin(phi),math.cos(phi)])
lo=[p for p in base if p@n_<=1e-9]
lo_all=lo
mir=[mirror(p) for p in lo_all]
lo=np.array(lo); mir=np.array(mir); mir=np.array([p for p in mir if p@n_>=-1e-9 and abs(p[0])<=6.2 and abs(p[1])<=6.2])
for p in lo:
    if abs(p[0])<=6.2 and abs(p[1])<=6.2: ax.add_patch(Circle(p,0.2,fc="#9ecae1",ec="#3b6a8f",lw=.7))
for p in mir: ax.add_patch(Circle(p,0.2,fc="#fdae6b",ec="#a63603",lw=.7))
d=np.array([math.cos(phi),math.sin(phi)])
ax.plot([-7*d[0],7*d[0]],[-7*d[1],7*d[1]],"r--",lw=1)
ax.text(5.0,-5.6,"twin boundary:\nmirror plane",color="r",ha="right",fontsize=9)
ax.set_xlim(-6.2,6.2);ax.set_ylim(-6.2,6.2);ax.set_aspect("equal");ax.axis("off");ax.set_title("(c) Twin boundary: lattice mirrored")
save(fig,"4.2-05-grain-and-twin-boundaries.png")

# 06 ASTM grain size
n=np.arange(1,13); N100=2.0**(n-1); permm2=N100*10000/645.16; dmm=1/np.sqrt(permm2)
fig,a1=plt.subplots(figsize=(6.4,4.2))
a1.semilogy(n,N100,"bo-"); a1.set_xlabel("ASTM grain size number n");a1.set_ylabel("grains per in$^2$ at 100x  (N = 2$^{n-1}$)",color="b")
a1.grid(alpha=.3,which="both")
a2=a1.twinx(); a2.semilogy(n,dmm*1000,"rs--"); a2.set_ylabel("mean grain diameter, micrometres (approx.)",color="r")
a1.set_title("Larger n means finer grain")
save(fig,"4.2-06-astm-grain-size.png")

# 07 diffusion mechanisms
fig,axs=plt.subplots(1,2,figsize=(10,4.2))
for ax in axs: ax.set_aspect("equal");ax.axis("off");ax.set_xlim(-0.8,6.8);ax.set_ylim(-1.0,5.5)
ax=axs[0]
for i in range(6):
    for j in range(5):
        if (i,j)==(3,2): ax.add_patch(Circle((i,j),0.33,fc="none",ec="k",ls="--"));continue
        c="#fdae6b" if (i,j)==(2,2) else "#9ecae1"
        ax.add_patch(Circle((i,j),0.33,fc=c,ec="#3b6a8f"))
arrow(ax,(2.0,2.55),(2.95,2.55),c="r",lw=2);arrow(ax,(3.1,1.55),(2.15,1.55),c="b",lw=2,ls="--")
ax.text(2.5,4.95,"atom jumps into vacancy (red)",ha="center",fontsize=9,color="r");ax.text(2.5,-0.75,"vacancy moves the other way (blue)",ha="center",fontsize=9,color="b")
ax.set_title("(a) Vacancy diffusion (substitutional atoms)")
ax=axs[1]
for i in range(6):
    for j in range(5):
        ax.add_patch(Circle((i,j),0.33,fc="#9ecae1",ec="#3b6a8f"))
ax.add_patch(Circle((2.5,2.5),0.14,fc="#74c476",ec="#238b45"));ax.add_patch(Circle((3.5,2.5),0.14,fc="none",ec="#238b45",ls="--"))
arrow(ax,(2.65,2.5),(3.35,2.5),c="r",lw=2)
ax.text(2.5,4.95,"small atom jumps between host atoms",ha="center",fontsize=9,color="r")
ax.set_title("(b) Interstitial diffusion (C, N, H, O)")
save(fig,"4.2-07-diffusion-mechanisms.png")

# 08 steady-state
D=6.2e-7*math.exp(-80e3/(R*773)); C1,C2,L=1.2,0.8,5.0
fig,ax=plt.subplots(figsize=(6.4,3.8))
ax.add_patch(Rectangle((0,0),L,1.4,fc="#e0e0e0",ec="none",zorder=0))
ax.plot([0,L],[C1,C2],"b-",lw=2.5)
ax.plot([-1.5,0],[C1,C1],"b:");ax.plot([L,L+1.5],[C2,C2],"b:")
ax.set_xlim(-1.5,L+1.5);ax.set_ylim(0,1.4);ax.set_xlabel("distance x (mm)");ax.set_ylabel("C (kg/m$^3$)")
ax.text(L/2,1.28,"alpha-iron wall, 5 mm",ha="center",fontsize=9)
ax.text(2.5,0.75,r"$J=-D\,\Delta C/\Delta x$"+f"\n= {D*(C1-C2)/0.005:.2e} kg/(m$^2$ s)",ha="center",fontsize=10)
arrow(ax,(1.0,0.35),(4.0,0.35),c="r",lw=2);ax.text(2.5,0.17,"flux J (down the gradient)",ha="center",color="r",fontsize=9)
ax.set_title("Steady state: linear profile, constant flux")
save(fig,"4.2-08-steady-state-profile.png")

# 09 erf profiles
D0=2.3e-5;Q=148e3;Dc=D0*math.exp(-Q/(R*1223.15))
x=np.linspace(0,2.0e-3,400);Cs,C0=1.2,0.25
fig,ax=plt.subplots(figsize=(6.6,4.2))
for t_h,c in [(2,"#9ecae1"),(5,"#6baed6"),(10.26,"#08519c"),(20,"#08306b")]:
    t=t_h*3600; C=Cs-(Cs-C0)*erf(x/(2*math.sqrt(Dc*t)))
    ax.plot(x*1e3,C,color=c,lw=2 if t_h==10.26 else 1.3,label=f"{t_h:g} h")
ax.axhline(0.80,c="r",ls="--",lw=1);ax.axvline(0.5,c="r",ls="--",lw=1);ax.plot([0.5],[0.8],"ro")
ax.text(1.35,0.83,"0.80 wt% C at 0.5 mm after 10.3 h",color="r",fontsize=9)
ax.axhline(Cs,c="gray",ls=":");ax.axhline(C0,c="gray",ls=":");ax.text(1.9,Cs+0.02,"C$_s$ = 1.20",ha="right",fontsize=8);ax.text(1.9,C0+0.02,"C$_0$ = 0.25",ha="right",fontsize=8)
ax.set_ylim(0.2,1.3);ax.set_xlabel("depth x (mm)");ax.set_ylabel("carbon (wt%)");ax.legend(title="time at 950 C");ax.set_title("Carburizing profiles, Fick's second law (erf solution)");ax.grid(alpha=.3)
save(fig,"4.2-09-carburizing-profiles.png")

# 10 Arrhenius plot
sysd={"C in alpha-Fe":(6.2e-7,80e3,500,1183,"#2171b5"),"C in gamma-Fe":(2.3e-5,148e3,1183,1673,"#6baed6"),
 "Fe in alpha-Fe":(2.8e-4,251e3,500,1183,"#cb181d"),"Fe in gamma-Fe":(5.0e-5,284e3,1183,1673,"#fb6a4a"),
 "Zn in Cu":(2.4e-5,189e3,600,1350,"#238b45"),"Cu in Cu":(7.8e-5,211e3,600,1350,"#74c476"),
 "Al in Al":(2.3e-4,144e3,500,930,"#6a51a3"),"Cu in Al":(6.5e-5,136e3,500,930,"#9e9ac8")}
fig,ax=plt.subplots(figsize=(7.2,5))
for nm,(d0,q,t1,t2,c) in sysd.items():
    T=np.linspace(t1,t2,80); ax.semilogy(1000/T,d0*np.exp(-q/(R*T)),color=c,lw=2,label=nm)
ax.set_xlabel("1000 / T (1/K)");ax.set_ylabel("D (m$^2$/s)");ax.grid(alpha=.3,which="both");ax.legend(fontsize=8,ncol=2)
sec=ax.secondary_xaxis("top",functions=(lambda x:1000/np.maximum(x,1e-3)-273.15,lambda t:1000/(t+273.15)))
ax.set_ylim(1e-30,1e-8)
sec.set_xticks([1400,1000,800,600,400]);sec.set_xlabel("temperature (C)")
ax.set_title("Arrhenius plot: steeper slope means larger Q$_d$",pad=38)
save(fig,"4.2-10-arrhenius-diffusivity.png")

# 11 microscopy ranges
fig,ax=plt.subplots(figsize=(7.8,3.9))
rows=[("Human eye",1e-4,1e-4),("Optical microscope",2e-7,2e-7),("SEM",3e-9,3e-9),("TEM (high resolution)",1.5e-10,1.5e-10)]
res=[("Human eye",1e-4,"0.1 mm"),("Optical microscope",2e-7,"about 0.2 um"),("SEM (typical)",3e-9,"about 3 nm"),("TEM, high resolution",1.5e-10,"about 0.15 nm")]
ax.set_xscale("log");ax.set_xlim(1e-11,1e-2);ax.set_ylim(-0.7,len(res)-0.3)
for i,(nm,r,tx) in enumerate(res):
    ax.barh(i,1e-2-r,left=r,color="#c6dbef",ec="#2171b5");ax.text(r*2.2,i,"resolves "+tx,va="center",fontsize=9)
ax.set_yticks(range(len(res)));ax.set_yticklabels([r[0] for r in res])
for nm,s,y in [("atom\n0.25 nm",2.5e-10,3.45),("dislocation\ncore 1-2 nm",3.5e-9,4.15),("precipitate\n10-100 nm",3e-8,3.45),("grain\n10-100 um",3e-5,3.45)]:
    ax.axvline(s,c="r",lw=0.8,ls=":");ax.text(s,y,nm,color="r",ha="center",fontsize=8,va="bottom")
ax.set_xlabel("feature size (m)");ax.set_title("Smallest feature resolved and typical microstructure features",pad=45)
save(fig,"4.2-11-microscopy-resolution.png")
print("ok")

# 13 case hardening temperature windows
fig,ax=plt.subplots(figsize=(7.6,3.9))
rows=[("Carburizing (gas, pack, liquid)",899,954,"#08519c"),("Carbonitriding",700,900,"#6baed6"),("Cyaniding (cyanide salt bath)",760,870,"#74c476"),("Nitriding (ammonia)",500,550,"#fd8d3c")]
for i,(nm,a,b,c) in enumerate(rows):
    ax.barh(i,b-a,left=a,color=c,ec="k",height=0.55);ax.text(b+8,i,f"{a} to {b} C",va="center",fontsize=9)
ax.axvline(727,c="r",ls="--");ax.text(735,-0.55,"A1 = 727 C (eutectoid)",color="r",fontsize=8)
ax.set_yticks(range(len(rows)));ax.set_yticklabels([r[0] for r in rows]);ax.set_ylim(3.6,-0.8)
ax.set_xlim(400,1150);ax.set_xlabel("treatment temperature (C)");ax.set_title("Case-hardening temperature windows (typical)")
save(fig,"4.2-13-case-hardening-temperatures.png")

# 14 defect classes
fig,axs=plt.subplots(1,4,figsize=(11,3.0))
titles=["Point (0-D)\nvacancy, impurity","Line (1-D)\ndislocation","Planar (2-D)\ngrain boundary, surface","Bulk (3-D)\npore, crack, inclusion"]
for ax,tt in zip(axs,titles):
    ax.set_xlim(0,4);ax.set_ylim(0,4);ax.set_aspect("equal");ax.axis("off");ax.set_title(tt,fontsize=9)
    ax.add_patch(Rectangle((0.2,0.2),3.6,3.6,fc="#deebf7",ec="#3b6a8f"))
axs[0].plot([2],[2],"o",c="k",ms=9)
axs[1].plot([0.5,1.8,2.5,3.5],[0.8,2.1,2.6,3.5],"r-",lw=2.5)
axs[2].plot([0.2,1.4,2.2,3.8],[2.0,2.4,1.6,2.0],"r-",lw=2.5)
axs[3].add_patch(Circle((2,2),0.7,fc="white",ec="k",lw=1.5))
save(fig,"4.2-14-defect-classes.png")
