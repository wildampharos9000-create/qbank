from common import *
from scipy.spatial import Voronoi
# 15 Schmid
fig,axs=plt.subplots(1,2,figsize=(11,4.6),gridspec_kw={"width_ratios":[1,1.1]})
ax=axs[0]; ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Geometry of resolved shear stress",fontsize=10)
ax.add_patch(Rectangle((-1,-3.5),2,7,fc="#eef",ec="k"))
phi=np.radians(50)  # angle between axis and normal
# slip plane: line at angle (90-phi) from the axis; draw
ang=np.radians(90)-phi  # plane trace angle from vertical axis? plane normal at phi from axis => trace at phi from horizontal
tr=np.array([np.cos(phi),np.sin(phi)])  # trace direction (angle phi above horizontal)
ax.plot([-1,1],[-np.tan(phi),np.tan(phi)],"r",lw=2); 
n=np.array([-np.sin(phi),np.cos(phi)])
arrow(ax,(0,0),tuple(1.6*n),c="g"); ax.text(*(1.7*n+np.array([-0.3,0.05])),"normal $\\mathbf{n}$",color="g",fontsize=9)
d=tr*np.array([1,1]); 
arrow(ax,(0,0),(1.0*np.cos(phi),1.0*np.sin(phi)),c="b"); ax.text(1.05,1.0,"slip direction $\\mathbf{d}$",color="b",fontsize=9)
arrow(ax,(0,3.6),(0,4.5),c="k",lw=2); arrow(ax,(0,-3.6),(0,-4.5),c="k",lw=2); ax.text(0.2,4.2,"$F$"); ax.text(0.2,-4.4,"$F$")
ax.add_patch(Arc((0,0),2.0,2.0,theta1=90,theta2=90+np.degrees(phi),color="g")); ax.text(-0.9,1.0,"$\\phi$",color="g")
ax.text(1.2,-2.2,"in-plane case drawn:\n$\\lambda=90^\\circ-\\phi$;\nin general $\\lambda$ and $\\phi$ are\nindependent (3-D)",fontsize=8)
ax.set_xlim(-2.5,3.5); ax.set_ylim(-5,5)
ax=axs[1]
ph=np.radians(np.linspace(0.01,89.99,300)); P,L=np.meshgrid(ph,ph)
M=np.cos(P)*np.cos(L); M=np.where(np.degrees(P)+np.degrees(L)>=90,M,np.nan)
cs=ax.contourf(np.degrees(P),np.degrees(L),M,levels=np.linspace(0,0.5,11),cmap="viridis"); plt.colorbar(cs,ax=ax,label="Schmid factor $\\cos\\phi\\cos\\lambda$")
ax.plot([45],[45],"r*",ms=14); ax.annotate("maximum 0.5\n($\\phi=\\lambda=45^\\circ$)",(45,45),(8,25),color="k",arrowprops=dict(arrowstyle="->",color="k"),fontsize=9); ax.text(5,5,"gray: $\\phi+\\lambda<90^\\circ$\nis geometrically impossible",fontsize=7,color="k")
ax.plot(np.linspace(0,90,50),90-np.linspace(0,90,50),"w--",lw=1); ax.text(10,70,"$\\phi+\\lambda=90^\\circ$",color="w",rotation=-45,fontsize=8)
ax.set_facecolor("#cccccc"); ax.set_xlabel("$\\phi$, axis to plane normal (deg)"); ax.set_ylabel("$\\lambda$, axis to slip direction (deg)"); ax.set_title("Schmid factor map",fontsize=10)
save(fig,"4.3-15-schmid-geometry.png")

# 16 slip vs twin
fig,axs=plt.subplots(1,3,figsize=(12,3.8))
for ax in axs: ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.5,9); ax.set_ylim(-1,8)
ax=axs[0]; ax.set_title("(a) before",fontsize=10)
for j in range(7):
    for i in range(8): ax.add_patch(Circle((i,j),0.26,fc="#9bc",ec="k",lw=.5))
ax=axs[1]; ax.set_title("(b) slip: blocks shift by whole\nlattice vectors, steps on surface",fontsize=10)
for j in range(7):
    sh=1 if j>=3 else 0
    for i in range(8): ax.add_patch(Circle((i+sh,j),0.26,fc="#9bc" if j<3 else "#e9a",ec="k",lw=.5))
ax.plot([-1,9],[2.5,2.5],"r--",lw=.8)
ax=axs[2]; ax.set_title("(c) twin: every plane above the twin\nplane shifts a fraction, a mirror image forms",fontsize=10)
tp=3
for j in range(7):
    sh=0.0 if j<=tp else 0.4*(j-tp)
    for i in range(8): ax.add_patch(Circle((i+sh,j),0.26,fc="#9bc" if j<=tp else "#e9a",ec="k",lw=.5))
ax.plot([-1,9],[tp,tp],"r--",lw=.8); ax.text(-1.4,tp,"twin\nplane",color="r",fontsize=8,va="center")
save(fig,"4.3-16-slip-versus-twinning.png")

# 17 Hall-Petch
fig,ax=plt.subplots(figsize=(7,4.4))
s0,ky=70,0.74
x=np.linspace(0,350,100); ax.plot(x,s0+ky*x/1000*1000/1000*0+ky*x/ (1) /1000*1000/1000*1.0*0 + s0+ky*x/1.0/1.0*0 + ky*x/1.0, "b",lw=2) if False else None
dm=np.linspace(2e-6,1e-3,300); ax.plot(dm**-0.5,s0+ky*dm**-0.5,"b",lw=2)
for G in (4,6,8,10,12):
    area=(25.4/100)**2/2**(G-1); d=np.sqrt(area)*1e-3; v=d**-0.5; sy=s0+ky*v; ax.plot([v],[sy],"ro"); ax.annotate("G=%d  ($d$=%.1f $\\mu$m)"%(G,d*1e6),(v,sy),(v+8,sy-30),fontsize=8)
ax.set_xlabel("$d^{-1/2}$ (m$^{-1/2}$)"); ax.set_ylabel("yield strength $\\sigma_y$ (MPa)"); ax.set_xlim(0,750); ax.set_ylim(0,650)
ax.annotate("intercept $\\sigma_0$ = 70 MPa",(0,70),(60,35),arrowprops=dict(arrowstyle="->"),fontsize=9)
ax.text(300,120,"slope $k_y$ = 0.74 MPa$\\cdot$m$^{1/2}$",fontsize=9,rotation=17)
ax.set_title("Hall-Petch line for a low-carbon steel with the ASTM grain size numbers",fontsize=10)
save(fig,"4.3-17-hall-petch.png")

# 18 solid solution
fig,axs=plt.subplots(1,2,figsize=(11,4.2),gridspec_kw={"width_ratios":[1.15,1]})
ax=axs[0]; ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Strain fields of solute atoms",fontsize=10)
for i in range(9):
    for j in range(6):
        ax.add_patch(Circle((i,j),0.36,fc="#9bc",ec="k",lw=.5))
# replace some atoms: big substitutional at (2,3), small at (6,3), interstitial at (4.5,1.5)
ax.add_patch(Circle((2,3),0.46,fc="#d44",ec="k")); ax.add_patch(Circle((6,3),0.24,fc="#4a4",ec="k")); ax.add_patch(Circle((4.5,1.5),0.16,fc="k"))
ax.text(2,5.9,"larger substitutional:\ncompressive field",ha="center",fontsize=8,color="#d44",bbox=dict(fc="w",ec="none",pad=1)); ax.text(6,5.9,"smaller substitutional:\ntensile field",ha="center",fontsize=8,color="#4a4",bbox=dict(fc="w",ec="none",pad=1)); ax.text(4.5,-1.2,"interstitial (C, N): strong local strain",ha="center",fontsize=8)
ax.set_xlim(-1,9.5); ax.set_ylim(-1.8,6.4)
ax=axs[1]
c=np.linspace(0,40,50)
ax.plot(c,1.45+0.03*c*0+0.0*c+ 0.65*(c/40)**0.8,"c",lw=2,label="tensile strength") if False else None
ax.plot(c,1+1.1*(c/40)**0.7,"b",lw=2,label="yield strength"); ax.plot(c,1.5+0.9*(c/40)**0.7,"c",lw=2,label="tensile strength")
ax.plot(c,1.8-1.0*(c/40)**0.7,"r--",lw=2,label="ductility"); ax.plot(c,2.2-1.5*(c/40)**0.7,"g:",lw=2,label="electrical conductivity")
ax.set_xlabel("solute content (wt %), schematic"); ax.set_ylabel("relative value"); ax.set_yticks([]); ax.legend(frameon=False,fontsize=9,loc="upper center",ncol=2,bbox_to_anchor=(0.5,1.0)); ax.set_ylim(0.2,3.4)
ax.set_title("Trend with solute content (shape illustrative)",fontsize=10)
save(fig,"4.3-18-solid-solution-strengthening.png")

# 19 strain hardening
fig,axs=plt.subplots(1,2,figsize=(11,4.3))
ax=axs[0]
K,n=700,0.5; E=110e3
# annealed curve elastic-plastic
def sig(eps): return K*np.maximum(eps,1e-9)**n
ey=0.0045; sy0=105
e=np.linspace(0.0,0.5,300); s_=np.where(e<0.0009,E*e,np.minimum(K*np.maximum(e,1e-9)**n,1e9)); 
s_=np.minimum(s_,K*np.maximum(e,1e-12)**n); 
ax.plot(e*100,s_,"b",lw=2,label="annealed")
e1=0.223; s1=K*e1**n; el=s1/E
ax.plot([e1*100,(e1-el)*100],[s1,0],"r",lw=1.5); ax.plot([(e1-el)*100,e1*100],[0,s1],"r--",lw=1)
ax.annotate("unload\\nparallel to elastic line",((e1-el/2)*100,s1/2),(30,120),fontsize=8,arrowprops=dict(arrowstyle="->")) if False else ax.text(23,200,"unload along a line parallel\nto the elastic line, reload\nto yield at 331 MPa",fontsize=8)
ax.plot([e1*100],[s1],"ko"); ax.text(e1*100-19,s1+60,"20 % cold work\n$\\sigma_y$ raised to 331 MPa",fontsize=8)
ax.axhline(105,color="gray",ls=":"); ax.text(1,125,"original yield, about 105 MPa",fontsize=8,color="gray")
ax.set_xlim(0,40); ax.set_ylim(0,550); ax.set_xlabel("true strain (percent)"); ax.set_ylabel("true stress (MPa)"); ax.set_title("(a) Reloading yields at the stress reached before unloading",fontsize=10)
ax=axs[1]
cw=np.linspace(0.5,60,100); eT=np.log(1/(1-cw/100)); ax.plot(cw,K*eT**n,"b",lw=2,label="yield strength, $\\sigma_y=K\\varepsilon_T^{\\,n}$ with $\\varepsilon_T=\\ln\\frac{1}{1-CW}$")
for c0 in (10,20,30,40,50): ax.plot([c0],[K*np.log(1/(1-c0/100))**n],"ro")
ax.plot([27.86],[400],"gs",ms=8); ax.annotate("400 MPa needs\n27.9 % CW",(27.86,400),(36,300),arrowprops=dict(arrowstyle="->"),fontsize=9)
ax.set_xlabel("cold work, CW (percent)"); ax.set_ylabel("yield strength (MPa)"); ax.set_xlim(0,60); ax.set_ylim(0,700)
ax.text(2,640,"ductility falls as the strength rises",fontsize=9,color="r"); ax.legend(frameon=False,fontsize=8,loc="lower right")
ax.set_title("(b) Model for 70-30 brass ($K$ = 700 MPa, $n$ = 0.5)",fontsize=10)
save(fig,"4.3-19-strain-hardening.png")

# 20 recovery recrystallization grain growth
fig=plt.figure(figsize=(12,6.2))
gs=fig.add_gridspec(2,4,height_ratios=[1.25,1],hspace=0.5)
ax=fig.add_subplot(gs[0,:])
T=np.linspace(0,1,300)
ts=np.where(T<0.35,1-0.1*T/0.35, np.where(T<0.55,0.9-0.55*((T-0.35)/0.2)**1.2,0.35-0.1*(T-0.55)/0.45)); 
ax.plot(T,ts,"b",lw=2,label="tensile strength, hardness")
du=np.where(T<0.35,0.15+0.0*T,np.where(T<0.55,0.15+0.7*((T-0.35)/0.2)**1.2,0.85+0.1*(T-0.55)/0.45))
ax.plot(T,du,"r--",lw=2,label="ductility")
for xv in (0.35,0.55): ax.axvline(xv,color="gray",ls=":")
ax.text(0.17,0.97,"recovery",ha="center",fontsize=10); ax.text(0.45,0.97,"recrystallization",ha="center",fontsize=10); ax.text(0.78,0.97,"grain growth",ha="center",fontsize=10)
ax.text(0.17,0.28,"dislocation density\nfalls slightly; residual\nstress relieved",ha="center",fontsize=8); ax.text(0.45,0.0,"new strain-free\ngrains replace the\ndeformed ones",ha="center",fontsize=8); ax.text(0.78,0.45,"average grain\nsize increases",ha="center",fontsize=8)
ax.set_xlabel("annealing temperature, increasing to the right"); ax.set_ylabel("property (relative)"); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(-0.05,1.1)
ax.legend(frameon=False,loc="upper right",bbox_to_anchor=(1.0,0.88),fontsize=9); ax.set_title("Effect of annealing temperature on a cold-worked metal (constant time, schematic)",fontsize=10)
rng=np.random.default_rng(3)
def grains(ax,n,stretch,title,seed):
    rng=np.random.default_rng(seed)
    pts=rng.random((n,2)); pts[:,0]*=1.0
    P=pts*np.array([1.0/stretch,1.0])*1.0
    P=pts.copy(); P[:,0]*=stretch if stretch<1 else 1; 
    pts2=np.vstack([pts+[dx,dy] for dx in (-1,0,1) for dy in (-1,0,1)])
    pts2[:,0]*=1.0
    v=Voronoi(pts2*np.array([stretch,1.0]) )
    for r in v.regions:
        if -1 in r or len(r)==0: continue
        poly=v.vertices[r]
        if (poly[:,0]<-0.3*stretch).all() or (poly[:,0]>1.3*stretch).all(): continue
        ax.add_patch(Polygon(poly,fc="none",ec="k",lw=0.7))
    ax.set_xlim(0,stretch); ax.set_ylim(0,1); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title,fontsize=9)
ax1=fig.add_subplot(gs[1,0]); grains(ax1,90,0.55,"cold worked: elongated,\ndistorted grains",1)
ax2=fig.add_subplot(gs[1,1]); grains(ax2,90,1.0,"after recovery: same grains,\nfewer dislocations",2)
ax3=fig.add_subplot(gs[1,2]); grains(ax3,70,1.0,"recrystallized: new small\nequiaxed grains",4)
ax4=fig.add_subplot(gs[1,3]); grains(ax4,12,1.0,"grain growth: coarse grains",5)
save(fig,"4.3-20-recovery-recrystallization-grain-growth.png")

# 21 grain growth
fig,ax=plt.subplots(figsize=(7,4.4))
t=np.linspace(0,300,300); K1=6e-5; K2=K1*2.6386
d0=0.010
ax.plot(t,np.sqrt(d0**2+K1*t),"b",lw=2,label="873 K (600 C), $K$ = 6.0e-5 mm$^2$/min")
ax.plot(t,np.sqrt(d0**2+K2*t),"r",lw=2,label="923 K (650 C), $K$ = 1.58e-4 mm$^2$/min")
ax.plot([40],[0.05],"bo"); ax.plot([165],[0.10],"bs"); ax.annotate("0.100 mm at 165 min",(165,0.10),(170,0.065),arrowprops=dict(arrowstyle="->"),fontsize=9)
ax.axhline(0.10,color="gray",ls=":"); ax.set_xlabel("annealing time $t$ (min)"); ax.set_ylabel("mean grain diameter $d$ (mm)"); ax.legend(frameon=False,fontsize=9,loc="lower right")
ax.set_title("Grain growth, $d^2-d_0^2=Kt$, $d_0$ = 0.010 mm (Worked Example 14)",fontsize=10)
save(fig,"4.3-21-grain-growth.png")
