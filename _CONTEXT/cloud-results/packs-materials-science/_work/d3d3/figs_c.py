from common import *
# 08 fracture-limited stress vs crack length
a=np.logspace(-4,-1.3,300)  # m
fig,ax=plt.subplots(figsize=(7,4.4))
for K,sy,c,l in ((50,1640,"b","4340 steel, tempered 260 C ($K_{Ic}$=50, $\\sigma_y$=1640)"),(24,495,"g","7075-T651 Al ($K_{Ic}$=24, $\\sigma_y$=495)")):
    s=K/np.sqrt(np.pi*a); ax.loglog(a*1e3,np.minimum(s,3000),c,lw=2,label=l); ax.axhline(sy,color=c,ls=":",lw=1)
ax.plot([1.1835],[820],"bo"); ax.annotate("$a_c$=1.18 mm\nat 820 MPa",(1.1835,820),(0.2,300),arrowprops=dict(arrowstyle="->"),fontsize=9)
ax.plot([2.993],[247.5],"go"); ax.annotate("$a_c$=2.99 mm\nat 247.5 MPa",(2.993,247.5),(9,120),arrowprops=dict(arrowstyle="->"),fontsize=9)
ax.set_xlabel("crack length $a$ (mm), $Y$ = 1"); ax.set_ylabel("fracture stress $\\sigma_c$ (MPa)"); ax.set_ylim(30,3000); ax.set_xlim(0.1,50)
ax.legend(frameon=False,fontsize=8,loc="upper right"); ax.set_title("Fracture stress against crack length, $\\sigma_c=K_{Ic}/(Y\\sqrt{\\pi a})$ (dotted: yield strength)",fontsize=9)
save(fig,"4.3-08-fracture-stress-crack-length.png")

# 09 S-N
fig,ax=plt.subplots(figsize=(7.2,4.4))
N=np.logspace(3,8,200)
ax.semilogx(N,np.where(N<1e6,480*(N/1e4)**-0.117,280*(N/N)**0)*1.0,"b",lw=2) if False else None
# ferrous: sloping to a knee then flat
b=-0.11704160301668397
s_f=np.where(N<1e6,480*(N/1e4)**b,280.0); s_f=np.where(N<1e4,np.minimum(480*(N/1e4)**b,640),s_f)
ax.semilogx(N,s_f,"b",lw=2,label="ferrous (steel): endurance limit")
s_n=250*(N/1e5)**-0.12*1.0; s_n=np.minimum(s_n,420)
ax.semilogx(N,s_n,"g",lw=2,label="nonferrous (Al, Cu): no limit, use fatigue strength")
ax.axhline(280,color="b",ls=":"); ax.text(2.5e6,256,"endurance limit $S_e$ = 280 MPa",color="b",fontsize=9)
ax.plot([5e8],[250*(5e8/1e5)**-0.12],"gs")
ax.set_xlabel("cycles to failure $N$"); ax.set_ylabel("stress amplitude $\\sigma_a$ (MPa)"); ax.set_xlim(1e3,1e9); ax.set_ylim(100,650)
ax.plot([1e4,1e6],[480,280],"ko"); ax.text(1.3e4,492,"(10$^4$, 480)",fontsize=8); ax.text(1.2e6,292,"(10$^6$, 280)",fontsize=8)
ax.legend(frameon=False,fontsize=9,loc="upper right"); ax.set_title("S-N curves (schematic, ferrous curve through the points of Worked Example 8)",fontsize=9)
save(fig,"4.3-09-sn-curves.png")

# 10 stress cycles
fig,axs=plt.subplots(1,3,figsize=(12,3.4),sharey=False)
t=np.linspace(0,3,400)
ax=axs[0]; ax.plot(t,100*np.sin(2*np.pi*t),"b"); ax.axhline(0,color="k",lw=.6); ax.set_title("(a) reversed: $\\sigma_m$ = 0, R = $-1$",fontsize=10)
ax.annotate("",(0.25,100),(0.25,0),arrowprops=dict(arrowstyle="<->",color="r")); ax.text(0.32,45,"$\\sigma_a$",color="r")
ax=axs[1]; ax.plot(t,100+100*np.sin(2*np.pi*t-np.pi/2)*-1*-1*1+0*t if False else 100-100*np.cos(2*np.pi*t),"b"); ax.axhline(100,color="gray",ls="--",lw=.8)
ax.axhline(0,color="k",lw=.6); ax.set_title("(b) repeated tension: $\\sigma_{\\min}$ = 0, R = 0",fontsize=10); ax.text(2.0,108,"$\\sigma_m$",color="gray")
ax=axs[2]; ax.plot(t,70+140*np.sin(2*np.pi*t)*0.5+0*t- (0),"b") if False else ax.plot(t,70+140*np.sin(2*np.pi*t),"b")
ax.axhline(70,color="gray",ls="--",lw=.8); ax.axhline(0,color="k",lw=.6); ax.set_title("(c) general: Worked Example 8 data",fontsize=10)
ax.text(2.05,78,"$\\sigma_m$ = 70",color="gray",fontsize=8); ax.text(0.3,215,"$\\sigma_{\\max}$ = 210",fontsize=8); ax.text(0.55,-100,"$\\sigma_{\\min}$ = $-$70",fontsize=8)
for ax in axs: ax.set_xlabel("time (cycles)"); ax.set_xticks([])
axs[0].set_ylabel("stress (MPa)")
for ax in axs: ax.set_ylim(-150,250) 
save(fig,"4.3-10-stress-cycles.png")

# 11 creep curve
fig,axs=plt.subplots(1,2,figsize=(11,4.2))
ax=axs[0]
tt=np.linspace(0,8.6,600)
eps=0.25*(1-np.exp(-tt/0.35))+0.14*tt+0.02*(np.exp(np.maximum(tt-6.0,0)*1.15)-1)
e0=0.12
ax.plot(tt,eps+e0,"b",lw=2); ax.plot([0,0],[0,e0],"b",lw=2)
ax.plot(tt[-1],eps[-1]+e0,"rx",ms=9); ax.text(tt[-1]-0.2,eps[-1]+e0+0.12,"rupture",color="r",fontsize=8,ha="right")
ax.plot([2,5.5],[0.25+0.14*2+e0+0.0,0.25+0.14*5.5+e0],"r--",lw=1.2); ax.text(3.9,0.5,"slope = $\\dot\\varepsilon_s$",color="r",fontsize=9,rotation=0)
ax.text(0.15,0.0,"$\\varepsilon_0$ (instantaneous)",fontsize=8)
ax.text(0.5,0.95,"I primary:\nrate falls",fontsize=8); ax.text(3.0,0.95,"II secondary:\nsteady rate",fontsize=8); ax.text(5.9,0.45,"III tertiary:\nnecking, voids",fontsize=8)
for xv in (1.3,6.0): ax.axvline(xv,color="gray",ls=":",lw=0.8)
ax.set_xlabel("time"); ax.set_ylabel("creep strain"); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(-0.05,2.4)
ax.set_title("Creep curve at constant stress and temperature",fontsize=10)
ax=axs[1]
tt=np.linspace(0,9.0,300)
def cr(rate,tr):
    x=np.linspace(0,tr,300); e=0.2*(1-np.exp(-x/0.4))+rate*x+0.0015*(np.exp(np.maximum(x-0.67*tr,0)*1.1*9/tr)-1)*np.where(x>0.67*tr,1,0); return x,e+0.05
for rate,tr,c,l in ((0.1,9.0,"b","base: $\\sigma_1$, $T_1$"),(0.22,4.0,"r","higher $\\sigma$ or $T$"),(0.045,18,"g","lower $\\sigma$ or $T$")):
    x,e=cr(rate,tr); ax.plot(x,e,c,lw=2,label=l); ax.plot(x[-1],e[-1],c+"x",ms=8)
ax.set_xlim(0,18.5); ax.set_ylim(0,2.4); ax.set_xlabel("time"); ax.set_ylabel("creep strain"); ax.set_xticks([]); ax.set_yticks([])
ax.legend(frameon=False,fontsize=9,loc="upper right"); ax.set_title("Higher stress or temperature: steeper, shorter life",fontsize=10)
save(fig,"4.3-11-creep-curves.png")

# 12 Larson-Miller
fig,ax=plt.subplots(figsize=(7,4.4))
LMP=19800
T=np.linspace(700,1000,100); t=10**(LMP/T-20)
ax.semilogy(T,t,"b",lw=2)
for Tp,lab,dx in ((900,"100 h at 900 K",15),(800,"56,200 h (6.4 yr) at 800 K",15),(825,"10,000 h at 825 K",15)):
    tp=10**(LMP/Tp-20); ax.plot([Tp],[tp],"ro"); ax.annotate(lab,(Tp,tp),(Tp+dx,tp*1.8),fontsize=8)
ax.set_xlabel("temperature $T$ (K)"); ax.set_ylabel("rupture time $t_r$ (h)"); ax.set_ylim(10,2e5)
ax.set_title("Larson-Miller, $T(20+\\log t_r)$ = 19,800 at one stress (Worked Example 10)",fontsize=10)
save(fig,"4.3-12-larson-miller.png")
