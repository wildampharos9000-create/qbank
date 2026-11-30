import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch, Wedge, Arc
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
OUT="/home/user/qbank/_CONTEXT/cloud-results/packs-materials-science/Materials Science and Engineering/Images/"
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"figure.dpi":110})
def save(fig,name):
    fig.savefig(OUT+name,dpi=130,bbox_inches="tight",facecolor="white"); plt.close(fig)
def arrow(ax,a,b,c="k",lw=1.5,**k):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=12,color=c,lw=lw,**k))

# 01 engineering vs true curve
K,n=900,0.22
e=np.linspace(0,0.40,400)
# build eng curve: elastic to yield 350, then power law
E=207e3; sy=350
et_y=sy/E
eT=np.linspace(et_y,np.log(1.40),400)
sT=K*eT**n
# blend: for strain < ~0.002 elastic
eT_el=np.linspace(0,et_y,30); sT_el=E*eT_el
eT_all=np.concatenate([eT_el,eT]); sT_all=np.concatenate([sT_el,np.maximum(sT,0)])
# ensure continuity: scale plastic so starts at sy
sT_all[30:]=sT_all[30:]*(sy/sT_all[30])**0 
e_eng=np.exp(eT_all)-1; s_eng=sT_all/np.exp(eT_all)
neck=n; i_n=np.argmin(abs(eT_all-neck))
fig,ax=plt.subplots(figsize=(7.2,4.6))
ax.plot(e_eng[:i_n+1]*100,s_eng[:i_n+1],"b",lw=2,label="engineering curve")
ax.plot(e_eng[i_n:]*100,s_eng[i_n:]*0+np.nan,"b")
# post-neck engineering decline schematic
en=e_eng[i_n]; sn=s_eng[i_n]
ef=0.34
xx=np.linspace(en,ef,50); yy=sn-(sn-390)*((xx-en)/(ef-en))**2
ax.plot(xx*100,yy,"b",lw=2)
ax.plot(e_eng[:i_n+1]*100,sT_all[:i_n+1],"r--",lw=1.8,label="true stress, true strain plotted at e")
# true curve through neck up to fracture (schematic steepening)
ax.plot([en*100,ef*100],[sT_all[i_n],sT_all[i_n]+190],"r--",lw=1.8)
ax.annotate("UTS (engineering)\nneck begins",(en*100,sn),(en*100-8,sn+190),arrowprops=dict(arrowstyle="->"),ha="center")
ax.annotate("fracture, engineering",(ef*100,390),(ef*100-5,250),arrowprops=dict(arrowstyle="->"),ha="center")
ax.annotate("fracture, true",(ef*100,sT_all[i_n]+190),(ef*100-12,sT_all[i_n]+250),arrowprops=dict(arrowstyle="->"),ha="center")
ax.axhline(sy,color="gray",lw=.6,ls=":"); ax.text(1,sy+15,"yield 350 MPa",color="gray")
ax.set_xlabel("strain (percent, e or $\\varepsilon$ in the same axis)"); ax.set_ylabel("stress (MPa)")
ax.set_ylim(0,1000); ax.set_xlim(0,40); ax.legend(loc="lower right",frameon=False)
ax.set_title("Engineering and true stress-strain curves of a ductile steel (schematic)")
save(fig,"4.3-01-engineering-vs-true-curve.png")

# 02 comparison of material curves
fig,ax=plt.subplots(figsize=(7.2,4.4))
def crv(E,sy,uts,ef,n_=0.2,col="k",lab=""):
    e1=sy/E; x=[0,e1]; y=[0,sy]
    xs=np.linspace(e1,ef*0.9,40); ys=sy+(uts-sy)*(1-(1-(xs-e1)/(ef*0.9-e1))**2)
    xx=np.concatenate([x,xs]); yy=np.concatenate([y,ys])
    xe=np.linspace(ef*0.9,ef,20); ye=uts-(uts-0.8*uts)*((xe-ef*.9)/(ef*.1))**2*0+ (uts*(0.82+0.18*(1-((xe-ef*.9)/(ef*.1)))))
    ax.plot(np.concatenate([xx,xe])*100,np.concatenate([yy,ye]),col,lw=2,label=lab)
crv(207e3,350,520,0.28,col="b",lab="low-carbon steel (ductile)")
crv(70e3,300,380,0.15,col="g",lab="aluminium alloy")
ax.plot([0,0.30,0.31],[0,150,150],"r",lw=2); 
x=np.linspace(0,0.6,30); ax.plot(x,np.minimum(120*x/0.3*1.0,400)*0+ 250*(x/0.6)*(1+0.0),"m",lw=2)
ax.plot([0,0.0],[0,0],"k")
ax.plot([0,0.1],[0,70],"c",lw=2)
ax.text(31,450,"low-carbon steel",color="b"); ax.text(15.5,380,"Al alloy",color="g")
ax.text(1,320,"cast iron\n(brittle, no yield)",color="m"); ax.text(0.5,80,"glass\n(straight line,\nsudden break)",color="c")
ax.set_xlabel("strain (percent)"); ax.set_ylabel("engineering stress (MPa)"); ax.set_xlim(0,35); ax.set_ylim(0,600)
ax.set_title("Shapes of the tensile curve for four classes of material (schematic)")
save(fig,"4.3-02-material-curve-shapes.png")
