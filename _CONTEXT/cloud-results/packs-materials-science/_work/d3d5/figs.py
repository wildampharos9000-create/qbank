import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle, Polygon, FancyArrowPatch
OUT="/home/user/qbank/_CONTEXT/cloud-results/packs-materials-science/Materials Science and Engineering/Images/"
plt.rcParams.update({"font.size":10,"font.family":"DejaVu Sans"})
def save(fig,name):
    fig.savefig(OUT+name,dpi=130,bbox_inches="tight",facecolor="white"); plt.close(fig)
def box(ax,x,y,w,h,t,fc="#e8eef7",ec="#33415c",fs=9,**k):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.08",fc=fc,ec=ec,lw=1.2))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,**k)
def arrow(ax,x1,y1,x2,y2,c="#33415c"):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=12,lw=1.3,color=c))

# 01 steel / cast iron carbon map
fig,ax=plt.subplots(figsize=(9,3.6))
ax.set_xlim(0,6.9);ax.set_ylim(0,3.2);ax.axis("off")
segs=[(0,0.022,"#cfd8dc"),(0.022,0.30,"#c8e6c9"),(0.30,0.60,"#a5d6a7"),(0.60,1.0,"#ffe0b2"),(1.0,2.14,"#ffcc80"),(2.14,4.3,"#f8bbd0"),(4.3,6.67,"#f48fb1")]
for a,b,c in segs: ax.add_patch(Rectangle((a,1.2),b-a,0.6,fc=c,ec="k",lw=0.8))
ax.plot([0,6.67],[1.2,1.2],"k",lw=1)
for v,l in [(0.022,"0.022"),(0.76,"0.76"),(2.14,"2.14"),(4.3,"4.3"),(6.67,"6.67")]:
    ax.plot([v,v],[1.1,1.2],"k");ax.text(v,0.95,l,ha="center",fontsize=8)
ax.text(3.3,0.62,"carbon, wt %",ha="center",fontsize=10)

ax.annotate("low C\n(to 0.30)",xy=(0.16,1.8),xytext=(0.0,2.75),fontsize=8,ha="center",arrowprops=dict(arrowstyle="-",lw=.6))
ax.annotate("medium C\n(0.30 to 0.60)",xy=(0.45,1.8),xytext=(0.9,2.75),fontsize=8,ha="center",arrowprops=dict(arrowstyle="-",lw=.6))
ax.annotate("high C\n(0.60 to 1.0)",xy=(0.8,1.8),xytext=(2.0,2.9),fontsize=8,ha="center",arrowprops=dict(arrowstyle="-",lw=.6))
ax.text(1.55,1.35,"very high C\n(1.0 to 2.14)",ha="center",fontsize=8)
ax.text(3.2,1.5,"hypoeutectic cast iron",ha="center",fontsize=9)
ax.text(5.5,1.5,"hypereutectic cast iron",ha="center",fontsize=9)
ax.annotate("",xy=(2.14,2.2),xytext=(0.022,2.2),arrowprops=dict(arrowstyle="<->"))
ax.text(5.2,2.85,"Low/medium/high cut-offs differ between sources (see text)",ha="center",fontsize=7.5);ax.text(1.08,2.3,"STEEL",ha="center",fontweight="bold")
ax.annotate("",xy=(6.67,2.2),xytext=(2.14,2.2),arrowprops=dict(arrowstyle="<->"))
ax.text(4.4,2.3,"CAST IRON (commercial 2 to 4 % C)",ha="center",fontweight="bold")
ax.text(0.76,0.2,"eutectoid 0.76 %\n(card/reviewer round: 0.8 %)",ha="center",fontsize=8)
ax.text(4.3,0.2,"eutectic 4.3 %",ha="center",fontsize=8)
ax.text(6.67,0.2,"Fe$_3$C\n6.67 %",ha="center",fontsize=8)

save(fig,"4.5-01-carbon-ranges-steel-cast-iron.png")

# 02 AISI/SAE decoding
fig,ax=plt.subplots(figsize=(9,4.2));ax.set_xlim(0,10);ax.set_ylim(0,5);ax.axis("off")
ex=[("4","1","40","SAE 4140"),("1","0","95","AISI C1095"),("2","3","17","SAE 2317"),("5","2","100","SAE 52100")]
ax.text(5,4.7,"SAE / AISI four-digit code:  X  Y  ZZ",ha="center",fontsize=12,fontweight="bold")
ax.text(1.4,4.1,"X = alloy family\n(1st digit)",ha="center",fontsize=9,color="#1b5e20")
ax.text(4.2,4.1,"Y = main alloy\ncontent, % (2nd digit)",ha="center",fontsize=9,color="#0d47a1")
ax.text(7.7,4.1,"ZZ = carbon, points\n(0.01 % each)",ha="center",fontsize=9,color="#b71c1c")
rows=[("4140","4 = Mo steel (Cr-Mo)","1 = about 1 % Cr","40 = 0.40 % C (0.38 to 0.43)"),
      ("1095","1 = carbon steel","0 = plain, no alloy","95 = 0.95 % C"),
      ("2317","2 = nickel steel","3 = about 3 % Ni","17 = 0.17 % C"),
      ("52100","5 = chromium steel","2 = about 1.5 % Cr (note)","100 = 1.00 % C (5 digits)")]
for i,(c,a,b,d) in enumerate(rows):
    y=3.0-i*0.75
    box(ax,0.1,y-0.25,1.2,0.5,c,fc="#fff3e0",fs=11,fontweight="bold")
    box(ax,1.5,y-0.25,2.6,0.5,a,fc="#e8f5e9",fs=8.5)
    box(ax,4.3,y-0.25,2.7,0.5,b,fc="#e3f2fd",fs=8.5)
    box(ax,7.2,y-0.25,2.7,0.5,d,fc="#ffebee",fs=8.5)
ax.text(5,-0.15,"Prefix letters: C = basic open-hearth carbon, E = electric furnace, B = Bessemer (old AISI); suffix H = hardenability band, L = lead, B = boron.",ha="center",fontsize=7.5)
save(fig,"4.5-02-aisi-sae-decoding.png")

# 03 stainless map
fig,ax=plt.subplots(figsize=(7.5,5))
pts={"430":(17,0,"F"),"446":(25,0,"F"),"410":(12.5,0.3,"M"),"420":(13,0.3,"M"),"440C":(17,0.3,"M"),"201":(17,4.5,"A"),"302/304":(18.5,9,"A"),"316":(17,12,"A"),"310":(25,20.5,"A"),"2205":(22,5.5,"D"),"17-4PH":(16.5,4.2,"P")}
col={"F":"#1976d2","M":"#d32f2f","A":"#388e3c","D":"#f57c00","P":"#7b1fa2"}
nm={"F":"ferritic","M":"martensitic","A":"austenitic","D":"duplex","P":"precipitation hardening"}
for k,(x,y,f) in pts.items():
    ax.scatter(x,y,c=col[f],s=60,zorder=3)
    dx,dy=0.5,0.5
    if k=="420":dx,dy=0.2,1.1
    if k=="410":dx,dy=-1.6,1.1
    if k=="17-4PH":dx,dy=-3.6,0.2
    if k=="430":dx,dy=0.3,-1.2
    if k=="440C":dx,dy=0.4,0.8
    if k=="316":dx,dy=0.5,0.3
    ax.text(x+dx,y+dy,k,fontsize=9)
for f,c in col.items(): ax.scatter([],[],c=c,label=nm[f])
ax.axvline(10.5,color="k",ls="--",lw=1);ax.text(10.6,22,"about 10.5 to 12 % Cr minimum\nfor 'stainless'",fontsize=8,va="top")
ax.set_xlabel("chromium, wt % (nominal)");ax.set_ylabel("nickel, wt % (nominal)");ax.set_xlim(8,28);ax.set_ylim(-2.5,23)
ax.legend(loc="center right",fontsize=8,bbox_to_anchor=(1.0,0.45));ax.grid(alpha=.3)
ax.set_title("Nominal Cr and Ni of common stainless grades (schematic)",fontsize=10)
save(fig,"4.5-03-stainless-family-map.png")

# 04 cast iron microstructures
fig,axs=plt.subplots(1,5,figsize=(13,3))
rng=np.random.default_rng(3)
def base(ax,t,sub):
    ax.set_xlim(0,10);ax.set_ylim(0,10);ax.set_xticks([]);ax.set_yticks([]);ax.set_facecolor("#cfd8dc");ax.set_title(t,fontsize=10);ax.set_xlabel(sub,fontsize=8)
ax=axs[0];base(ax,"Gray iron","graphite flakes")
for _ in range(14):
    x,y=rng.uniform(1,9,2);a=rng.uniform(0,np.pi);l=rng.uniform(1,2.5)
    ax.plot([x-l*np.cos(a),x+l*np.cos(a)],[y-l*np.sin(a),y+l*np.sin(a)],"k",lw=2.2)
ax=axs[1];base(ax,"Ductile (nodular) iron","graphite spheres\n(Mg or Ce treated)")
for _ in range(9):
    x,y=rng.uniform(1,9,2);ax.add_patch(Circle((x,y),0.55,fc="k",ec="#455a64",lw=2.5))
ax=axs[2];base(ax,"White iron","cementite, no\ngraphite")
for _ in range(10):
    x,y=rng.uniform(1,9,2);ax.add_patch(Rectangle((x-.8,y-.25),1.6,.5,fc="white",ec="k",angle=rng.uniform(0,180),rotation_point="center"))
ax=axs[3];base(ax,"Malleable iron","temper carbon\nrosettes")
for _ in range(8):
    x,y=rng.uniform(1,9,2);
    for __ in range(7):
        ax.add_patch(Circle((x+rng.normal(0,.35),y+rng.normal(0,.35)),.22,fc="k"))
ax=axs[4];base(ax,"Compacted graphite iron","short blunt\nworm-like graphite")
for _ in range(10):
    x,y=rng.uniform(1.5,8.5,2);t=np.linspace(0,1,12);ax.plot(x+t*1.6+0.2*np.sin(8*t),y+0.3*np.cos(6*t)*t,"k",lw=4,solid_capstyle="round")
fig.suptitle("Graphite shape in the five cast irons (schematic microstructures)",y=1.02)
save(fig,"4.5-04-cast-iron-microstructures.png")

# 05 Cu-Zn ladder
fig,ax=plt.subplots(figsize=(9,4))
al=[("Gilding metal",5,20,"Cu 80-95"),("Red brass",10,20,"Cu 85, Zn 15"),("Cartridge brass",28,32,"Cu 70, Zn 30"),("Yellow brass",30,40,"Cu 65, Zn 35"),("Admiralty metal",27,30,"Zn 28 + Sn 1"),("Muntz metal",38,42,"Cu 60, Zn 40"),("Naval brass",37,41,"Zn 40 + Sn 0.75"),("Manganese bronze",36,42,"Cu 60, Zn 40, Mn 1")]
for i,(n,a,b,t) in enumerate(al):
    ax.barh(i,b-a,left=a,color="#ffb74d",ec="k");ax.text(b+1,i,t,va="center",fontsize=8)
ax.set_yticks(range(len(al)));ax.set_yticklabels([a[0] for a in al]);ax.set_ylim(8.4,-0.6)
ax.set_xlim(0,60);ax.set_xlabel("zinc content, wt %");ax.axvline(35,color="gray",ls=":");ax.text(35.5,8.1,"alpha / alpha+beta boundary near 35 % Zn",fontsize=7,color="gray")
ax.set_title("Copper-zinc alloys by zinc content (nominal ranges)",fontsize=10);ax.grid(axis="x",alpha=.3)
save(fig,"4.5-05-copper-zinc-alloy-ladder.png")

# 06 aluminum series
fig,ax=plt.subplots(figsize=(9,4));ax.set_xlim(0,10);ax.set_ylim(0,4.6);ax.axis("off")
ser=[("1xxx","99 % Al or more","no (strain hardened)","#e0e0e0"),("2xxx","Copper","YES","#ffcc80"),("3xxx","Manganese","no","#e0e0e0"),("4xxx","Silicon","no (mostly)","#e0e0e0"),("5xxx","Magnesium","no","#e0e0e0"),("6xxx","Magnesium + silicon","YES","#ffcc80"),("7xxx","Zinc","YES","#ffcc80"),("8xxx","Other (Li, Fe, Sn)","varies","#e0e0e0")]
ax.text(0.5,4.3,"Series",fontweight="bold");ax.text(2.2,4.3,"Principal alloying element",fontweight="bold");ax.text(6.4,4.3,"Heat-treatable?",fontweight="bold")
for i,(s,e,h,c) in enumerate(ser):
    y=3.8-i*0.48
    ax.add_patch(Rectangle((0.2,y-0.2),9.4,0.42,fc=c,ec="k",lw=.7))
    ax.text(0.5,y,s,va="center",fontweight="bold");ax.text(2.2,y,e,va="center");ax.text(6.4,y,h,va="center")
ax.text(5,-0.1,"Castings use a three-digit + decimal code (for example 356.0); 1xx.x = pure, 2xx.x = Cu, 3xx.x = Si+Cu/Mg, 4xx.x = Si, 5xx.x = Mg, 7xx.x = Zn.",ha="center",fontsize=7.5)
save(fig,"4.5-06-aluminum-alloy-series.png")

# 07 silica network
fig,axs=plt.subplots(1,3,figsize=(12,3.8))
ax=axs[0];ax.set_aspect("equal");ax.axis("off");ax.set_title("SiO$_4^{4-}$ tetrahedron",fontsize=10)
V={"A":(0,0),"B":(2,0),"C":(1.0,0.6),"D":(1.0,1.9)};Si=(1.0,0.75)
for a,b,d in [("A","B",0),("A","D",0),("B","D",0),("A","C",1),("B","C",1),("C","D",1)]:
    ax.plot([V[a][0],V[b][0]],[V[a][1],V[b][1]],"k",lw=1.2,ls="--" if d else "-")
for k,(x,y) in V.items(): ax.add_patch(Circle((x,y),0.16,fc="#e53935",ec="k",zorder=3))
ax.add_patch(Circle(Si,0.1,fc="#1e88e5",ec="k",zorder=4));ax.text(1.18,0.78,"Si",fontsize=9,color="#1e88e5")
ax.text(1.0,-0.45,"O at the four corners (red), Si at the centre (blue)",ha="center",fontsize=8)
ax.set_xlim(-0.4,2.4);ax.set_ylim(-0.7,2.3)
def lattice(ax,glass):
    ax.set_aspect("equal");ax.axis("off");rng=np.random.default_rng(5)
    pts=[];
    for i in range(5):
        for j in range(4):
            p=np.array([i*1.0+(0.5 if j%2 else 0),j*0.87]);
            if glass:p=p+rng.normal(0,0.2,2)
            pts.append(p)
    pts=np.array(pts)
    for a in range(len(pts)):
        for b in range(a+1,len(pts)):
            if np.linalg.norm(pts[a]-pts[b])<(1.5 if glass else 1.05): ax.plot(*zip(pts[a],pts[b]),"#455a64",lw=1)
    ax.scatter(pts[:,0],pts[:,1],c="#1e88e5",s=60,zorder=3,ec="k")
    ax.set_xlim(-0.5,5.3);ax.set_ylim(-0.5,3.5)
lattice(axs[1],False);axs[1].set_title("Crystalline silica (regular ring)",fontsize=10)
lattice(axs[2],True);axs[2].set_title("Silica glass (random network)",fontsize=10)
fig.text(0.5,-0.02,"Schematic 2D projections: each node is a Si atom linked through a shared O corner.",ha="center",fontsize=8)
save(fig,"4.5-07-silica-tetrahedron-and-glass-network.png")

# 08 specific volume vs T
fig,ax=plt.subplots(figsize=(6.5,4.3))
T=np.linspace(0,10,200)
Tm,Tg=7,4
crys=np.where(T<Tm,1+0.015*T,1+0.015*Tm+0.30+0.05*(T-Tm));
ax.plot(T,np.where(T<Tm,1+0.02*T,1+0.02*Tm+0.30+0.07*(T-Tm)),"b",lw=2,label="crystalline (jump at $T_m$)")
am=np.where(T<Tg,1.05+0.02*T,1.05+0.02*Tg+0.07*(T-Tg))
ax.plot(T,am+0.28,"r",lw=2,label="amorphous / glass (kink at $T_g$)")
sc=np.where(T<Tg,1.02+0.02*T,np.where(T<Tm,1.02+0.02*Tg+0.045*(T-Tg),1.02+0.02*Tg+0.045*(Tm-Tg)+0.15+0.07*(T-Tm)))
ax.plot(T,sc+0.12,"g",lw=2,label="semicrystalline (both)")
ax.axvline(Tg,color="gray",ls=":");ax.axvline(Tm,color="gray",ls=":");ax.text(Tg,1.0,"$T_g$",ha="center");ax.text(Tm,1.0,"$T_m$",ha="center")
ax.set_xlabel("temperature (increasing)");ax.set_ylabel("specific volume");ax.set_xticks([]);ax.set_yticks([]);ax.legend(fontsize=8,loc="upper left")
ax.set_ylim(0.95,2.0);ax.set_title("Specific volume against temperature (schematic)",fontsize=10)
save(fig,"4.5-08-specific-volume-vs-temperature.png")

# 09 chain structures
fig,axs=plt.subplots(1,4,figsize=(13,3.2));rng=np.random.default_rng(8)
for ax in axs: ax.axis("off");ax.set_xlim(0,10);ax.set_ylim(0,10)
def chain(ax,x0,y0,n,dy=0.0,c="k"):
    xs=[x0];ys=[y0]
    for i in range(n): xs.append(xs[-1]+0.8);ys.append(y0+0.6*(-1)**i+dy*i)
    ax.plot(xs,ys,c,lw=1.8);return xs,ys
ax=axs[0];ax.set_title("Linear",fontsize=10)
for y in (2,5,8):chain(ax,0.5,y,11)
ax=axs[1];ax.set_title("Branched",fontsize=10)
for y in (2,5,8):
    xs,ys=chain(ax,0.5,y,11)
    for k in (3,7):
        ax.plot([xs[k],xs[k]+0.8],[ys[k],ys[k]+1.4],"k",lw=1.8)
ax=axs[2];ax.set_title("Cross-linked",fontsize=10)
c=[chain(ax,0.5,y,11) for y in (2,5,8)]
for k in (2,6,9):
    for a,b in ((0,1),(1,2)): ax.plot([c[a][0][k]]*2,[c[a][1][k],c[b][1][k]],"r",lw=2)
ax=axs[3];ax.set_title("Network (3D, thermoset)",fontsize=10)
nodes={}
for r in range(4):
    for c in range(4): nodes[(r,c)]=(1.5+c*2.3+rng.normal(0,.35),1.5+r*2.3+rng.normal(0,.35))
for (r,c),a in nodes.items():
    for d in ((0,1),(1,0),(1,1)):
        b=nodes.get((r+d[0],c+d[1]))
        if b: ax.plot([a[0],b[0]],[a[1],b[1]],"k",lw=1.4)
for a in nodes.values(): ax.scatter(*a,c="r",s=30,zorder=3)
save(fig,"4.5-09-polymer-chain-structures.png")

# 10 log E vs T
fig,ax=plt.subplots(figsize=(6.8,4.4))
T=np.linspace(0,10,300)
def sig(x,c,w): return 1/(1+np.exp(-(x-c)/w))
amor=9-5.5*sig(T,4.5,0.25)-3.0*sig(T,7.5,0.35)
cry=9-2.0*sig(T,4.5,0.4)-5.5*sig(T,8.0,0.1)
xl=9-5.3*sig(T,4.5,0.3)-0.4*sig(T,9,.5)
ax.plot(T,amor+0,"r",lw=2,label="amorphous, uncross-linked");ax.plot(T,cry-0.3,"g",lw=2,label="semicrystalline");ax.plot(T,xl+0.3,"b",lw=2,label="lightly cross-linked (elastomer / thermoset)")
ax.axvline(4.5,color="gray",ls=":");ax.text(4.5,10.1,"$T_g$",ha="center");ax.text(8.0,10.1,"$T_m$",ha="center");ax.axvline(8.0,color="gray",ls=":")
ax.set_xlabel("temperature");ax.set_ylabel("log (relaxation modulus)");ax.set_xticks([]);ax.set_yticks([]);ax.legend(fontsize=7.5,loc="lower left");ax.set_ylim(2,10.6)
ax.text(1.5,9.7,"glassy",fontsize=8);ax.text(5.3,5.6,"rubbery plateau",fontsize=8);ax.text(9,3.2,"melt",fontsize=8)
ax.set_title("Polymer modulus against temperature (schematic)",fontsize=10)
save(fig,"4.5-10-polymer-modulus-vs-temperature.png")

# 11 polymer stress-strain
fig,ax=plt.subplots(figsize=(6.5,4.2))
e=np.linspace(0,1,50)
ax.plot(e*0.05,e*85,"r",lw=2);ax.scatter([0.05],[85],c="r",marker="x",zorder=4);ax.text(0.07,86,"brittle (thermoset, glassy thermoplastic)",fontsize=8,color="r",va="center")
xp=[0,0.03,0.05,0.12,0.5,0.8];yp=[0,40,45,32,34,60]
ax.plot(xp,yp,"g",lw=2);ax.scatter([0.8],[60],c="g",marker="x",zorder=4);ax.text(0.25,66,"plastic: yield, neck, cold draw",fontsize=8,color="g")
xe=np.linspace(0,1.2,100);ax.plot(xe,6*xe+12*xe**3,"b",lw=2);ax.text(0.45,24,"elastomer: large recoverable strain",fontsize=8,color="b")
ax.set_xlim(0,1.3);ax.set_ylim(0,95);ax.set_xlabel("strain (relative, schematic)");ax.set_ylabel("stress (relative)");ax.set_xticks([]);ax.set_yticks([])
ax.set_title("Three polymer stress-strain types (schematic)",fontsize=10)
save(fig,"4.5-11-polymer-stress-strain-types.png")

# 12 composites tree
fig,ax=plt.subplots(figsize=(10,4.2));ax.set_xlim(0,12);ax.set_ylim(0,5);ax.axis("off")
box(ax,4.6,4.0,2.8,0.8,"COMPOSITES",fc="#ffe0b2",fontweight="bold")
tops=[(0.2,"Particle-reinforced"),(4.4,"Fibre-reinforced"),(8.6,"Structural")]
for x,t in tops: box(ax,x,2.6,3.2,0.8,t,fc="#c8e6c9");arrow(ax,6,4.0,x+1.6,3.4)
subs=[(0.0,"Large-particle\n(concrete, cermet)"),(1.8,"Dispersion-\nstrengthened"),(3.7,"Continuous\n(aligned)"),(5.5,"Discontinuous\n(aligned / random)"),(8.0,"Laminates"),(10.0,"Sandwich\npanels")]
parents=[1.8,1.8,6,6,10.2,10.2]
for (x,t),p in zip(subs,parents): box(ax,x+0.05,0.8,1.65,1.0,t,fc="#e3f2fd",fs=8);arrow(ax,p,2.6,x+0.9,1.8)
save(fig,"4.5-12-composite-classification.png")

# 13 rule of mixtures
fig,ax=plt.subplots(figsize=(6.5,4.4))
Ef,Em=69.0,3.4;V=np.linspace(0,1,100)
ax.plot(V,Em*(1-V)+Ef*V,"b",lw=2,label="isostrain (longitudinal, upper bound)")
ax.plot(V,1/((1-V)/Em+V/Ef),"r",lw=2,label="isostress (transverse, lower bound)")
ax.fill_between(V,1/((1-V)/Em+V/Ef),Em*(1-V)+Ef*V,color="#e0e0e0",alpha=.6)
ax.scatter([0.3,0.3],[23.08,4.76],c="k",zorder=3);ax.text(0.32,23.5,"23.1 GPa",fontsize=8);ax.text(0.32,6.5,"4.76 GPa",fontsize=8)
ax.set_xlabel("fibre volume fraction $V_f$");ax.set_ylabel("composite modulus $E_c$, GPa");ax.legend(fontsize=8);ax.grid(alpha=.3)
ax.set_title("Glass fibre ($E_f$ = 69 GPa) in epoxy ($E_m$ = 3.4 GPa)",fontsize=10)
save(fig,"4.5-13-rule-of-mixtures-bounds.png")

# 14 electrochemical cell
fig,ax=plt.subplots(figsize=(8,4.6));ax.set_xlim(0,10);ax.set_ylim(0,6);ax.axis("off")
ax.add_patch(Rectangle((0.8,0.5),3.5,3.2,fc="#e1f5fe",ec="k"));ax.add_patch(Rectangle((5.7,0.5),3.5,3.2,fc="#fff3e0",ec="k"))
ax.add_patch(Rectangle((2.0,1.0),0.6,3.7,fc="#90a4ae",ec="k"));ax.add_patch(Rectangle((7.4,1.0),0.6,3.7,fc="#d84315",ec="k"))
ax.text(2.3,0.75,"Zn anode",ha="center",fontsize=8);ax.text(7.7,0.75,"Cu cathode",ha="center",fontsize=8)
ax.text(3.5,1.6,"Zn$^{2+}$\nsolution",fontsize=8,ha="center");ax.text(6.5,1.6,"Cu$^{2+}$\nsolution",fontsize=8,ha="center")
ax.plot([2.3,2.3,7.7,7.7],[4.7,5.4,5.4,4.7],"k",lw=1.5);box(ax,4.3,5.1,1.4,0.6,"V",fc="white")
ax.add_patch(Rectangle((4.1,3.0),1.8,0.45,fc="#fffde7",ec="k"));ax.text(5,3.22,"salt bridge",ha="center",fontsize=8);ax.plot([4.1,4.1],[3.45,3.7],"k");ax.plot([5.9,5.9],[3.45,3.7],"k")
arrow(ax,3,5.6,4.2,5.6) if False else None
ax.text(2.3,5.65,"e$^-$ out",fontsize=8,ha="center");ax.text(7.7,5.65,"e$^-$ in",fontsize=8,ha="center")
arrow(ax,3.3,5.4,4.1,5.4);arrow(ax,5.9,5.4,6.8,5.4)
ax.text(2.3,0.1,"anode: Zn $\\to$ Zn$^{2+}$ + 2e$^-$  (oxidation)",ha="center",fontsize=8.5)
ax.text(7.7,0.1,"cathode: Cu$^{2+}$ + 2e$^-$ $\\to$ Cu  (reduction)",ha="center",fontsize=8.5)
ax.text(5,-0.5,"$E^0_{cell}$ = 0.340 - (-0.763) = 1.103 V",ha="center",fontsize=9.5,fontweight="bold")
save(fig,"4.5-14-zn-cu-galvanic-cell.png")

# 15 EMF series
fig,ax=plt.subplots(figsize=(6.5,5.2))
emf=[("Au (Au$^{3+}$)",1.420),("Pt",1.20),("Ag",0.800),("Cu",0.340),("H$_2$ (reference)",0.0),("Pb",-0.126),("Sn",-0.136),("Ni",-0.250),("Co",-0.277),("Cd",-0.403),("Fe",-0.440),("Cr",-0.744),("Zn",-0.763),("Al",-1.662),("Mg",-2.363)]
ax.barh(range(len(emf)),[v for _,v in emf],color=["#388e3c" if v>0 else ("#9e9e9e" if v==0 else "#d32f2f") for _,v in emf],ec="k")
ax.set_yticks(range(len(emf)));ax.set_yticklabels([n for n,_ in emf]);ax.invert_yaxis()
for i,(n,v) in enumerate(emf): ax.text(v+(0.05 if v>=0 else -0.05),i,f"{v:+.3f}",va="center",ha="left" if v>=0 else "right",fontsize=7.5)
ax.axvline(0,color="k");ax.set_xlim(-3.0,2.0);ax.set_xlabel("standard electrode potential (reduction), V vs SHE, 25 deg C")
ax.text(1.0,13,"noble: cathodic",fontsize=8,color="#388e3c");ax.text(-2.9,2,"active: anodic",fontsize=8,color="#d32f2f")
ax.set_title("Standard EMF series",fontsize=10)
save(fig,"4.5-15-standard-emf-series.png")

# 16 galvanic series seawater
fig,ax=plt.subplots(figsize=(6,6.8))
gs=["Platinum","Gold","Graphite","Titanium","Silver","316 stainless (passive)","304 stainless (passive)","Inconel (passive)","Nickel (passive)","Monel","Bronzes","Copper","Brasses","Nickel (active)","Tin","Lead","316 stainless (active)","304 stainless (active)","Cast iron","Iron and steel","Aluminum alloys","Cadmium","Commercially pure aluminum","Zinc","Magnesium and alloys"]
n=len(gs)
for i,g in enumerate(gs): ax.add_patch(Rectangle((0,n-1-i),1,1,fc=plt.cm.RdYlGn(1-i/(n-1)),ec="k",lw=.5));ax.text(0.5,n-0.5-i,g,ha="center",va="center",fontsize=8)
ax.set_xlim(0,1);ax.set_ylim(0,n);ax.axis("off")
ax.text(0.5,n+0.5,"CATHODIC (noble, protected when coupled)",ha="center",fontsize=8.5,color="#1b5e20",fontweight="bold")
ax.text(0.5,-0.6,"ANODIC (active, corrodes when coupled)",ha="center",fontsize=8.5,color="#b71c1c",fontweight="bold")
ax.set_title("Galvanic series in flowing seawater (ranking only)",fontsize=10,pad=22)
save(fig,"4.5-16-galvanic-series-seawater.png")

# 17 forms of corrosion
fig,axs=plt.subplots(2,3,figsize=(12,6.2))
for a in axs.flat: a.set_xlim(0,10);a.set_ylim(0,10);a.set_xticks([]);a.set_yticks([])
def metal(a): a.add_patch(Rectangle((0,0),10,5,fc="#b0bec5",ec="k"))
ax=axs[0,0];ax.set_title("Pitting",fontsize=10);metal(ax)
for x in (2,5.5,8):
    ax.add_patch(Polygon([[x-0.4,5],[x+0.4,5],[x+0.1,2.5],[x-0.1,2.5]],fc="#6d4c41"))
ax.text(5,7.5,"deep, narrow pits;\nlocal anode in pit",ha="center",fontsize=8)
ax=axs[0,1];ax.set_title("Crevice",fontsize=10);metal(ax);ax.add_patch(Rectangle((1,5.1),8,1.0,fc="#78909c",ec="k"));ax.add_patch(Rectangle((1.2,5),7.6,0.12,fc="#6d4c41"))
ax.add_patch(Polygon([[3,5],[6,5],[5.5,4],[3.5,4]],fc="#6d4c41"));ax.text(5,7.8,"stagnant solution under gasket,\nbolt or deposit (O$_2$ depleted)",ha="center",fontsize=8)
ax=axs[0,2];ax.set_title("Galvanic",fontsize=10);ax.add_patch(Rectangle((0,0),5,5,fc="#d84315",ec="k"));ax.add_patch(Rectangle((5,0),5,5,fc="#90a4ae",ec="k"))
ax.text(2.5,2.5,"Cu (cathode)",ha="center",fontsize=8);ax.text(7.5,2.5,"steel\n(anode)",ha="center",fontsize=8);ax.add_patch(Polygon([[5,5],[10,5],[9,4],[6,4.2]],fc="#6d4c41"))
ax.text(5,7.5,"attack concentrated on the\nless noble metal near the joint",ha="center",fontsize=8)
ax=axs[1,0];ax.set_title("Intergranular",fontsize=10);ax.add_patch(Rectangle((0,0),10,5,fc="#b0bec5",ec="k"))
for xs in ([0,3,4,5],[4,3.2,5,7],[3,3,7,5],[7,2,6.5,5],[7,0,6.8,2.2]): pass
for seg in [((3,0),(3.5,2.5),(3,5)),((6.6,0),(6.2,2.5),(6.8,5)),((0,2.6),(3.4,2.5)),((3.5,2.5),(6.2,2.5)),((6.2,2.5),(10,2.8))]:
    ax.plot(*zip(*seg),color="#6d4c41",lw=3)
ax.text(5,7.5,"attack along grain boundaries\n(Cr-depleted zone, weld decay)",ha="center",fontsize=8)
ax=axs[1,1];ax.set_title("Dealloying (selective leaching)",fontsize=10);ax.add_patch(Rectangle((0,0),10,5,fc="#ffcc80",ec="k"));ax.add_patch(Rectangle((0,3),10,2,fc="#bf6b4a",ec="k"));ax.text(5,4,"porous Cu (Zn removed)",ha="center",fontsize=8);ax.text(5,1.8,"sound brass",ha="center",fontsize=8)
ax.text(5,7.5,"dezincification of brass;\ngraphitic corrosion of gray iron",ha="center",fontsize=8)
ax=axs[1,2];ax.set_title("Stress-corrosion cracking",fontsize=10);metal(ax)
ax.plot([5,5.4,4.8,5.3,5,5.2],[5,4.2,3.6,2.8,2.0,1.2],"k",lw=1.6)
arrow(ax,1.5,2.5,0.3,2.5);arrow(ax,8.5,2.5,9.7,2.5);ax.text(5,7.5,"tensile stress + specific environment\n(Cl$^-$ on austenitic SS, NH$_3$ on brass)",ha="center",fontsize=8)
save(fig,"4.5-17-forms-of-corrosion.png")

# 18 polarization active-passive
fig,ax=plt.subplots(figsize=(6.2,4.5))
logi=np.linspace(-1,5,400)
E=np.where(logi<1,-0.4+0.45*(logi+1)/2,np.where(logi<1.2,0.05+0.1*(logi-1),np.where(logi<3.8,0.07+0.03*(logi-1.2)*0+0.0,0.07+0.45*(logi-3.8))))
# build as piecewise via potential param
Ep=np.linspace(-0.5,1.5,600)
i=np.where(Ep<0.0,10**(1+3*(Ep+0.5)/0.5*0.5),np.where(Ep<0.25,10**(2.5-5*(Ep-0.0)/0.25*0.5*1.0),np.where(Ep<1.0,10**0.0,10**(0.0+4*(Ep-1.0)/0.5))))
ax.plot(np.log10(i),Ep,"b",lw=2)
ax.set_xlabel("log current density (corrosion rate)");ax.set_ylabel("potential (relative)");ax.set_xticks([]);ax.set_yticks([])

bb=dict(fc="white",ec="none",pad=1)
ax.text(3.0,-0.4,"active",fontsize=9,bbox=bb);ax.text(1.5,0.12,"active-passive\ntransition",fontsize=8,bbox=bb,ha="left");ax.text(0.6,0.6,"passive: low rate (stable oxide film)",fontsize=8,bbox=bb);ax.text(0.2,1.3,"transpassive: film breaks down",fontsize=8,bbox=bb);ax.set_title("Active-passive polarization curve (schematic)",fontsize=10)
save(fig,"4.5-18-active-passive-polarization.png")

# 19 cathodic protection
fig,axs=plt.subplots(1,2,figsize=(11,4.3))
for a in axs: a.set_xlim(0,10);a.set_ylim(0,6);a.axis("off");a.add_patch(Rectangle((0,0),10,3.2,fc="#e1f5fe",ec="none"));a.text(0.2,0.2,"soil / water",ha="left",fontsize=8);a.plot([0,10],[3.2,3.2],"k",lw=.8)
ax=axs[0];ax.set_title("Sacrificial anode (Mg or Zn)",fontsize=10);ax.add_patch(Rectangle((1,0.7),4,1.2,fc="#78909c",ec="k"));ax.text(3,1.3,"steel pipe",ha="center",color="w",fontsize=9)
ax.add_patch(Rectangle((7,0.9),1,0.8,fc="#ffb300",ec="k"));ax.text(7.5,0.45,"Mg anode",ha="center",fontsize=8);ax.plot([5,7],[1.3,1.3],"k",lw=1.5);ax.text(6,1.45,"wire",ha="center",fontsize=7)
ax.annotate("",xy=(5.1,2.2),xytext=(7.4,2.2),arrowprops=dict(arrowstyle="->",ls="--"));ax.text(6.2,2.45,"current",ha="center",fontsize=8)
ax.text(5,4.7,"anode is more active than steel,\ncorrodes instead of the pipe;\nno external power",ha="center",fontsize=9)
ax=axs[1];ax.set_title("Impressed current",fontsize=10);ax.add_patch(Rectangle((1,0.7),4,1.2,fc="#78909c",ec="k"));ax.text(3,1.3,"steel pipe",ha="center",color="w",fontsize=9)
ax.add_patch(Rectangle((7,0.9),1,0.8,fc="#424242",ec="k"));ax.text(7.5,0.45,"graphite or Fe-Si anode",ha="center",fontsize=8)
box(ax,4.0,4.4,2.6,0.8,"DC rectifier (power supply)",fc="#fff9c4",fs=8)
ax.plot([6.2,6.2,7.5,7.5],[4.4,3.7,3.7,1.7],"k",lw=1.3);ax.plot([4.4,4.4,3,3],[4.4,3.7,3.7,1.9],"k",lw=1.3);ax.text(4.0,3.85,"$-$",fontsize=12);ax.text(6.35,3.85,"$+$",fontsize=12)
ax.text(1.8,5.6,"pipe = cathode; inert anode;\nexternal DC source",ha="left",fontsize=9)
save(fig,"4.5-19-cathodic-protection.png")

# 20 iron and steel making flow
fig,ax=plt.subplots(figsize=(11,4.6));ax.set_xlim(0,13);ax.set_ylim(0,6);ax.axis("off")
box(ax,0.1,2.4,1.9,1.2,"Iron ore\n(hematite, magnetite,\nlimonite, siderite)\n+ coke + limestone",fc="#ffe0b2",fs=7.5)
box(ax,2.9,2.4,1.8,1.2,"Blast furnace\n(smelting)",fc="#ffccbc")
box(ax,5.5,2.4,1.5,1.2,"PIG IRON\n~3.5-4.5 % C",fc="#fff176",fontweight="bold",fs=9)
arrow(ax,2.0,3.0,2.9,3.0);arrow(ax,4.7,3.0,5.5,3.0)
box(ax,7.9,4.5,2.9,1.0,"Cupola (remelt + scrap)\n$\\to$ CAST IRON",fc="#f8bbd0",fs=8.5)
box(ax,7.9,2.5,2.9,1.0,"Basic oxygen, open hearth,\nelectric furnace\n$\\to$ STEEL",fc="#c8e6c9",fs=8)
box(ax,7.9,0.5,2.9,1.0,"Puddling / paddling furnace\n$\\to$ WROUGHT IRON",fc="#e0e0e0",fs=8)
arrow(ax,7.0,3.2,7.9,5.0);arrow(ax,7.0,3.0,7.9,3.0);arrow(ax,7.0,2.8,7.9,1.0)
ax.text(11.0,5.0,"2 to 4 % C",fontsize=8);ax.text(11.0,3.0,"< 2.14 % C\nusually < 1.0 %",fontsize=8);ax.text(11.0,1.0,"< 0.1 % C,\nslag fibres",fontsize=8)
save(fig,"4.5-20-ironmaking-and-steelmaking-flow.png")
