"""Field near the end point with the reference ray C chosen so that r_C/(u_p-u) repeats after the half period H (measured in T=-log(u_p-u)).
args: slice out c lo|hi T1 T2 N outfile [u_p]"""
from stage import *
def fld(f,out,c,k,T1,T2,N,up=None,nsn=260,x=np.linspace(0,1,241)):
    d=min((q for q in map(json.loads,open(out)) if q['N']==N),key=lambda d:abs(d['c']-c)); F_=Fam2(f,N); th=F_.sched(d['lo']['b'],d['c'],4.5); q=F_.tune(d[k]['b'],d['c'],d[k]['a'],1e-9); off=F_.T0+np.log(F_.us); up=up or (d['lo']['us']+d['hi']['us'])/2; print('lo hi',d['lo']['us'],d['hi']['us'],'rerun',summ(q,off))
    T=np.linspace(T1,T2,nsn); o=run(F_.r,F_.h(q['a'],q['b'],q['c']),up-np.exp(-(T-off)),.9,True,1.,th); NN=len(F_.r); L=[]
    H=o[3]; TT=-np.log(np.maximum(up-H[:,0],1e-300))+off
    for j,S in enumerate(o[4]):
        m=np.isfinite(S[0]); n=m.sum()
        if n<40: break
        R,h=S[0][m],S[1][m]; Ts=T[j]
        if L and Ts-L[-1][0]<.02: continue
        # exact time of the snapshot: first step with u>=requested u
        i=np.argmax(H[:,0]>=up-np.exp(-(Ts-off))); Ts=TT[i]
        if L and Ts-L[-1][0]<.01: continue
        L.append((Ts,R,CubicSpline(np.r_[0,R],np.r_[h[0]+(h[0]-h[1])*R[0]/(R[1]-R[0]),h]),NN-n))
    return L,F_.r,x,off
def ref(L,r,x,off,v,H=None):
    k=np.interp(v,r,np.arange(1,len(r)+1)); T=[];lr=[];Y=[]
    for Ts,R,s,l in L:
        if k-l<6: break
        rC=np.interp(k-l,np.arange(1,len(R)+1),R); T.append(Ts);lr.append(np.log(rC));Y.append(s(x*rC))
    return np.array(T),-np.array(lr),np.array(Y)
def best(L,r,x,off,vs,Hs,Ta,Tb,shift=False):
    B=None
    for v in vs:
        T,t,Y=ref(L,r,x,off,v)
        if len(T)<20 or T[-1]<Tb: continue
        S=CubicSpline(T,Y); p=CubicSpline(T,t)
        for H in Hs:
            s=np.arange(Ta,Tb-H,.05)
            if len(s)<5: continue
            D=S(s+H)+S(s); sh=D.mean() if shift else 0; e=np.sqrt(np.mean((D-sh)**2)); et=np.std(p(s+H)-p(s))
            if B is None or e<B[0]: B=(e,v,H,(p(s+H)-p(s)).mean(),et,sh)
    return B
if __name__=='__main__':
    a=sys.argv; L,r,x,off=fld(a[1],a[2],float(a[3]),a[4],float(a[5]),float(a[6]),int(a[7]),float(a[9]) if len(a)>9 else None); T1,T2=float(a[5]),L[-1][0]; print('T range',L[0][0],T2,'rays left',[len(q[1]) for q in L[::40]])
    for Ta in np.arange(T1+.2,T2-5.,.8):
        for sh in (False,True): e,v,H,Ht,et,s=best(L,r,x,off,np.linspace(.7,1.25,56),np.arange(3.6,4.05,.02),Ta,Ta+5.4,sh); print('window T %.1f-%.1f %s rms %.4f v %.3f H(T) %.3f H(t) %.3f +- %.3f const %.3f'%(Ta,Ta+5.4,'const' if sh else '     ',e,v,H,Ht,et,s),flush=True)
