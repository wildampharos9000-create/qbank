import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
OUT="/home/user/qbank/_CONTEXT/cloud-results/packs-materials-science/Materials Science and Engineering/Images/"
plt.rcParams.update({"font.size":9,"axes.linewidth":0.8})
def save(fig,name):
    fig.savefig(OUT+name,dpi=150,bbox_inches="tight",pad_inches=0.08); plt.close(fig)

# ---------- 1 isomorphous Cu-Ni
def fig1():
    fig,ax=plt.subplots(figsize=(6.2,4.4))
    xs=np.linspace(0,100,200); L=1085+370*(xs/100)**0.70; S=1085+370*(xs/100)**0.945
    ax.plot(xs,L,"k",lw=1.8); ax.plot(xs,S,"k",lw=1.8)
    ax.fill_between(xs,L,1500,color="#dbe8f7"); ax.fill_between(xs,S,L,color="#fdf0c8"); ax.fill_between(xs,1050,S,color="#e2f0d9")
    ax.plot([31.5,42.5],[1250,1250],"r-",lw=1.4); ax.plot([35,35],[1050,1250],"b--",lw=1)
    for xv,lab,dy in ((31.5,r"$C_L$=31.5",-18),(35,r"$C_0$=35",-34),(42.5,r"$C_\alpha$=42.5",-18)):
        ax.annotate(lab,(xv,1250),(xv,1250+dy*0),fontsize=0)
    ax.text(25.5,1232,r"$C_L$",color="r",ha="right"); ax.text(44,1232,r"$C_\alpha$",color="r"); ax.text(35.5,1262,"tie line",color="r",fontsize=8,ha="center")
    ax.text(30,1115,r"$C_0$",color="b",fontsize=9)
    ax.text(20,1380,"Liquid (L)",fontsize=11); ax.text(70,1230,r"$\alpha$ (solid solution)",fontsize=11); ax.text(53,1310,r"L + $\alpha$",fontsize=10,rotation=22)
    ax.text(2,1075,"Cu",fontsize=9); ax.text(93,1445,"Ni",fontsize=9,va="bottom")
    ax.set_xlim(0,100); ax.set_ylim(1050,1500); ax.set_xlabel("Composition (wt% Ni)"); ax.set_ylabel("Temperature (deg C)")
    ax.text(1,1475,"Liquidus",fontsize=8); ax.text(75,1348,"Solidus",fontsize=8,rotation=24)
    save(fig,"4.4-01-isomorphous-cu-ni.png")

# ---------- 2 eutectic Pb-Sn
def fig2():
    fig,ax=plt.subplots(figsize=(6.6,4.6))
    # liquidus
    xl1=np.array([0,10,20,30,40,50,61.9]); tl1=np.array([327,306,285,262,238,215,183])
    xl2=np.array([61.9,75,90,100]); tl2=np.array([183,195,215,232])
    xs1=np.linspace(0,18.3,40); sa=np.array([0,18.3]); 
    ax.plot(xl1,tl1,"k",lw=1.8); ax.plot(xl2,tl2,"k",lw=1.8)
    ax.plot([0,18.3],[327,183],"k",lw=0)  # none
    ax.plot([0,18.3],[183,183],"k",lw=1.8); ax.plot([18.3,97.8],[183,183],"k",lw=1.8); ax.plot([97.8,100],[183,183],"k",lw=1.8)
    # solidus alpha side: from Pb melting (0,327) to (18.3,183)
    ax.plot([0,18.3],[327,183],"k",lw=1.8)
    # solidus beta: (100,232)->(97.8,183)
    ax.plot([100,97.8],[232,183],"k",lw=1.8)
    # solvus alpha
    ax.plot([18.3,16,12,8,2],[183,150,100,60,20][:5],"k",lw=1.8)
    ax.plot([97.8,98.5,99.2,99.6],[183,150,100,20],"k",lw=1.8)
    ax.plot([61.9,61.9],[100,183],"k",lw=0.8,ls="--")
    ax.fill_between([0,100],[100,100],[0,0],color="w",alpha=0)
    ax.text(44,300,"Liquid (L)",fontsize=11); ax.text(5.5,230,r"$\alpha$+L",fontsize=9,rotation=-60); ax.text(80,203,r"$\beta$+L",fontsize=9)
    ax.text(3,140,r"$\alpha$",fontsize=12); ax.text(92,120,r"$\beta$",fontsize=12); ax.text(48,125,r"$\alpha+\beta$",fontsize=12)
    ax.annotate("Eutectic point\n183 deg C, 61.9 wt% Sn",(61.9,183),(63,255),arrowprops=dict(arrowstyle="->"),fontsize=8.5)
    ax.text(19,188,"18.3",fontsize=8); ax.text(88,188,"97.8",fontsize=8)
    ax.text(0.5,333,"327",fontsize=8); ax.text(94,238,"232",fontsize=8)
    ax.plot([40,40],[20,300],"b:",lw=0.8)
    ax.text(40.5,22,r"40 wt% Sn",color="b",fontsize=8)
    ax.text(12,40,"hypoeutectic",fontsize=8,color="gray"); ax.text(75,40,"hypereutectic",fontsize=8,color="gray")
    ax.text(3,13,"Pb",fontsize=8); ax.text(96,13,"Sn",fontsize=8)
    ax.set_xlim(0,100); ax.set_ylim(0,350); ax.set_xlabel("Composition (wt% Sn)"); ax.set_ylabel("Temperature (deg C)")
    save(fig,"4.4-02-eutectic-pb-sn.png")

# ---------- Fe-Fe3C geometry
def fe_lines():
    d={}
    d["liq_left"]=[(0,1538),(0.53,1493)]
    d["liq_mid"]=[(0.53,1493),(2.14,1350),(4.30,1147)]
    d["liq_right"]=[(4.30,1147),(6.70,1227)]
    d["gamma_sol"]=[(0.17,1493),(2.14,1147)]
    d["delta_sol"]=[(0,1538),(0.09,1493)]
    d["delta_solvus"]=[(0,1394),(0.09,1493)]
    d["gamma_bnd_up"]=[(0,1394),(0.17,1493)]
    d["A3"]=[(0,912),(0.76,727)]
    d["a_solvus"]=[(0,912),(0.022,727),(0.008,25)]
    d["Acm"]=[(0.76,727),(2.14,1147)]
    d["perit"]=[(0.09,1493),(0.53,1493)]
    d["eutectic"]=[(2.14,1147),(6.70,1147)]
    d["eutectoid"]=[(0.022,727),(6.70,727)]
    d["fe3c"]=[(6.70,25),(6.70,1227)]
    return d
def draw_fe(ax,steel=False):
    d=fe_lines()
    for k,v in d.items():
        a=np.array(v); ax.plot(a[:,0],a[:,1],"k",lw=1.6)
def fig3():
    fig,ax=plt.subplots(figsize=(8.0,5.6))
    draw_fe(ax)
    ax.plot([0,0.0178],[768,768],"k--",lw=1.2)
    ax.annotate("768 (Curie)",(0.0178,768),(0.15,1020),arrowprops=dict(arrowstyle="->",lw=0.7),fontsize=7.5)
    ax.text(0.15,1570,"1538",fontsize=7.5); ax.text(0.22,1360,"1394",fontsize=7.5); ax.text(0.05,925,"912",fontsize=7.5)
    ax.text(1.0,1500,"1493 (peritectic)",fontsize=7.5); ax.text(4.7,1085,"1147 (eutectic)",fontsize=8); ax.text(3.9,735,"727 (eutectoid)",fontsize=8)
    ax.text(0.76,640,"0.76",fontsize=8,ha="center"); ax.text(2.14,1000,"2.14",fontsize=8,ha="center",rotation=90) 
    ax.text(4.3,1000,"4.30",fontsize=8,ha="center"); ax.text(6.62,630,"6.70",fontsize=8,ha="right")
    ax.text(2.5,1450,"Liquid (L)",fontsize=11); ax.text(1.05,920,r"$\gamma$ (austenite)",fontsize=11); ax.text(0.05,1470,r"$\delta$",fontsize=11)
    ax.text(0.003,1450,"",fontsize=7)
    ax.text(0.03,880,r"$\alpha$",fontsize=10) if False else None; ax.text(0.2,765,r"$\alpha+\gamma$",fontsize=7.5)
    ax.text(1.5,800,r"$\gamma$ + Fe$_3$C",fontsize=9,rotation=0); ax.text(2.9,1230,r"L + $\gamma$",fontsize=9,rotation=-12)
    ax.text(5.1,1230,r"L + Fe$_3$C",fontsize=9)
    ax.text(2.5,450,r"$\alpha$ + Fe$_3$C",fontsize=12)
    ax.text(0.45,1420,r"L+$\delta$",fontsize=7.5); ax.text(0.2,1440,"",fontsize=7); 
    ax.text(0.1,1545,"",fontsize=6)
    ax.text(0.9,1300,r"L + $\gamma$",fontsize=8,rotation=-35) if False else None
    ax.text(0.4,1560,"",fontsize=6)
    ax.annotate("ferrite",(0.01,600),(0.9,560),arrowprops=dict(arrowstyle="->",lw=0.7),fontsize=8)
    ax.text(6.55,1240,"cementite",fontsize=8,ha="right")
    # category brackets at bottom
    for (a,b,t) in ((0.022,0.76,"hypo-\neutectoid"),(0.76,2.14,"hyper-\neutectoid"),(2.14,4.30,"hypo-\neutectic"),(4.30,6.70,"hyper-\neutectic")):
        ax.annotate("",(a,150),(b,150),arrowprops=dict(arrowstyle="<->",lw=0.8)); ax.text((a+b)/2,60,t,fontsize=8,ha="center",va="bottom")
    ax.text(1.45,205,"steels",fontsize=9,ha="center",style="italic"); ax.text(4.5,205,"cast irons",fontsize=9,ha="center",style="italic")
    ax.plot([2.14,2.14],[150,1147],"k:",lw=0.6); ax.plot([4.30,4.30],[150,1147],"k:",lw=0.6)
    ax.plot([0.76,0.76],[150,727],"k:",lw=0.6)
    ax.set_xlim(0,6.9); ax.set_ylim(0,1650); ax.set_xlabel(r"Composition (wt% C)"); ax.set_ylabel("Temperature (deg C)")
    ax.set_xticks(range(0,8))
    save(fig,"4.4-03-fe-fe3c-diagram.png")

def fig4():
    fig,ax=plt.subplots(figsize=(7.0,5.2))
    d=fe_lines()
    sub={"A3":d["A3"],"Acm":d["Acm"],"a_solvus":d["a_solvus"],"gamma_sol":d["gamma_sol"],"eutectic":[(2.14,1147),(2.5,1147)],"eutectoid":[(0.022,727),(2.5,727)]}
    for k,v in sub.items():
        a=np.array(v); ax.plot(a[:,0],a[:,1],"k",lw=1.8)
    ax.plot([0,0.0178],[768,768],"k--",lw=1.1)
    ax.fill([0,0.76,2.14,2.14,0],[912,727,1147,1000,1000],color="#fdf0c8",alpha=.0)
    ax.text(0.25,880,r"$\gamma$",fontsize=0)
    ax.text(1.05,1010,r"Austenite ($\gamma$)",fontsize=12)
    ax.text(0.18,790,r"$\alpha+\gamma$",fontsize=9,rotation=-20)
    ax.text(1.55,770,r"$\gamma$ + Fe$_3$C",fontsize=11,rotation=0)
    ax.text(0.45,520,r"$\alpha$ + Fe$_3$C",fontsize=12)
    ax.text(0.0,560,"",fontsize=7)
    
    
    ax.text(0.30,845,"A3",fontsize=10,rotation=-34,color="#a00"); ax.text(1.5,1020,"Acm",fontsize=10,rotation=63,color="#a00")
    ax.text(2.0,732,"A1 727 deg C",fontsize=8.5)
    ax.text(0.0,935,"912",fontsize=8)
    # microstructure labels under
    ax.axvline(0.76,color="gray",lw=0.7,ls=":")
    ax.text(0.38,445,r"ferrite + pearlite",fontsize=8.5,ha="center",color="#036")
    ax.text(0.76,400,"100%\npearlite",fontsize=8.5,ha="center",color="#036")
    ax.text(1.5,430,"pearlite + proeutectoid\ncementite",fontsize=8.5,ha="center",color="#036")
    ax.set_xlim(0,2.5); ax.set_ylim(350,1200); ax.set_xlabel("Composition (wt% C)"); ax.set_ylabel("Temperature (deg C)")
    ax.annotate("0.022",(0.022,727),(0.14,640),arrowprops=dict(arrowstyle="->",lw=0.7),fontsize=8)
    ax.annotate("0.76",(0.76,727),(0.95,640),arrowprops=dict(arrowstyle="->",lw=0.7),fontsize=8)
    ax.annotate("2.14",(2.14,1147),(1.9,1170),arrowprops=dict(arrowstyle="->",lw=0.7),fontsize=8)
    ax.text(2.16,1155,"1147",fontsize=8)
    save(fig,"4.4-04-steel-corner-fe-fe3c.png")

# ---------- 5 microstructure schematics
def fig5():
    from scipy.spatial import Voronoi
    rng=np.random.default_rng(7)
    fig,axs=plt.subplots(1,3,figsize=(9.0,3.4))
    titles=["Hypoeutectoid (about 0.4 wt% C)\nferrite (white) + pearlite","Eutectoid (0.76 wt% C)\n100% pearlite","Hypereutectoid (about 1.2 wt% C)\npearlite + cementite network"]
    pts=rng.uniform(0,1,(34,2))
    # mirror points to bound
    allp=np.vstack([pts]+[pts+np.array([dx,dy]) for dx in(-1,0,1) for dy in(-1,0,1) if (dx,dy)!=(0,0)])
    vor=Voronoi(allp)
    for k,ax in enumerate(axs):
        for i in range(len(pts)):
            reg=vor.regions[vor.point_region[i]]
            if -1 in reg or not reg: continue
            poly=vor.vertices[reg]
            if k==0:
                pearl = (i%2==0) 
            else: pearl=True
            if k==0 and not pearl:
                ax.add_patch(Polygon(poly,closed=True,fc="white",ec="k",lw=0.8))
            else:
                ax.add_patch(Polygon(poly,closed=True,fc="#e8e8e8",ec="k" if k!=2 else "k",lw=0.8 if k!=2 else 2.6,hatch="||||" if True else None))
        ax.set_xlim(0,1); ax.set_ylim(0,1); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(titles[k],fontsize=8)
    plt.rcParams["hatch.linewidth"]=0.6
    fig.text(0.5,0.0,"Hatched grains: lamellar pearlite (alternating ferrite and Fe$_3$C plates). Schematic, not to scale; area fractions are set by the lever rule.",ha="center",fontsize=7.5)
    save(fig,"4.4-05-slow-cooled-microstructures.png")

# ---------- 6 cooling curves
def fig6():
    fig,axs=plt.subplots(1,3,figsize=(9.0,3.3),sharey=True)
    t=np.linspace(0,1,300)
    # pure metal
    ax=axs[0]; T=np.where(t<0.3,1.0-t*0.9,np.where(t<0.6,0.73,0.73-(t-0.6)*1.0)); ax.plot(t,T,"k",lw=1.6); ax.set_title("Pure metal\nF = 0 at the plateau",fontsize=8.5)
    ax.text(0.62,0.76,"freezing",fontsize=8); 
    ax=axs[1]; T=np.where(t<0.3,1.0-t*0.8,np.where(t<0.6,0.76-(t-0.3)*0.25,0.685-(t-0.6)*0.95)); ax.plot(t,T,"k",lw=1.6); ax.set_title("Alloy, solid solution\nslope change, no plateau",fontsize=8.5)
    ax.text(0.05,0.62,"L",fontsize=9); ax.text(0.38,0.64,"L+$\\alpha$",fontsize=9); ax.text(0.8,0.5,r"$\alpha$",fontsize=9)
    ax=axs[2]; T=np.where(t<0.3,1.0-t*0.9,np.where(t<0.7,0.73,0.73-(t-0.7)*1.0)); ax.plot(t,T,"k",lw=1.6); ax.set_title("Eutectic composition\nsingle plateau at the eutectic, F = 0",fontsize=8.5)
    for a in axs: a.set_xlabel("Time"); a.set_xticks([]); a.set_yticks([])
    axs[0].set_ylabel("Temperature")
    save(fig,"4.4-06-cooling-curves.png")

# ---------- TTT
def ttt_curves():
    Ts=np.linspace(250,725,400)
    ls=np.where(Ts>=540,4.5*((Ts-540)/187)**2*1.0,3.0*((540-Ts)/290)**1.5)   # log10 start time (s)
    ls=np.where(Ts>=540,4.5*((Ts-540)/187)**2,3.0*((540-Ts)/290)**1.5)
    lf=ls+1.4
    return Ts,ls,lf
def fig7():
    fig,ax=plt.subplots(figsize=(6.4,5.2))
    Ts,ls,lf=ttt_curves()
    ts=10**ls; tf=10**lf
    # shift so min start ~ 1 s (nose)
    ax.plot(ts,Ts,"k",lw=2); ax.plot(tf,Ts,"k",lw=2)
    ax.axhline(727,color="gray",lw=1); ax.text(0.15,735,"A1 = 727",fontsize=8)
    Ms=220; Mf=-50
    ax.axhline(Ms,color="r",lw=1.4); ax.axhline(Ms-60,color="r",lw=0.8,ls="--"); ax.axhline(Ms-110,color="r",lw=0.8,ls="--")
    ax.text(0.15,Ms+8,r"$M_s$ about 220",fontsize=8,color="r"); ax.text(0.15,Ms-52,"50% M",fontsize=7.5,color="r"); ax.text(0.15,Ms-102,"90% M",fontsize=7.5,color="r")
    ax.text(0.12,400,"Austenite\n(stable above A1)",fontsize=8.5)
    ax.text(0.15,60,"Martensite",fontsize=10,color="r")
    ax.text(3e3,600,"Pearlite",fontsize=10); ax.text(2e5,668,"coarse",fontsize=8,ha="center"); ax.text(150,555,"fine",fontsize=8)
    ax.text(3e3,330,"Bainite",fontsize=10); ax.text(2e4,415,"upper (feathery)",fontsize=7.5); ax.text(2e4,265,"lower (acicular)",fontsize=7.5)
    ax.annotate("nose, 540 deg C",(1,540),(0.12,610),arrowprops=dict(arrowstyle="->",lw=0.7),fontsize=7.5)
    ax.text(200,665,"austenite +\npearlite",fontsize=7.5,ha="center")
    ax.text(0.5,880,"",fontsize=6)
    ax.set_xscale("log"); ax.set_xlim(0.1,1e6); ax.set_ylim(0,800); ax.set_xlabel("Time (s), logarithmic"); ax.set_ylabel("Temperature (deg C)")
    save(fig,"4.4-07-ttt-eutectoid-steel.png")
def fig8():
    fig,ax=plt.subplots(figsize=(6.6,5.2))
    Ts,ls,lf=ttt_curves()
    # CCT: start curve displaced to the right and down
    ts=10**ls*3.0; Tc=Ts-25
    mask=Tc<727
    ax.plot(ts[mask],Tc[mask],"k",lw=2)
    ax.plot(10**lf[mask]*3.0,Tc[mask],"k",lw=2)
    ax.axhline(727,color="gray",lw=1); ax.axhline(215,color="r",lw=1.3)
    ax.text(0.15,222,"$M_s$",color="r",fontsize=9)
    # cooling curves T=727-R*t
    ax.text(0.12,735,"A1",fontsize=8)
    # drawn cooling paths as polylines on log time
    def path(pts,c,lab):
        a=np.array(pts); ax.plot(a[:,0],a[:,1],c,lw=1.8,label=lab)
    path([(0.8,727),(1.0,500),(1.1,300),(1.2,25)],"#c00000","water quench: martensite")
    path([(7,727),(9,560),(12,500),(2e2,25)],"#c07000","oil quench: martensite + some fine pearlite/bainite")
    path([(2e3,727),(2.5e3,560),(2.5e4,25)],"#1b8a3a","air cool (normalize): fine pearlite")
    path([(3e4,727),(3e5,300),(6e5,25)],"#2060c0","furnace cool (full anneal): coarse pearlite")
    ax.text(0.12,735,"A1",fontsize=8)
    ax.legend(loc="lower center",fontsize=7.5,bbox_to_anchor=(0.5,-0.42),ncol=1)
    ax.set_xscale("log"); ax.set_xlim(0.1,1e6); ax.set_ylim(0,800); ax.set_xlabel("Time (s), logarithmic"); ax.set_ylabel("Temperature (deg C)")
    save(fig,"4.4-08-cct-cooling-paths.png")
def fig9():
    # TTT with martempering and austempering paths
    fig,ax=plt.subplots(figsize=(6.4,5.2))
    Ts,ls,lf=ttt_curves(); ts=10**ls; tf=10**lf
    ax.plot(ts,Ts,"k",lw=2); ax.plot(tf,Ts,"k",lw=2); ax.axhline(727,color="gray"); ax.axhline(220,color="r",lw=1.3)
    ax.text(0.12,735,"A1",fontsize=8); ax.text(0.12,228,"$M_s$",color="r",fontsize=9)
    def path(pts,c,lab,xy):
        a=np.array(pts); ax.plot(a[:,0],a[:,1],c,lw=2); ax.text(xy[0],xy[1],lab,fontsize=8.5,color=c)
    path([(0.3,800),(0.3,727),(1.0,320),(3e3,320),(4e3,320),(1e5,320)],"#1b8a3a","austempering:\nquench to 320, hold\nuntil bainite is complete",(5e3,355))
    ax.annotate("",(3.5e3,30),(0.6,780),arrowprops=dict(arrowstyle="-",lw=0)) if False else None
    path([(0.3,800),(0.3,727),(1.0,260),(100,260),(100,20),(300,20)],"#2060c0","",(1,1))
    ax.text(1.3,95,"martempering: hold just\nabove $M_s$ to equalize,\nthen cool through $M_s$",fontsize=7.5,color="#2060c0")
    ax.text(0.12,25,"conventional\nquench",fontsize=7.5,color="#c00000"); ax.plot([0.3,0.5,0.7,0.9],[800,400,150,20],"#c00000",lw=1.6)
    ax.set_xscale("log"); ax.set_xlim(0.1,1e6); ax.set_ylim(0,850); ax.set_xlabel("Time (s), logarithmic"); ax.set_ylabel("Temperature (deg C)")
    save(fig,"4.4-09-martemper-austemper-paths.png")

# ---------- Jominy
def fig10():
    fig,axs=plt.subplots(1,2,figsize=(9.0,4.0),gridspec_kw={"width_ratios":[1,1.5]})
    ax=axs[0]
    ax.add_patch(plt.Rectangle((0.30,0.38),0.12,0.55,fc="#bbb",ec="k")); ax.text(0.48,0.72,"25 mm dia\n100 mm long\nbar",ha="left",va="center",fontsize=8)
    ax.add_patch(plt.Rectangle((0.22,0.30),0.28,0.06,fc="#aaa",ec="k")); ax.text(0.54,0.33,"orifice 12.5 mm",ha="left",va="center",fontsize=7.5)
    ax.annotate("",(0.36,0.375),(0.36,0.06),arrowprops=dict(arrowstyle="->",color="b",lw=2)); ax.text(0.42,0.13,"water jet, 24 deg C,\nfree height 65 mm",fontsize=8,color="b")
    ax.text(0.36,0.97,"austenitized bar placed in the fixture",ha="center",fontsize=7.5)
    ax.set_xlim(0,1); ax.set_ylim(0,1.02); ax.axis("off"); ax.set_title("Jominy end-quench (schematic)",fontsize=9)
    ax=axs[1]
    d=np.array([0,1.5,3,5,7.5,10,15,20,25,30,40,50])
    c={"1040":[56,52,45,38,33,31,29,27,26,25,23,21],"4140":[57,56,55,53,50,46,42,38,36,34,32,30],"4340":[58,58,58,57,57,56,55,54,53,52,50,49],"8640":[56,55,52,48,44,41,38,36,34,32,30,28]}
    for k,v in c.items(): ax.plot(d,v,"o-",ms=3,lw=1.4,label=k)
    ax.set_xlabel("Distance from quenched end (mm)"); ax.set_ylabel("Hardness (HRC)"); ax.set_ylim(15,65); ax.set_xlim(0,52)
    ax.axhline(50,color="gray",ls=":",lw=0.8); ax.text(40,50.8,"HRC 50 (about 50% martensite, 0.4 C)",fontsize=7,color="gray") if False else None
    ax.legend(fontsize=8); ax.set_title("Typical hardenability curves for 0.4 wt% C steels (schematic values)",fontsize=8.5)
    ax.grid(alpha=0.3)
    save(fig,"4.4-10-jominy-test-and-curves.png")

# ---------- heat-treatment temperature chart
def fig11():
    from matplotlib.patches import Patch
    fig,ax=plt.subplots(figsize=(7.4,5.4))
    A3=lambda c:912+(727-912)*c/0.76
    Acm=lambda c:727+(c-0.76)*(1147-727)/(2.14-0.76)
    ax.plot([0,0.76],[912,727],"k",lw=1.8); ax.plot([0.76,1.7],[727,Acm(1.7)],"k",lw=1.8); ax.plot([0.022,1.7],[727,727],"k",lw=1.8); ax.plot([0,0.022],[912,727],"k",lw=1.8)
    f=lambda x0,x1,lo,hi,c: ax.fill_between([x0,x1],[lo(x0),lo(x1)],[hi(x0),hi(x1)],color=c,alpha=0.6)
    f(0.1,0.76,lambda x:A3(x)+30,lambda x:A3(x)+50,"#f4a582"); f(0.76,1.7,lambda x:757,lambda x:777,"#f4a582")
    f(0.1,0.76,lambda x:A3(x)+55,lambda x:A3(x)+85,"#92c5de"); f(0.76,1.7,lambda x:Acm(x)+55,lambda x:Acm(x)+85,"#92c5de")
    f(0.1,1.7,lambda x:540,lambda x:650,"#b8e186"); f(0.1,1.7,lambda x:690,lambda x:710,"#fdb863")
    ax.text(0.30,A3(0.3)-35,"A3",fontsize=9,color="#a00",rotation=-30,ha="right"); ax.text(1.55,Acm(1.55)-40,"Acm",fontsize=9,color="#a00",rotation=47,ha="right")
    ax.text(0.03,935,"912",fontsize=8); ax.text(1.68,735,"A1 727",fontsize=8,ha="right")
    ax.legend(handles=[Patch(color="#f4a582",label="full anneal and hardening: A3 + 30 to 50 (hypo); A1 + 30 to 50 (hyper)"),Patch(color="#92c5de",label="normalizing: A3 or Acm + 55 to 85"),Patch(color="#b8e186",label="process anneal and stress relief (subcritical): about 540 to 650"),Patch(color="#fdb863",label="spheroidizing: just below A1, long hold")],loc="upper center",bbox_to_anchor=(0.5,-0.13),fontsize=7.5)
    ax.set_xlim(0,1.7); ax.set_ylim(450,1100)
    ax.set_xlabel("Composition (wt% C)"); ax.set_ylabel("Temperature (deg C)")
    save(fig,"4.4-11-heat-treatment-temperature-ranges.png")

# ---------- Avrami and nucleation
def fig12():
    fig,axs=plt.subplots(1,2,figsize=(9.0,3.6))
    ax=axs[0]
    r=np.linspace(0,6,300); g=1.0; dGv=1.0
    surf=4*np.pi*r**2*g; vol=-4/3*np.pi*r**3*dGv
    tot=surf+vol; rs=2*g/dGv; 
    ax.plot(r,surf,"b--",label=r"surface term $+4\pi r^2\gamma$"); ax.plot(r,vol,"g--",label=r"volume term $-\frac{4}{3}\pi r^3|\Delta G_v|$"); ax.plot(r,tot,"k",lw=2,label=r"$\Delta G$")
    ax.plot([rs],[16*np.pi/3],"ro"); ax.annotate(r"$r^*$, $\Delta G^*$",(rs,16*np.pi/3),(3.3,95),arrowprops=dict(arrowstyle="->"),fontsize=9)
    ax.set_ylim(-100,120); ax.axhline(0,color="gray",lw=0.7); ax.set_xlabel(r"Embryo radius $r$ (arbitrary units)"); ax.set_ylabel(r"Free energy change $\Delta G$"); ax.legend(fontsize=7.5,loc="lower left")
    ax.set_title("Homogeneous nucleation",fontsize=9)
    ax=axs[1]
    t=np.linspace(0,200,400)
    for n,k,c in ((1,0.03,"b"),(2,1e-4,"k"),(3,1.5e-6,"r"),(4,1e-8,"g")):
        ax.plot(t,1-np.exp(-k*t**n),c,label=f"n = {n}")
    ax.set_xlabel("Time"); ax.set_ylabel("Fraction transformed $y$"); ax.legend(fontsize=8); ax.set_title(r"Avrami: $y=1-\exp(-kt^n)$, sigmoidal",fontsize=9); ax.grid(alpha=.3)
    save(fig,"4.4-12-nucleation-and-avrami.png")

# ---------- tempering and hardness
def fig13():
    fig,axs=plt.subplots(1,2,figsize=(9.0,3.8))
    ax=axs[0]
    C=np.array([0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.2])
    mart=np.array([30,38,44,49,54,58,61,63,64,65,65.5,66])
    fp=np.array([5,8,12,16,19,22,24,26,28,30,31,33])  # rough pearlite-ish HRC
    ax.plot(C,mart,"r-o",ms=3,label="martensite (as quenched, 100%)"); ax.plot(C,fp,"b-o",ms=3,label="fine pearlite (approx.)")
    ax.set_xlabel("Carbon (wt%)"); ax.set_ylabel("Hardness (HRC), approximate"); ax.legend(fontsize=7.5); ax.grid(alpha=.3)
    ax.set_title("Hardness depends on carbon, not on alloy",fontsize=9)
    ax=axs[1]
    T=np.array([25,100,200,300,400,500,600,700]); h=np.array([64,63,60,54,48,42,35,28]); 
    ax.plot(T,h,"k-o",ms=3); ax.set_xlabel("Tempering temperature (deg C, 1 h)"); ax.set_ylabel("Hardness (HRC), approximate")
    ax.set_title("Tempering a 0.8 wt% C steel (typical trend)",fontsize=9); ax.grid(alpha=.3)
    ax.set_ylim(20,68)
    ax.axvspan(260,370,color="orange",alpha=0.25); ax.text(315,25,"tempered-martensite\nembrittlement",fontsize=6.5,ha="center")
    save(fig,"4.4-13-hardness-carbon-and-tempering.png")

# ---------- precipitation hardening
def fig14():
    fig,axs=plt.subplots(1,2,figsize=(9.2,4.0),gridspec_kw={"width_ratios":[1.15,1]})
    ax=axs[0]
    ax.plot([0,5.65,33],[660,548,548],"k",lw=1.8)  # liquidus-ish left
    xs=np.array([0,5.65,33,54.1]); 
    ax.plot([5.65,33],[548,548],"k",lw=1.8)
    ax.plot([0,5.65],[660,548],"k",lw=1.8) 
    ax.plot([5.65,5,4,3,2,1,0.1],[548,500,440,380,320,260,100],"k",lw=1.8)  # solvus
    ax.plot([0,0],[0,660],"k",lw=1.8)
    ax.plot([54.1,54.1],[100,590],"k",lw=1.8); ax.plot([33,54.1],[548,590],"k",lw=1.8) if False else None
    ax.plot([5.65,33],[600,548],"k",lw=0) 
    ax.plot([0,33],[660,548],"k",lw=0)
    # liquidus from Al (660) down to eutectic 33 at 548
    ax.plot(np.linspace(0,33,30),660-112*(np.linspace(0,33,30)/33)**0.9,"k",lw=1.8)
    ax.plot([33,54.1],[548,590],"k",lw=1.8)
    ax.text(1.5,590,r"L",fontsize=0)
    ax.text(10,630,"L",fontsize=10); ax.text(0.3,440,r"$\alpha$",fontsize=11); ax.text(20,420,r"$\alpha+\theta$ (CuAl$_2$)",fontsize=10)
    ax.text(6.5,555,r"$\alpha$+L",fontsize=0)
    ax.axvline(4,color="b",ls=":",lw=1); ax.text(4.4,230,"4 wt% Cu\nalloy",color="b",fontsize=8)
    ax.annotate("solution treat\n(about 500-540)",(4,515),(14,500),arrowprops=dict(arrowstyle="->",color="r"),fontsize=8,color="r")
    ax.annotate("age (130-190)",(4,160),(14,200),arrowprops=dict(arrowstyle="->",color="g"),fontsize=8,color="g")
    ax.text(1.2,100,"max solubility 5.65 wt% Cu at 548",fontsize=7)
    ax.set_xlim(0,54); ax.set_ylim(0,700); ax.set_xlabel("Composition (wt% Cu)"); ax.set_ylabel("Temperature (deg C)")
    ax.set_title("Al-rich end of Al-Cu (schematic)",fontsize=9)
    ax=axs[1]
    t=np.logspace(-1,3,300)
    def hv(t,rate,peak,over): 
        x=np.log10(t)
        return 60+peak*np.exp(-((x-np.log10(rate))**2)/(2*0.55**2))
    for T,rate,pk,c in ((130,200,70,"b"),(190,10,60,"g"),(260,0.6,35,"r")):
        ax.plot(t,hv(t,rate,pk,1),c,label=f"{T} deg C")
    ax.axhline(60,color="gray",ls=":"); ax.text(0.12,62,"as-quenched (solution treated)",fontsize=7)
    ax.set_xscale("log"); ax.set_xlabel("Aging time (h), logarithmic"); ax.set_ylabel("Hardness (relative)"); ax.legend(fontsize=8)
    ax.set_title("Aging curves: higher T peaks sooner, lower peak, then overages",fontsize=8.5)
    save(fig,"4.4-14-precipitation-hardening.png")

# ---------- quench severity and cooling stages
def fig15():
    fig,axs=plt.subplots(1,2,figsize=(9.0,3.6))
    ax=axs[0]
    t=np.linspace(0,1,300)
    T=800*np.exp(-5*t)
    for H,c,lab in ((0.3,"#8a6d00","oil, quiet (H about 0.3)"),(1.0,"#1f5fbf","water, quiet (H about 1)"),(2.0,"#7a1fa2","brine, quiet (H about 2)")):
        ax.plot(t*60/np.sqrt(H)**0.0,25+775*np.exp(-2.2*H*t*4),c,label=lab)
    ax.plot(t*60,25+775*np.exp(-0.03*t*60*0.2),"k",ls="--",label="still air (H = 0.02)")
    ax.set_xlabel("Time (s)"); ax.set_ylabel("Part temperature (deg C)"); ax.legend(fontsize=7); ax.set_title("Cooling of a small part: higher H cools faster (schematic)",fontsize=8.5)
    ax=axs[1]
    ax.axis("off"); ax.set_xlim(0,1); ax.set_ylim(0,1)
    ax.set_title("Three stages of a liquid quench",fontsize=9)
    rows=[("A. Vapor blanket","slow: gas film insulates the part;\nsurface cools by radiation and conduction through vapor"),("B. Nucleate boiling","fastest: bubbles leave the surface,\ncarrying latent heat; maximum rate here"),("C. Liquid cooling","slow again: convection and conduction\nthrough liquid once the surface is below boiling")]
    for i,(a,b) in enumerate(rows):
        y=0.82-i*0.3; ax.add_patch(plt.Rectangle((0.02,y-0.1),0.96,0.22,fc="#eef3f8",ec="k",lw=0.6)); ax.text(0.04,y+0.05,a,fontsize=8.5,weight="bold",va="center"); ax.text(0.04,y-0.04,b,fontsize=7.5,va="center")
    save(fig,"4.4-15-quench-media-and-stages.png")

# ---------- case hardening profiles
def fig16():
    fig,ax=plt.subplots(figsize=(6.0,3.8))
    d=np.linspace(0,2.5,200)
    from scipy.special import erf
    c0,cs=0.20,1.0; D=1.0
    for th,c,lab in ((0.5,"b","short"),(1.0,"g","medium"),(2.0,"r","long")):
        ax.plot(d,cs-(cs-c0)*erf(d/(2*np.sqrt(th*0.15))),c,label=f"{lab} carburizing time")
    ax.axhline(0.4,color="gray",ls=":"); ax.text(1.9,0.42,"0.40 wt% C (effective case limit)",fontsize=7,ha="right")
    ax.set_xlabel("Depth below surface (mm)"); ax.set_ylabel("Carbon (wt%)"); ax.legend(fontsize=8); ax.set_ylim(0,1.1)
    ax.set_title("Carbon profile after carburizing a 0.20 wt% C steel (schematic)",fontsize=8.5)
    save(fig,"4.4-16-carburized-case-profile.png")

for f in (fig1,fig2,fig3,fig4,fig5,fig6,fig7,fig8,fig9,fig10,fig11,fig12,fig13,fig14,fig15,fig16): f()
print("done")
