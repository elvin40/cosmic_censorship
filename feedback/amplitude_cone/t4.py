"""Threshold solution: phase-dependent c. (c^2)'=m(c,T), m=largest margin of q'-2 s q (units N) for the weight w. Periodic invariance at every instant needs c^2(T+H)>=c^2(T).
Scan of weights x^p(1-x)^r; frame time t=-log r_c, integrated over one half echo."""
from ac import *
from multiprocessing import Pool
M,DEG=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (48,16); NT=36
CG=np.arange(.02,.99,.04)
def job(a):
    p,r=a; w=YQ**p*(1-YQ)**r; tab=[]; dt=[]
    for h,L in ST: d=numbers(OP,h,w,DEG); tab.append([q[0] for q in inst(d,CG)])
    tab=np.array(tab); t=np.array([q[1] for q in ST]); t=np.r_[t,t[0]+PER]; tab=np.vstack([tab,tab[:1]]); best=-9
    # integrate c^2 for two half echoes from many starts; growth of c^2 over one half echo
    out=[]
    for j0 in range(0,NT,3):
        for c0 in np.arange(.05,.96,.05):
            y=c0**2; ok=True
            for i in list(range(j0,NT))+list(range(j0)):
                n=8
                for s in range(n):
                    c=np.sqrt(y); m=np.interp(c,CG,(1-s/n)*tab[i]+s/n*tab[i+1]); y+=m*(t[i+1]-t[i])/n
                    if y<=.0005 or y>=.96: ok=y>=.96; y=min(y,.96); 
                    if y<=.0005: break
                if y<=.0005: break
            if y>.0005: out.append((y-c0**2,j0,c0))
    return a,max(out) if out else None,sum(o[0]>0 for o in out),tab.max(1).min()
if __name__=='__main__':
    pass
B,St=bgrun(TAGS[0],128,Tend=7.8); OP=Ops(M); ST=[]
for T in 4.0+np.arange(NT)*HE/NT:
    _,h,R,_,Tb=state(B,St,T,M); ST.append((h,-np.log(R)))
PER=-np.log(state(B,St,4.0+HE,M)[2])-ST[0][1]
if __name__=='__main__':
    print('state R check: period in t',PER,'HE',HE)
    A=[(p,r) for p in (.25,.5,.75,1,1.5,2,3) for r in (.25,.5,.75,1,1.5,2)]
    import multiprocessing as mp
    with mp.get_context('fork').Pool(8) as P:
        for q in P.imap(job,A): print('w=x^%.2f(1-x)^%.2f'%q[0],'best c^2 gain over a half echo',q[1],'number of starts that close',q[2],'worst phase best margin %.3f'%q[3],flush=True)
