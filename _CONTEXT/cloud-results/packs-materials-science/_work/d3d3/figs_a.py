from common import *
# 01
K,n=900,0.22; E=207e3
eT=np.linspace(0.0017,np.log(1.25),300)
sT=K*eT**n
sT=np.minimum(sT, 1e9)
e_eng=np.exp(eT)-1; s_eng=sT/np.exp(eT)
i_n=np.argmin(abs(eT-n)); en,sn=e_eng[i_n],s_eng[i_n]; stn=sT[i_n]
ef=0.34
fig,ax=plt.subplots(figsize=(7.2,4.6))
ex=np.concatenate([[0],e_eng[:i_n+1]]); ey=np.concatenate([[0],s_eng[:i_n+1]])
ax.plot(ex*100,ey,"b",lw=2,label="engineering stress-strain")
x,y=bez((en,sn),(en+0.06,sn),(ef,400)); ax.plot(x*100,y,"b",lw=2)
tx=np.concatenate([[0],e_eng[:i_n+1]]); ty=np.concatenate([[0],sT[:i_n+1]])
ax.plot(tx*100,ty,"r--",lw=1.8,label="true stress against engineering strain (uniform stage)")
x,y=bez((en,stn),(en+0.04,stn+30),(ef,830)); ax.plot(x*100,y,"r--",lw=1.8)
ax.annotate("UTS: neck starts\n(true strain = $n$)",(en*100,sn),(en*100-9,sn+210),arrowprops=dict(arrowstyle="->"),ha="center")
ax.annotate("fracture, engineering",(ef*100,400),(ef*100-4,250),arrowprops=dict(arrowstyle="->"),ha="center")
ax.annotate("fracture, true",(ef*100,830),(ef*100-8,900),arrowprops=dict(arrowstyle="->"),ha="center")
ax.set_xlabel("engineering strain (percent)"); ax.set_ylabel("stress (MPa)")
ax.set_ylim(0,1000); ax.set_xlim(0,40); ax.legend(loc="lower right",frameon=False,fontsize=9)
ax.set_title("Engineering and true curves of a ductile steel (schematic, K = 900 MPa, n = 0.22)",fontsize=10)
save(fig,"4.3-01-engineering-vs-true-curve.png")

# 02
fig,ax=plt.subplots(figsize=(7.2,4.4))
# steel with yield plateau
x=[0,0.17,0.17,1.7]; y=[0,350,320,320]
xs=np.linspace(1.7,27,50); ys=320+(520-320)*(1-(1-(xs-1.7)/(25.3))**2.5)
xe,ye=bez((27,520),(28,520),(30,430))
ax.plot(x+list(xs)+list(xe),y+list(ys)+list(ye),"b",lw=2)
# Al: no plateau
xa=np.linspace(0.43,14,60); ya=300+(380-300)*(1-(1-(xa-0.43)/13.6)**2)
xae,yae=bez((14,380),(15,380),(16,330))
ax.plot([0,0.43]+list(xa)+list(xae),[0,300]+list(ya)+list(yae),"g",lw=2)
# cast iron
xc=np.linspace(0,0.6,30); ax.plot(xc,300*(1-(1-xc/0.6)**1.6)*0+260*(xc/0.6)**0.85,"m",lw=2)
# glass
ax.plot([0,0.08],[0,60],"c",lw=2.5)
ax.text(22,540,"low-carbon steel:\nyield point, large strain",color="b",ha="center")
ax.text(9,230,"aluminium alloy:\nno yield point, use offset",color="g")
ax.text(2.2,150,"gray cast iron: curved, no yield, ~0.6 %",color="m")
ax.text(1.0,40,"glass: straight line, breaks suddenly",color="c")
ax.set_xlabel("engineering strain (percent)"); ax.set_ylabel("engineering stress (MPa)"); ax.set_xlim(0,32); ax.set_ylim(0,620)
ax.set_title("Shapes of the tensile curve for four classes of material (schematic)",fontsize=10)
save(fig,"4.3-02-material-curve-shapes.png")
