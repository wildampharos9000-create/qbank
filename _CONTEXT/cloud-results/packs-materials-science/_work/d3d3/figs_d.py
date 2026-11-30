from common import *
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
# 13 slip and dislocation glide
fig=plt.figure(figsize=(12,7.4))
gs=fig.add_gridspec(2,3,height_ratios=[1,0.85])
ax=fig.add_subplot(gs[0,0]); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(a) slip: one block shifts by $b$",fontsize=10)
for i in range(6):
    for j in range(6):
        sh=0.0 if j<3 else 1.0
        ax.add_patch(Circle((i+sh,j),0.3,fc="#9bc" if j<3 else "#e9a",ec="k",lw=.6))
ax.plot([-0.5,7.5],[2.5,2.5],"r--"); ax.text(-1.0,2.5,"slip\nplane",color="r",fontsize=8,ha="right",va="center")
arrow(ax,(-0.8,4.8),(0.2,4.8),c="r"); ax.text(-1.4,5.3,"$\\tau$",color="r")
ax.annotate("",(6.5,3.0),(5.5,3.0),arrowprops=dict(arrowstyle="<->",color="r")); ax.text(6.0,3.35,"$b$",color="r",ha="center")
ax.set_xlim(-2.2,8); ax.set_ylim(-1,6)
ax=fig.add_subplot(gs[0,1:]); 
G=48e3
ax.bar([0,1],[G/30,0.48],color=["#d77","#7b7"],width=0.5); ax.set_yscale("log"); ax.set_xticks([0,1]); ax.set_xticklabels(["theoretical shear strength\n$\\approx G/30$","measured $\\tau_{crss}$ of copper"])
ax.set_ylabel("shear stress (MPa)"); ax.set_title("(c) copper, $G$ = 48 GPa: perfect-lattice shear against the measured value",fontsize=10)
ax.text(0,G/30*1.3,"1600",ha="center"); ax.text(1,0.48*1.3,"0.48",ha="center"); ax.set_ylim(0.2,6000)
for k,xd in enumerate((2.0,4.0,6.0)):
    ax=fig.add_subplot(gs[1,k]); ax.set_aspect("equal"); ax.axis("off")
    for j in range(-3,3):
        for i in range(-1,9):
            x=i+0.0; s_=1.0*(0.5-np.arctan((x-xd)/0.7)/np.pi); dx=s_/2 if j>=0 else -s_/2
            ax.add_patch(Circle((x+dx,j+(0.5 if j>=0 else 0.0)*1.0),0.3,fc="#e9a" if j>=0 else "#9bc",ec="k",lw=.5))
    ax.plot([-1.5,9.5],[0.25,0.25],"r:",lw=0.8)
    ax.annotate("core",(xd,0.25),(xd,4.3),ha="center",fontsize=9,arrowprops=dict(arrowstyle="->"))
    ax.set_xlim(-1.5,9.5); ax.set_ylim(-3.6,5.0); ax.set_title("(b%d) dislocation core at x = %d"%(k+1,xd),fontsize=9)
fig.text(0.5,0.02,"Bonds break and re-form one row at a time as the core moves along the slip plane, so the stress needed is far below that of shearing the whole plane.",ha="center",fontsize=9)
save(fig,"4.3-13-slip-and-dislocation-glide.png")

# 14 slip systems
fig=plt.figure(figsize=(13,4.2))
def cube(ax):
    import itertools
    pts=np.array(list(itertools.product((0,1),repeat=3)))
    for a in pts:
        for b in pts:
            if np.sum(abs(a-b))==1 and tuple(a)<tuple(b): ax.plot(*zip(a,b),"k",lw=.8)
def setup(ax,t):
    ax.set_title(t,fontsize=10); ax.set_axis_off(); ax.set_box_aspect((1,1,1)); ax.view_init(25,45)
ax=fig.add_subplot(1,3,1,projection="3d"); cube(ax); setup(ax,"FCC: {111} plane, <110> direction\n4 planes x 3 = 12 systems")
ax.add_collection3d(Poly3DCollection([[(1,0,0),(0,1,0),(0,0,1)]],alpha=0.5,fc="#e88",ec="r"))
ax.quiver(1,0,0,-1,1,0,color="b",lw=2,arrow_length_ratio=0.15); ax.text(0.5,0.6,-0.1,"[$\\bar{1}$10]",color="b")
ax.text(0.15,0.15,0.75,"(111)",color="r")
ax=fig.add_subplot(1,3,2,projection="3d"); cube(ax); setup(ax,"BCC: {110} plane, <111> direction\n(also {112}, {123}): 48 systems")
ax.add_collection3d(Poly3DCollection([[(1,0,0),(0,1,0),(0,1,1),(1,0,1)]],alpha=0.5,fc="#e88",ec="r"))
ax.quiver(1,0,0,-1,1,1,color="b",lw=2,arrow_length_ratio=0.12); ax.text(0.0,0.9,1.05,"[$\\bar{1}$11]",color="b")
ax.text(0.5,0.4,0.1,"(110)",color="r")
ax=fig.add_subplot(1,3,3,projection="3d"); setup(ax,"HCP: basal (0001), <11$\\bar{2}$0>\nonly 3 systems at room temperature")
ang=np.radians(np.arange(0,360,60)); hx=np.cos(ang); hy=np.sin(ang); c=1.63
top=[(hx[i],hy[i],c/2) for i in range(6)]; bot=[(hx[i],hy[i],-c/2) for i in range(6)]
for i in range(6): ax.plot(*zip(top[i],top[(i+1)%6]),"k",lw=.8); ax.plot(*zip(bot[i],bot[(i+1)%6]),"k",lw=.8); ax.plot(*zip(top[i],bot[i]),"k",lw=.8)
ax.add_collection3d(Poly3DCollection([top],alpha=0.5,fc="#e88",ec="r"))
ax.quiver(hx[3],hy[3],c/2,2,0,0,color="b",lw=2,arrow_length_ratio=0.12) if False else ax.quiver(-1,0,c/2,1,0,0,color="b",lw=2,arrow_length_ratio=0.15)
ax.text(-0.6,0.4,c/2+0.35,"[11$\\bar{2}$0]",color="b"); ax.text(0.1,-0.7,c/2+0.2,"(0001)",color="r")
ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.2,1.2); ax.set_zlim(-1,1)
save(fig,"4.3-14-slip-systems.png")
