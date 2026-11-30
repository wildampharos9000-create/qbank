import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch, Wedge, Arc, Ellipse
OUT="/home/user/qbank/_CONTEXT/cloud-results/packs-materials-science/Materials Science and Engineering/Images/"
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"figure.dpi":110})
def save(fig,name):
    fig.savefig(OUT+name,dpi=130,bbox_inches="tight",facecolor="white"); plt.close(fig)
def arrow(ax,a,b,c="k",lw=1.5,ms=12,**k):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=ms,color=c,lw=lw,**k))
def bez(p0,p1,p2,n=60):
    t=np.linspace(0,1,n)[:,None]; p0,p1,p2=map(np.array,(p0,p1,p2))
    q=(1-t)**2*p0+2*(1-t)*t*p1+t**2*p2; return q[:,0],q[:,1]
