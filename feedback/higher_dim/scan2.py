from scan import *
import sys
def count(cT,l0,R,H,tol=.6):
    seg=[(l0+0j,l0+1j*H),(l0+1j*H,R+1j*H),(R+1j*H,R+0j)]; tot=0; worst=0
    for a,b in seg:
        t=list(np.linspace(0,1,25)); v=[f(cT,a+(b-a)*s) for s in t]; i=0
        while i<len(t)-1:
            d=np.angle(v[i+1]/v[i])
            if abs(d)>tol and t[i+1]-t[i]>1e-4: m=(t[i]+t[i+1])/2; t.insert(i+1,m); v.insert(i+1,f(cT,a+(b-a)*m)); continue
            tot+=d; worst=max(worst,abs(d)); i+=1
    return 2*tot/(2*np.pi),worst
for cT in [float(s) for s in sys.argv[1].split(',')]:
    R=max(4.,1.6*np.sqrt(abs(cT))+3); z=[q for q in real_zeros(cT,R) if q>.3]
    print('cT %.6g'%cT,'y* %.5f'%interior(cT,T=55).y[0,-1],'real zeros>.3',np.round(z,5),'zeros in .3<Re<%.1f,|Im|<4 : %.3f (step %.2f)'%((R,)+count(cT,.3,R,4.)),flush=True)
