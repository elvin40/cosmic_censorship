"""field h(t,x) of a tuned run inside the past cone C (ray that reaches the center at u_p), t=-log r_C. Prints how well h(t+H)=-h(t) holds. args: slice.npz jumpfile c lo|hi"""
from stage import *
def field(f,out,c,k,T1,T2,nsn=300,N=1500,up=None,x=np.linspace(0,1,201)):
    d=min((q for q in map(json.loads,open(out)) if q['N']==N),key=lambda d:abs(d['c']-c)); F_=Fam2(f,N); th=F_.sched(d['lo']['b'],d['c'],4.5); q=F_.tune(d[k]['b'],d['c'],d[k]['a'],1e-9); off=F_.T0+np.log(F_.us)
    up=up or (d['lo']['us']+d['hi']['us'])/2; print('u',d['lo']['us'],d['hi']['us'],'rerun',q['us'],summ(q,off))
    T=np.linspace(T1,T2,nsn); o=run(F_.r,F_.h(q['a'],q['b'],q['c']),up-np.exp(-(T-off)),.9,True,1.,th); H=o[3]; vp=np.interp(up,H[:,0],H[:,4]); t=[];Y=[];TT=[]
    for S,Ti in zip(o[4],T):
        m=np.isfinite(S[0]); R,h=S[0][m],S[1][m]; n=len(R)
        if n<20: break
        kC=vp-(len(F_.r)-n); 
        if kC<8: break
        rC=np.interp(kC-0.,np.arange(1,n+1),R); y=CubicSpline(np.r_[0,R],np.r_[h[0]+(h[0]-h[1])*R[0]/(R[1]-R[0]),h])(x*rC); t.append(-np.log(rC));Y.append(y);TT.append(Ti)
    t=np.array(t); K=[0]
    for i in range(1,len(t)):
        if t[i]>t[K[-1]]+.004: K.append(i)
    return np.array(TT)[K],t[K],np.array(Y)[K],x
if __name__=='__main__':
    a=sys.argv; T,t,Y,x=field(a[1],a[2],float(a[3]),a[4],float(a[5]),float(a[6])); np.savez('field.npz',T=T,t=t,Y=Y,x=x); S=CubicSpline(t,Y); print('t range',t[0],t[-1]); s=np.linspace(0,1,201)
    for t0 in np.arange(t[0]+.05,t[-1]-3.2,.25):
        hs=np.arange(3.,min(4.6,t[-1]-t0),.02); e=[np.sqrt(np.mean((S(t0+h)+S(t0))**2)) for h in hs]; k=int(np.argmin(e)); y0=S(t0); print('t0 %.2f half period %.3f  rms(h(t0+H)+h(t0)) %.3f  rms h %.3f  phi_c %.3f %.3f'%(t0,hs[k],e[k],np.sqrt(np.mean(y0**2)),y0[0],S(t0+hs[k])[0]))
