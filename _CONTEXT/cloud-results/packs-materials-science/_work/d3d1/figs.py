import numpy as np, math, itertools
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
OUT="/home/user/qbank/_CONTEXT/cloud-results/packs-materials-science/Materials Science and Engineering/Images/"
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def save(f,n): f.savefig(OUT+n,dpi=150,bbox_inches='tight'); plt.close(f)

# 01 bond energy and force
r=np.linspace(0.17,0.6,600); A,B,n=1.436,7.32e-6,8
E=-A/r+B/r**n; F=A/r**2-n*B/r**(n+1)  # dE/dr
r0=(n*B/A)**(1/(n-1)); E0=-A/r0+B/r0**n
fig,ax=plt.subplots(2,1,figsize=(6,6.2),sharex=True)
ax[0].plot(r,E,'b'); ax[0].plot(r,-A/r,'g--',lw=1); ax[0].plot(r,B/r**n,'r--',lw=1)
ax[0].set_ylim(-9,6); ax[0].axhline(0,color='k',lw=.6)
ax[0].plot([r0],[E0],'ko'); ax[0].annotate(r'$r_0$, $E_0$ = %.2f eV'%E0,(r0,E0),(0.33,-5.5),arrowprops=dict(arrowstyle='->'))
ax[0].text(0.36,-6.6,'attraction $-A/r$',color='g'); ax[0].text(0.26,3.5,r'repulsion $B/r^n$',color='r'); ax[0].text(0.43,0.8,'net energy $E(r)$',color='b')
ax[0].set_ylabel('bond energy E (eV)')
ax[1].plot(r,F,'b'); ax[1].axhline(0,color='k',lw=.6); ax[1].set_ylim(-20,40)
ax[1].plot([r0],[0],'ko'); ax[1].annotate('F = 0 at $r_0$\nslope here = stiffness',(r0,0),(0.35,20),arrowprops=dict(arrowstyle='->'))
ax[1].set_xlabel('interatomic separation r (nm)'); ax[1].set_ylabel('force F = dE/dr (eV/nm)')
ax[1].text(0.19,-17,'F<0: repulsive',fontsize=8); ax[1].text(0.4,-6,'F>0: attractive (pulls ions together)',fontsize=8)
save(fig,"4.1-01-bond-energy-force-curves.png")

# 02 primary bond schematics
fig,ax=plt.subplots(1,3,figsize=(10,3.2))
for a in ax: a.set_aspect('equal'); a.axis('off'); a.set_xlim(-3,3); a.set_ylim(-2.2,2.4)
c=plt.Circle
ax[0].add_patch(c((-1.3,0),0.9,fc='#9ecae1',ec='k')); ax[0].add_patch(c((1.3,0),1.3,fc='#fdae6b',ec='k'))
ax[0].text(-1.3,0,'Na$^+$',ha='center',va='center'); ax[0].text(1.3,0,'Cl$^-$',ha='center',va='center')
ax[0].annotate('',(0.5,1.5),(-0.5,1.5),arrowprops=dict(arrowstyle='->',color='r')); ax[0].text(0,1.7,'e$^-$ transferred',ha='center',color='r',fontsize=8)
ax[0].set_title('Ionic: transfer, then\nelectrostatic attraction',fontsize=10)
ax[1].add_patch(c((-1.1,0),0.9,fc='#c7e9c0',ec='k')); ax[1].add_patch(c((1.1,0),0.9,fc='#c7e9c0',ec='k'))
ax[1].text(-1.5,0,'Cl',ha='center',va='center'); ax[1].text(1.5,0,'Cl',ha='center',va='center')
ax[1].plot([-0.2,0.2],[0.12,0.12],'r.',ms=9); ax[1].plot([-0.2,0.2],[-0.12,-0.12],'r.',ms=9)
ax[1].text(0,-1.3,'shared pair',ha='center',color='r',fontsize=8); ax[1].set_title('Covalent: electrons shared\n(directional bond)',fontsize=10)
rng=np.random.default_rng(1)
for x in (-1.6,0,1.6):
    for y in (-0.9,0.9):
        ax[2].add_patch(c((x,y),0.45,fc='#bdbdbd',ec='k')); ax[2].text(x,y,'+',ha='center',va='center',fontsize=9)
pts=rng.uniform([-2.6,-1.8],[2.6,1.8],(40,2)); ax[2].plot(pts[:,0],pts[:,1],'r.',ms=4)
ax[2].set_title('Metallic: ion cores in a\nsea of free electrons',fontsize=10)
save(fig,"4.1-02-primary-bond-types.png")

# 12 bond energy vs melting
data={'Ar':(7.7,-189),'Cl$_2$':(31,-101),'NH$_3$':(35,-78),'H$_2$O':(51,0),'Hg':(68,-39),'Al':(324,660),'Fe':(406,1538),'W':(849,3410),'NaCl':(640,801),'MgO':(1000,2800),'Si':(450,1410),'Diamond':(713,3550)}
col={'Ar':'g','Cl$_2$':'g','NH$_3$':'c','H$_2$O':'c','Hg':'r','Al':'r','Fe':'r','W':'r','NaCl':'b','MgO':'b','Si':'m','Diamond':'m'}
fig,ax=plt.subplots(figsize=(6.2,4.4))
off={'Ar':(60,-450),'Cl$_2$':(140,-420),'NH$_3$':(210,-300),'H$_2$O':(180,300),'Hg':(260,-120)}
for k,(x,y) in data.items():
    ox,oy=off.get(k,(15,60)); ax.scatter(x,y,c=col[k]); ax.annotate(k,(x,y),(x+ox,y+oy),fontsize=8,arrowprops=(dict(arrowstyle='-',lw=.5) if k in off else None))
ax.scatter([],[],c='g',label='van der Waals'); ax.scatter([],[],c='c',label='hydrogen'); ax.scatter([],[],c='r',label='metallic'); ax.scatter([],[],c='b',label='ionic'); ax.scatter([],[],c='m',label='covalent')
ax.set_ylim(-700,3800); ax.legend(fontsize=8,loc='upper left',frameon=False); ax.set_xlabel('bonding energy (kJ/mol)'); ax.set_ylabel('melting temperature (deg C)')
ax.set_title('Larger bond energy, higher melting point',fontsize=10)
save(fig,"4.1-03-bond-energy-vs-melting-point.png")

def cube(ax,a=1,ls='-',c='k',alpha=1):
    for s,e in itertools.combinations(list(itertools.product([0,a],repeat=3)),2):
        if sum(abs(np.array(s)-np.array(e))>0)==1: ax.plot(*zip(s,e),ls=ls,color=c,lw=1,alpha=alpha)
def atoms(ax,pts,r=0.17,col='#4292c6'):
    for p in pts:
        ax.scatter(*p,s=r*1000,c=col,edgecolors='k',depthshade=False)
def setup(ax,title):
    ax.set_axis_off(); ax.set_title(title,fontsize=10); ax.view_init(18,-62); ax.set_box_aspect((1,1,1))
corners=list(itertools.product([0,1],repeat=3))
fig=plt.figure(figsize=(11,3.8))
a1=fig.add_subplot(131,projection='3d'); cube(a1); atoms(a1,corners,0.12); setup(a1,'Simple cubic\n1 atom, CN 6, APF 0.52')
a2=fig.add_subplot(132,projection='3d'); cube(a2); atoms(a2,corners,0.12); atoms(a2,[(.5,.5,.5)],0.14,'#fb6a4a'); a2.plot([0,1],[0,1],[0,1],'k:',lw=1); setup(a2,'Body-centered cubic\n2 atoms, CN 8, APF 0.68')
fc=[(.5,.5,0),(.5,.5,1),(.5,0,.5),(.5,1,.5),(0,.5,.5),(1,.5,.5)]
a3=fig.add_subplot(133,projection='3d'); cube(a3); atoms(a3,corners,0.12); atoms(a3,fc,0.12,'#fb6a4a'); setup(a3,'Face-centered cubic\n4 atoms, CN 12, APF 0.74')
save(fig,"4.1-04-cubic-unit-cells.png")

# 05 hcp
fig=plt.figure(figsize=(9,4.3))
ax=fig.add_subplot(121,projection='3d')
c=1.633; ang=np.arange(6)*np.pi/3
bot=[(math.cos(t),math.sin(t),0) for t in ang]; top=[(x,y,c) for x,y,_ in bot]
for pl in (bot,top):
    for i in range(6): ax.plot(*zip(pl[i],pl[(i+1)%6]),'k',lw=1)
for i in range(6): ax.plot(*zip(bot[i],top[i]),'k',lw=1)
atoms(ax,bot+top+[(0,0,0),(0,0,c)],0.12)
mid=[(math.cos(t),math.sin(t),c/2) for t in (np.pi/6+ang[[0,2,4]]) ]
mid=[(0.577*math.cos(t),0.577*math.sin(t),c/2) for t in (np.pi/6,np.pi/6+2*np.pi/3,np.pi/6+4*np.pi/3)]
atoms(ax,mid,0.12,'#fb6a4a')
ax.text(1.05,0,c+.1,'a',fontsize=9); ax.text(1.25,0,c/2,'c',fontsize=9)
setup(ax,'HCP unit cell (6 atoms)\nc/a = 1.633 ideal'); ax.view_init(20,-70)
ax2=fig.add_subplot(122); ax2.axis('off'); ax2.set_xlim(-2.5,2.5); ax2.set_ylim(-2.2,2.2); ax2.set_aspect('equal')
for dx,dy,cc in [(0,0,'#4292c6')]:
    pass
pts=[(0,0)]+[(2*math.cos(t),2*math.sin(t)) for t in ang]
hexa=np.array([(math.cos(t)*1.0,math.sin(t)*1.0) for t in ang])
for (x,y) in [(math.cos(t),math.sin(t)) for t in ang]+[(0,0)]:
    ax2.add_patch(plt.Circle((x*1.0,y*1.0),0.5,fc='#9ecae1',ec='k'))
ax2.add_patch(plt.Polygon(hexa,fill=False,ec='r',lw=1.5)); ax2.set_title('Basal plane (0001): top view,\neach atom touches 6 neighbors',fontsize=10)
ax2.text(0,-1.9,'a = 2R',ha='center')
save(fig,"4.1-05-hcp-unit-cell.png")

# 06 stacking
fig,ax=plt.subplots(1,2,figsize=(9,3.8))
for a_,(title,seq) in zip(ax,[('HCP: A B A B ...',['A','B','A','B']),('FCC: A B C A B C ...',['A','B','C','A','B','C'])]):
    a_.set_aspect('equal'); a_.axis('off'); 
    off={'A':0,'B':0.5,'C':1.0}
    colr={'A':'#9ecae1','B':'#fdae6b','C':'#a1d99b'}
    for i,s in enumerate(seq):
        y=i*0.9
        for k in range(5):
            x=k*1.5+off[s]*1.0
            a_.add_patch(plt.Circle((x,y),0.5,fc=colr[s],ec='k'))
        a_.text(-0.9,y,s,fontsize=11,va='center',ha='center')
    a_.set_xlim(-1.4,7.6); a_.set_ylim(-0.7,len(seq)*0.9); a_.set_title(title,fontsize=10)
fig.suptitle('Close-packed layers seen edge-on: the second layer sits in the dips of the first; the third sits over layer A (HCP) or over the remaining dips (FCC)',fontsize=8)
save(fig,"4.1-06-close-packed-stacking.png")

# 07 miller planes
fig=plt.figure(figsize=(11,3.9))
def plane(ax,verts,col='#6baed6'):
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    ax.add_collection3d(Poly3DCollection([verts],alpha=0.45,facecolor=col,edgecolor='b'))
def axes(ax,t):
    cube(ax,1,':','gray'); 
    ax.plot([0,1.35],[0,0],[0,0],'k',lw=.8); ax.plot([0,0],[0,1.35],[0,0],'k',lw=.8); ax.plot([0,0],[0,0],[0,1.35],'k',lw=.8)
    ax.text(1.42,0,0,'x'); ax.text(0,1.42,0,'y'); ax.text(0,0,1.42,'z')
    ax.set_axis_off(); ax.set_title(t,fontsize=10); ax.view_init(20,-58); ax.set_box_aspect((1,1,1))
a=fig.add_subplot(141,projection='3d'); plane(a,[(1,0,0),(1,1,0),(1,1,1),(1,0,1)]); axes(a,'(100)\nintercepts 1, ∞, ∞')
a=fig.add_subplot(142,projection='3d'); plane(a,[(1,0,0),(1,0,1),(0,1,1),(0,1,0)]); axes(a,'(110)\nintercepts 1, 1, ∞')
a=fig.add_subplot(143,projection='3d'); plane(a,[(1,0,0),(0,1,0),(0,0,1)]); axes(a,'(111)\nintercepts 1, 1, 1')
a=fig.add_subplot(144,projection='3d'); plane(a,[(.5,0,0),(0,1,0),(0,1,1),(.5,0,1)]); axes(a,'(210)\nintercepts 1/2, 1, ∞')
save(fig,"4.1-07-miller-planes-cubic.png")

# 08 directions and point coordinates
fig=plt.figure(figsize=(10,4))
a=fig.add_subplot(121,projection='3d'); cube(a,1,'-','gray'); 
for v,l,cl in [((1,0,0),'[100]','r'),((1,1,0),'[110]','g'),((1,1,1),'[111]','b'),((-1,0,0),'',None)]:
    if cl: a.plot([0,v[0]],[0,v[1]],[0,v[2]],color=cl,lw=2); a.text(v[0]*1.05,v[1]*1.05,v[2]*1.08,l,color=cl)
a.set_axis_off(); a.view_init(20,-58); a.set_box_aspect((1,1,1)); a.set_title('Directions from the origin',fontsize=10)
a=fig.add_subplot(122,projection='3d'); cube(a,1,'-','gray')
pts={'000':(0,0,0),'111':(1,1,1),'½ ½ ½':(.5,.5,.5),'½ ½ 0':(.5,.5,0),'0 ½ ½':(0,.5,.5),'1 ½ ½':(1,.5,.5)}
for k,p in pts.items(): a.scatter(*p,c='r',s=20); a.text(p[0]+.04,p[1],p[2]+.05,k,fontsize=8)
a.set_axis_off(); a.view_init(20,-58); a.set_box_aspect((1,1,1)); a.set_title('Point coordinates (x y z in lattice parameters)',fontsize=10)
save(fig,"4.1-08-directions-and-points.png")

# 09 miller-bravais
fig,ax=plt.subplots(1,2,figsize=(9,4.2))
for a_ in ax: a_.set_aspect('equal'); a_.axis('off')
a_=ax[0]; 
v={'a1':(1,0),'a2':(math.cos(2*np.pi/3),math.sin(2*np.pi/3)),'a3':(math.cos(4*np.pi/3),math.sin(4*np.pi/3))}
for k,(x,y) in v.items(): a_.annotate('',(1.3*x,1.3*y),(0,0),arrowprops=dict(arrowstyle='->')); a_.text(1.42*x,1.42*y,k,ha='center',va='center')
hexp=[(math.cos(t),math.sin(t)) for t in np.arange(7)*np.pi/3]; a_.plot(*zip(*hexp),'b',lw=1.2)
a_.set_title('Basal plane: three axes a1, a2, a3 at 120$^\\circ$\n$a_3=-(a_1+a_2)$, so $i=-(h+k)$',fontsize=10)
a_.set_xlim(-1.8,1.8); a_.set_ylim(-1.5,1.5)
a_=ax[1]; a_.axis('on'); a_.spines['left'].set_visible(False); a_.spines['bottom'].set_visible(False); a_.set_xticks([]); a_.set_yticks([])
a_.axis('off')
txt=("Miller-Bravais indices (hkil)\n\n"
"(0001) basal plane   : intercepts ∞ ∞ ∞ 1\n"
"(10-10) prism plane  : h=1, k=0, i=-1, l=0\n"
"(10-11) pyramidal   : l=1 as well\n\n"
"Direction [uvw] to [UVTW]:\n  U=(2u-v)/3,  V=(2v-u)/3\n  T=-(U+V),   W=w\n  e.g. [100] -> [2 -1 -1 0]")
a_.text(0,0.5,txt,family='monospace',fontsize=9,va='center'); a_.set_xlim(0,1)
save(fig,"4.1-09-hcp-miller-bravais.png")

# 10 NaCl and CsCl cells
fig=plt.figure(figsize=(9,4))
a=fig.add_subplot(121,projection='3d'); cube(a)
for p in itertools.product([0,.5,1],repeat=3):
    s=sum(int(x*2) for x in p)%2
    a.scatter(*p,s=(150 if s==1 else 70),c=('#fb6a4a' if s==1 else '#4292c6'),edgecolors='k',depthshade=False)
a.set_axis_off(); a.view_init(18,-62); a.set_box_aspect((1,1,1)); a.set_title('NaCl (rock salt): two interpenetrating FCC lattices\nCN 6 : 6, 4 formula units per cell',fontsize=9)
a=fig.add_subplot(122,projection='3d'); cube(a)
for p in corners: a.scatter(*p,s=150,c='#fb6a4a',edgecolors='k',depthshade=False)
a.scatter(.5,.5,.5,s=80,c='#4292c6',edgecolors='k',depthshade=False)
a.set_axis_off(); a.view_init(18,-62); a.set_box_aspect((1,1,1)); a.set_title('CsCl: simple cubic of Cl$^-$ with Cs$^+$ at the center\nCN 8 : 8, 1 formula unit per cell',fontsize=9)
save(fig,"4.1-10-nacl-cscl-cells.png")

# 11 bragg
fig,ax=plt.subplots(figsize=(6.5,4))
th=math.radians(30); d=1.0
for k in range(3):
    ax.plot([0,6],[-k*d,-k*d],'k',lw=1.5); 
    for x in np.arange(0.4,6,1.0): ax.add_patch(plt.Circle((x,-k*d),0.09,fc='#4292c6',ec='k'))
x1=2.0; 
def ray(x,ytop,ytarget,color):
    pass
t=math.tan(th)
# incident beams hitting planes 0 and 1 at points
p0=(3.0,0.0); p1=(3.0+d/t*0+0,-d)
ax.annotate('',p0,(p0[0]-2.2*math.cos(th),p0[1]+2.2*math.sin(th)),arrowprops=dict(arrowstyle='->',color='r'))
ax.annotate('',(p0[0]+2.2*math.cos(th),p0[1]+2.2*math.sin(th)),p0,arrowprops=dict(arrowstyle='->',color='r'))
q=(3.0-d/t*0.0+0.0,-d)
q=(p0[0]-0.0,-d)
ax.annotate('',q,(q[0]-3.2*math.cos(th),q[1]+3.2*math.sin(th)),arrowprops=dict(arrowstyle='->',color='m'))
ax.annotate('',(q[0]+3.2*math.cos(th),q[1]+3.2*math.sin(th)),q,arrowprops=dict(arrowstyle='->',color='m'))
ax.text(0.1,-1.25,'atomic planes',fontsize=8,va='bottom'); ax.text(0.2,1.0,'incident',color='r'); ax.text(5.0,1.05,'diffracted',color='r',ha='left')
ax.annotate('',(3.0,-d),(3.0,0),arrowprops=dict(arrowstyle='<->')); ax.text(3.08,-0.55,'$d$')
ax.text(3.45,0.18,r'$\theta$',fontsize=11)
ax.text(0.2,-2.6,r'Extra path of the lower beam $= 2d\sin\theta$. Reinforcement when $n\lambda = 2d\sin\theta$.',fontsize=9)
ax.set_xlim(0,6.8); ax.set_ylim(-2.9,1.4); ax.axis('off'); ax.set_aspect('equal')
save(fig,"4.1-11-bragg-geometry.png")

# 12 XRD stick patterns
lam=0.15406
def peaks(a,rule):
    res=[]
    for h,k,l in itertools.product(range(0,6),repeat=3):
        if (h,k,l)==(0,0,0) or not(h>=k>=l): continue
        if not rule(h,k,l): continue
        d=a/math.sqrt(h*h+k*k+l*l); s=lam/(2*d)
        if s<1: res.append((2*math.degrees(math.asin(s)),(h,k,l)))
    return sorted(res)
rules={'SC (all hkl)':lambda h,k,l:True,'BCC (h+k+l even)':lambda h,k,l:(h+k+l)%2==0,'FCC (all odd or all even)':lambda h,k,l:len({h%2,k%2,l%2})==1}
fig,ax=plt.subplots(3,1,figsize=(7.5,6),sharex=True)
for a_,(nm,ru) in zip(ax,rules.items()):
    pk=peaks(0.3,ru)
    for tt,hk in pk:
        if tt<=100:
            a_.vlines(tt,0,1,color='b'); a_.text(tt,1.05,''.join(map(str,hk)),ha='center',fontsize=8)
    a_.set_ylim(0,1.4); a_.set_yticks([]); a_.set_title(nm,fontsize=9,loc='left')
ax[2].set_xlabel(r'$2\theta$ (deg), Cu K$\alpha$, same $a$ = 0.300 nm'); ax[2].set_xlim(20,100)
save(fig,"4.1-12-xrd-peak-patterns.png")

# 13 iron allotropes
fig,ax=plt.subplots(figsize=(6.6,4.2))
T=[0,0,912,912,1394,1394,1538,1538]
ax.plot([0,100],[1538,1538],'w')
segs=[(20,912,'#9ecae1',r'$\alpha$-Fe, BCC (ferrite)'),(912,1394,'#fdae6b',r'$\gamma$-Fe, FCC (austenite)'),(1394,1538,'#a1d99b',r'$\delta$-Fe, BCC'),(1538,1650,'#fcbba1','liquid')]
for lo,hi,c_,t_ in segs:
    ax.add_patch(plt.Rectangle((0,lo),1,hi-lo,fc=c_,ec='k')); ax.text(.5,(lo+hi)/2,t_,ha='center',va='center',fontsize=9)
for y,l in [(912,'912 deg C (A3)'),(1394,'1394 deg C'),(1538,'1538 deg C melting')]: ax.text(1.03,y,l,va='center',fontsize=9)
ax.text(1.03,560,'768 deg C Curie point\n(ferromagnetic below,\nno structure change)',fontsize=8,va='center'); ax.axhline(770,xmin=0,xmax=1,color='gray',ls='--',lw=.8)
ax.set_xlim(0,1.9); ax.set_ylim(0,1680); ax.set_xticks([]); ax.set_ylabel('temperature (deg C)'); ax.spines['bottom'].set_visible(False)
ax.set_title('Allotropes of pure iron at 1 atm',fontsize=10)
save(fig,"4.1-13-iron-allotropes.png")
print('done')

# 14 Bohr levels
fig,ax=plt.subplots(figsize=(6,4.3))
for n in range(1,7):
    E_=-13.6/n**2; ax.hlines(E_,0.2,1.2,color='k'); (ax.text(1.25,E_,f'n = {n}   {E_:.2f} eV',va='center',fontsize=8) if n<=4 else None)
ax.text(1.25,-0.25,'n = 5, 6, ... crowd toward 0 (ionized)',fontsize=8,va='center'); ax.annotate('',(0.5,-13.6/4),(0.5,-13.6/9),arrowprops=dict(arrowstyle='->',color='r')); ax.text(0.55,-2.6,'n=3 to 2\n1.89 eV, 656 nm',color='r',fontsize=8)
ax.annotate('',(0.9,-13.6),(0.9,-13.6/4),arrowprops=dict(arrowstyle='->',color='b')); ax.text(0.28,-8.2,'n=2 to 1\n10.2 eV,\n122 nm',color='b',fontsize=8)
ax.set_xlim(0,2.1); ax.set_ylim(-14.5,0.6); ax.set_xticks([]); ax.set_ylabel('energy (eV)'); ax.spines['bottom'].set_visible(False)
ax.set_title('Hydrogen energy levels, $E_n=-13.6/n^2$ eV',fontsize=10)
save(fig,"4.1-14-hydrogen-energy-levels.png")

# 15 secondary bonds: water hydrogen bonds and polymer chains
fig,ax=plt.subplots(1,2,figsize=(9,3.6))
a=ax[0]; a.set_aspect('equal'); a.axis('off'); a.set_xlim(-1,6.5); a.set_ylim(-1.5,2.2)
def water(a,ox,oy,flip=1):
    a.add_patch(plt.Circle((ox,oy),0.45,fc='#fb6a4a',ec='k')); a.text(ox,oy,'O',ha='center',va='center',fontsize=9)
    for ang in (35,145):
        x=ox+1.0*math.cos(math.radians(ang)); y=oy-1.0*math.sin(math.radians(ang))*flip*-1
        a.plot([ox,x],[oy,y],'k',lw=1); a.add_patch(plt.Circle((x,y),0.25,fc='#c6dbef',ec='k')); a.text(x,y,'H',ha='center',va='center',fontsize=7)
water(a,0.3,0.0); water(a,4.3,0.0)
a.annotate('',(3.85,0.15),(1.35,0.55),arrowprops=dict(arrowstyle='-',ls='--',color='r',lw=1.5)); a.text(2.5,1.05,'hydrogen bond\n(secondary)',color='r',ha='center',fontsize=8)
a.text(0.3,-1.1,'covalent O-H bonds (primary)',fontsize=8); a.set_title('Hydrogen bond between two H$_2$O molecules',fontsize=10)
b=ax[1]; b.set_aspect('equal'); b.axis('off'); b.set_xlim(0,10); b.set_ylim(0,6)
rng=np.random.default_rng(3)
for y in (1.0,2.5,4.0):
    xs=np.linspace(0.5,9.5,16); ys=y+0.35*np.sin(xs*1.3+y)
    b.plot(xs,ys,'k-',lw=2)
b.annotate('',(5,2.5-0.2),(5,1.0+0.5),arrowprops=dict(arrowstyle='<->',color='r',ls='--'))
b.annotate('',(5,4.0-0.2),(5,2.5+0.5),arrowprops=dict(arrowstyle='<->',color='r',ls='--'))
b.text(5.4,1.85,'van der Waals',color='r',fontsize=8); b.text(5.4,3.35,'van der Waals',color='r',fontsize=8)
b.text(0.3,5.0,'covalent bonds along each chain',fontsize=8); b.set_title('Polymer chains: strong along, weak between',fontsize=10)
save(fig,"4.1-15-secondary-bonds.png")

# 16 crystalline vs amorphous vs polycrystal
fig,ax=plt.subplots(1,3,figsize=(10,3.4))
for a in ax: a.set_aspect('equal'); a.axis('off')
for i in range(8):
    for j in range(8): ax[0].add_patch(plt.Circle((i,j),0.35,fc='#9ecae1',ec='k'))
ax[0].set_xlim(-1,8); ax[0].set_ylim(-1,8); ax[0].set_title('Single crystal:\nlong-range order',fontsize=10)
rng=np.random.default_rng(5)
pts=[np.array([i+rng.uniform(-0.28,0.28),j+rng.uniform(-0.28,0.28)])+0 for i in range(8) for j in range(8)]
for p in pts: ax[1].add_patch(plt.Circle(p,0.35,fc='#fdae6b',ec='k'))
ax[1].set_xlim(-1,8); ax[1].set_ylim(-1,8); ax[1].set_title('Amorphous:\nshort-range order only',fontsize=10)
def grain(a,cx,cy,ang,poly):
    from matplotlib.path import Path
    P=Path(poly)
    c,s=math.cos(ang),math.sin(ang)
    for i in range(-10,11):
        for j in range(-10,11):
            x,y=i*0.9,j*0.9; X=cx+c*x-s*y; Y=cy+s*x+c*y
            if P.contains_point((X,Y),radius=-0.2): a.add_patch(plt.Circle((X,Y),0.28,fc='#a1d99b',ec='k'))
    a.plot(*zip(*(poly+[poly[0]])),'r',lw=1.5)
grain(ax[2],3,2,0.2,[(0,0),(4,0),(3.5,3.6),(0,3.6)]); grain(ax[2],6,2,0.8,[(4,0),(8,0),(8,4),(3.5,3.6)]); grain(ax[2],4,6,1.3,[(0,3.6),(3.5,3.6),(8,4),(8,8),(0,8)])
ax[2].set_xlim(-1,9); ax[2].set_ylim(-1,9); ax[2].set_title('Polycrystal: grains (red\nboundaries) of different orientation',fontsize=10)
save(fig,"4.1-16-crystal-amorphous-polycrystal.png")
