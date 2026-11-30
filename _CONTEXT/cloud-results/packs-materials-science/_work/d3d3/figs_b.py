from common import *
# 03 indenters
fig,axs=plt.subplots(1,4,figsize=(13,3.8))
ax=axs[0]; ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Brinell: ball, diameter $D$",fontsize=10)
ax.add_patch(Rectangle((-3,-1.2),6,1.2,fc="#ddd",ec="k"))
th=np.linspace(0,2*np.pi,200); 
ax.add_patch(Wedge((0,2.0+0.0),2.0,0,360,fc="#9bc",ec="k"))
ax.add_patch(Polygon([[-1.0,0],[1.0,0],[0,-0.27]],fc="w",ec="k",lw=0))
ax.plot([-1.0,1.0],[0,0],"r",lw=2); ax.annotate("",(1.0,-0.6),(-1.0,-0.6),arrowprops=dict(arrowstyle="<->",color="r")); ax.text(0,-0.95,"$d$",color="r",ha="center")
arrow(ax,(0,5.2),(0,4.15)); ax.text(0.2,4.8,"$P$"); ax.text(1.3,3.0,"$D$",rotation=0)
ax.set_xlim(-3,3); ax.set_ylim(-1.5,5.5)
# Vickers
ax=axs[1]; ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Vickers: square pyramid, 136$^\\circ$",fontsize=10)
ax.add_patch(Polygon([[-1.6,3],[1.6,3],[0,0]],fc="#9bc",ec="k"))
ax.annotate("",(1.6,3.3),(-1.6,3.3),arrowprops=dict(arrowstyle="-"))
ax.text(0,1.8,"136$^\\circ$",ha="center")
ax.add_patch(Polygon([[-1.2,-0.6],[0,-1.8],[1.2,-0.6],[0,0.6]],fc="w",ec="k"))
ax.plot([-1.2,1.2],[-0.6,-0.6],"r"); ax.plot([0,0],[-1.8,0.6],"r")
ax.text(1.35,-0.6,"$d_1$",color="r",va="center"); ax.text(0.1,-2.2,"$d_2$",color="r")
ax.text(-3.0,-1.3,"plan view of\nindentation",fontsize=8)
ax.set_xlim(-3.3,3); ax.set_ylim(-2.6,4)
# Knoop
ax=axs[2]; ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Knoop: rhombic, 172.5$^\\circ$ / 130$^\\circ$",fontsize=10)
ax.add_patch(Polygon([[-3,0],[0,0.43],[3,0],[0,-0.43]],fc="#9bc",ec="k"))
ax.annotate("",(3,-0.9),(-3,-0.9),arrowprops=dict(arrowstyle="<->",color="r")); ax.text(0,-1.4,"long diagonal $L$ (read)",color="r",ha="center")
ax.text(0,1.0,"long : short diagonal = 7 : 1",ha="center"); ax.text(0,1.7,"plan view of indentation",ha="center",fontsize=8)
ax.set_xlim(-3.6,3.6); ax.set_ylim(-2,2.4)
# Rockwell
ax=axs[3]; ax.set_axis_off(); ax.set_title("Rockwell: depth difference $t$",fontsize=10)
for i,(x0,lab) in enumerate([(0,"1. minor\nload 10 kgf\n(zero)"),(2.2,"2. major\nload added"),(4.4,"3. major\nremoved: read\n$t$")]):
    ax.add_patch(Rectangle((x0,0),1.8,1.0,fc="#ddd",ec="k"))
    d=[0.15,0.55,0.35][i]
    ax.add_patch(Polygon([[x0+0.9-0.25-d*.3,1.0-d+0.0],[x0+0.9+0.25+d*.3,1.0-d],[x0+0.9,1.0-d+0.0]],fc="w",ec="w",lw=0))
    ax.add_patch(Polygon([[x0+0.9-0.45,1.0+0.9-d],[x0+0.9+0.45,1.0+0.9-d],[x0+0.9,1.0-d]],fc="#9bc",ec="k"))
    ax.text(x0+0.9,2.3,lab,ha="center",fontsize=8)
ax.annotate("",(5.9,0.65),(5.9,0.85),arrowprops=dict(arrowstyle="<->",color="r")); ax.text(6.05,0.55,"$t$",color="r")
ax.set_xlim(-0.3,6.5); ax.set_ylim(-0.3,3.5)
save(fig,"4.3-03-hardness-indenters.png")

# 04 HB vs UTS
fig,ax=plt.subplots(figsize=(6.6,4.2))
hb=np.linspace(100,500,50); ax.plot(hb,3.45*hb,"b",lw=2,label="steels: UTS (MPa) $\\approx$ 3.45 HB")
ax.plot(hb,3.45*hb*0.97*0+3.45*hb*1.0*0+ (hb*3.0),"g--",lw=1.5,label="brass and cast iron fall below (about 3.1 HB, schematic)")
ax2=ax.twinx(); ax2.spines["right"].set_visible(True)
ax2.set_ylim(np.array(ax.get_ylim())*0.14504); ax.set_xlim(100,500); ax.set_ylim(300,1800)
ax2.set_ylim(300*0.14504,1800*0.14504); ax2.set_ylabel("UTS (ksi)")
ax.set_xlabel("Brinell hardness number HB"); ax.set_ylabel("ultimate tensile strength (MPa)")
ax.annotate("HB 207 gives 713 MPa\n(Worked Example 4)",(206.5,712.5),(250,450),arrowprops=dict(arrowstyle="->"))
ax.legend(loc="upper left",frameon=False,fontsize=9); ax.set_title("Hardness as a predictor of tensile strength in steel",fontsize=10)
save(fig,"4.3-04-hardness-tensile-strength.png")

# 05 Charpy / Izod
fig,axs=plt.subplots(1,2,figsize=(11,4.6),gridspec_kw={"width_ratios":[1.25,1]})
ax=axs[0]; ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Pendulum machine",fontsize=10)
piv=np.array([0,5.0]); Lr=4.0
def pos(a): return piv+Lr*np.array([np.sin(np.radians(a)),-np.cos(np.radians(a))])
for a,al,ls in ((-140,0.4,"--"),(0,1,"-"),(100,0.4,"--")):
    pt=pos(a); ax.plot([piv[0],pt[0]],[piv[1],pt[1]],"k",ls=ls,lw=1.5,alpha=al)
    ax.add_patch(Circle(pt,0.35,fc="#9bc" if a!=0 else "#468",ec="k",alpha=al))
ax.plot(*piv,"ko"); ax.add_patch(Rectangle((-0.5,0.7),1.0,0.5,fc="#ddd",ec="k"))
ax.add_patch(Rectangle((-0.7,0.35),0.4,0.35,fc="gray")); ax.add_patch(Rectangle((0.3,0.35),0.4,0.35,fc="gray"))
ax.text(-3.9,3.9,"start, angle $\\alpha$",fontsize=9); ax.text(3.0,4.0,"end of swing, $\\beta$",fontsize=9)
ax.add_patch(Arc(piv,2.4,2.4,theta1=-90-0,theta2=-90+0.01,color="r"))
ax.add_patch(Arc(piv,2.2,2.2,theta1=-90-50,theta2=-90,color="r")); ax.text(-1.3,3.1,"$\\alpha$ (from vertical)",color="r",fontsize=8,ha="center")
ax.text(0.2,-0.2,"specimen on anvils",ha="center",fontsize=9)
ax.text(0,6.2,"$E_{\\text{abs}}=mgL(\\cos\\beta-\\cos\\alpha)$",ha="center",fontsize=11)
ax.set_xlim(-5,5); ax.set_ylim(-0.6,6.6)
ax=axs[1]; ax.set_aspect("equal"); ax.axis("off"); ax.set_title("Specimen mounting",fontsize=10)
# Charpy: simply supported
ax.add_patch(Rectangle((0,3.0),5.5,1.0,fc="#ddd",ec="k"))
ax.add_patch(Polygon([[2.5,3.0],[3.0,3.0+0.2],[2.75,3.0-0.0]],fc="w",ec="k"))
ax.add_patch(Polygon([[2.5,4.0],[3.0,4.0],[2.75,3.6]],fc="w",ec="k"))
ax.add_patch(Polygon([[0.6,3.0],[1.0,3.0],[0.8,2.6]],fc="gray")); ax.add_patch(Polygon([[4.5,3.0],[4.9,3.0],[4.7,2.6]],fc="gray"))
arrow(ax,(2.75,5.2),(2.75,4.1)); ax.text(2.95,4.8,"hammer (striking the face opposite the notch)",fontsize=8)
ax.text(2.75,2.0,"Charpy: simple beam, 10 x 10 x 55 mm,\nV-notch 2 mm deep, 45$^\\circ$",ha="center",fontsize=9)
# Izod: cantilever
ax.add_patch(Rectangle((1.5,-3.5),1.0,3.0,fc="#ddd",ec="k")); ax.add_patch(Rectangle((0.5,-3.8),3.0,1.3,fc="gray",alpha=0.5))
ax.add_patch(Rectangle((0.5,-3.8),3.0,1.3,fc="none",ec="k"))
ax.annotate("",(3.9,-2.5),(3.0,-2.5),arrowprops=dict(arrowstyle="-|>")); ax.text(3.9,-2.55,"hammer\n(above notch, notch\nfaces the hammer)",fontsize=8)
ax.text(2.0,-4.5,"Izod: cantilever, notch 45$^\\circ$,\nclamped vertically",ha="center",fontsize=9)
ax.set_xlim(-0.5,7); ax.set_ylim(-5.2,5.8)
save(fig,"4.3-05-charpy-izod-test.png")

# 06 DBTT
fig,ax=plt.subplots(figsize=(7.2,4.4))
T=np.linspace(-200,200,300)
sig=lambda T,Tm,w:1/(1+np.exp(-(T-Tm)/w))
ax.plot(T,20+160*sig(T,-5,25),"b",lw=2,label="low-strength BCC steel")
ax.plot(T,15+60*sig(T,50,35),"m",lw=2,label="high-strength steel (no sharp transition)")
ax.plot(T,np.full_like(T,170)-T*0.03,"g",lw=2,label="FCC metals (Cu, Al, austenitic stainless)")
ax.axvline(-5,color="b",ls=":"); ax.text(-3,5,"DBTT\n(mid-energy)",color="b",fontsize=8)
ax.text(-190,25,"cleavage\n(brittle)",fontsize=9); ax.text(100,188,"ductile (dimples)",fontsize=9,color="b")
ax.set_xlabel("temperature ($^\\circ$C)"); ax.set_ylabel("absorbed impact energy (J)"); ax.set_ylim(0,205)
ax.legend(loc="center left",frameon=False,fontsize=9,bbox_to_anchor=(0.02,0.52)); ax.set_title("Impact energy against temperature (schematic)",fontsize=10)
save(fig,"4.3-06-dbtt-curves.png")

# 07 fracture modes
fig,axs=plt.subplots(1,5,figsize=(13,3.8))
for ax in axs: ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2,2); ax.set_ylim(-3.2,3.2)
def bar(ax,w_top=1.0,neck=0.0):
    pass
# (a) necking
ax=axs[0]; y=np.linspace(-3,3,100); w=1-0.35*np.exp(-(y/1.0)**2); ax.fill_betweenx(y,-w,w,fc="#9bc",ec="k"); ax.set_title("(a) necking",fontsize=10)
ax=axs[1]; w=1-0.5*np.exp(-(y/0.9)**2); ax.fill_betweenx(y,-w,w,fc="#9bc",ec="k")
ax.add_patch(Ellipse((0,0),0.8,0.25,fc="w",ec="r",ls="--")); ax.text(0,-1.0,"voids\nin neck",ha="center",fontsize=8,color="r"); ax.set_title("(b) void formation",fontsize=10)
ax=axs[2]; w=1-0.5*np.exp(-(y/0.9)**2)
ax.fill_betweenx(y,-w,w,fc="#9bc",ec="k"); ax.fill_between(np.linspace(-0.5,0.5,20),-0.1,0.1,fc="w"); ax.set_title("(c) crack grows\nacross the core",fontsize=10)
ax=axs[3]
yt=np.linspace(0.0,3,50); wt=1-0.5*np.exp(-(yt/0.9)**2)
top_w=lambda yy:1-0.5*np.exp(-(yy/0.9)**2)
xs=np.linspace(-0.5,0.5,40)
# cup (bottom piece) with cone shear lips
ax.fill([-0.5,-0.9,-1.0,1.0,0.9,0.5,0.0],[ -0.1,-0.9,-3,-3,-0.9,-0.1,0.1],fc="#9bc",ec="k")
ax.fill([-0.5,-0.9,-1.0,1.0,0.9,0.5,0.0],[0.5,1.3,3.2,3.2,1.3,0.5,0.3],fc="#9bc",ec="k")
ax.annotate("shear lip\n45$^\\circ$",(0.8,1.0),(1.2,2.4),fontsize=8,arrowprops=dict(arrowstyle="->")); ax.set_title("(d) shear lips\nform: cup and cone",fontsize=10)
ax=axs[4]
ax.fill([-1,1,1,-1],[-3,-3,-0.12,-0.12],fc="#9bc",ec="k"); ax.fill([-1,1,1,-1],[3,3,0.12,0.12],fc="#9bc",ec="k")
for k in range(-4,5):
    ax.plot([k*0.2,k*0.2+0.0],[-0.12,0.12],"w",lw=0)
ax.set_title("brittle: flat, no neck",fontsize=10)
ax.text(0,0,"cleavage face\n(chevron marks\npoint to origin)",fontsize=8,ha="center",va="center")
save(fig,"4.3-07-fracture-modes.png")
