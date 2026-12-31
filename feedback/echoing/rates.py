"""Growth rate on alternating periodic interiors; background reset to the periodic solution K times per half period. Output rates.csv. Last block: control with the threshold center function."""
import sys,os,csv; from ensemble import *
def center_of(s,n):
    P,_,_=seeds(s); r=np.random.default_rng(s); co=r.normal(size=(3,2))*np.array([1,.5,.25])[:,None]; amp=[.35,.7,1.0,1.3][(s//3)%4]; return P,center(P,n,co*amp/np.sqrt((co**2).sum())*[.6,1,1.3][s%3])
def rate2(S,a,d=.02,K=12,tm=40.):
    n=S['n']; P=S['P']; H=P/2; nt=max(6,int(min(tm,8/a)/H)); G=Grid(nt*H+16,d); idx=[(n//2)*k//K for k in range(K+1)]; sl=[slice_(S,i,1e-60) for i in idx]; hs=[CubicSpline(s['xi'],s['h'])(np.minimum(G.xi,s['xi'][-1])) for s in sl]; t=[i*S['D']-np.log(s['RC']) for i,s in zip(idx,sl)]
    xi=G.xi; eta=G.cum(np.where((xi>.2)&(xi<2.2),np.exp(-1/np.maximum(1e-9,(xi-.2)*(2.2-xi))),0)); W=[]; err=0
    for k in range(nt):
        for j in range(K):
            D=t[j+1]-t[j]; o=G.run(hs[j]+1j*EPS*eta,D,dt=D/int(np.ceil(D/(.5*d))),store=10**9)[-1][2]; e=(o.real-hs[j+1])[:int(6/d)]; err=max(err,np.ptp(e)/np.ptp(hs[0])); eta=o.imag/EPS
        eta=-eta; W.append(np.linalg.norm((G.D@eta)[:int(3/d)])); 
    l=np.log(np.array(W)); return (l[-1]-l[-3])/2/H,(l[-3]-l[-5])/2/H,err
def job(a):
    s,d,n=a; P,c=center_of(s,n); S=march(c,P,L=60.); a0=cone(S)['a'].mean(); r=rate2(S,a0,d); return dict(seed=s,d=d,n=n,P=P/P0,A0=a0,rate=r[0],prev=r[1],err=r[2],ratio=r[0]/2/a0)
def thr(n,d):
    from importlib import import_module; sys.path.insert(0,'../floquet_count'); c=import_module('common'); B,St=c.bgrun(c.TAGS[0],128,Tend=8.); T=np.array([-np.log(B.us-s[0]) for s in St]); f=np.array([s[2][0] for s in St]); H=P0/2; U=np.arange(n)*P0/n
    k=CubicSpline(T,f); g=lambda u:.5*(k(4.+u)-k(4.+u+H)) ; y=np.r_[g(U[:n//2]),-g(U[:n//2])]; S=march(y,P0,L=40.); C=cone(S); r=rate2(S,C['a'].mean(),d,tm=16.); av,mi=crit(S); return n,d,'<a> %.4f max|th| %.4f max mu %.4f rate per t %.3f %.3f err %.0e'%(C['a'].mean(),abs(C['th']).max(),(1-S['gb']/S['g']).max(),*r),'mean a1',np.round(av,3)
if __name__=='__main__':
    from multiprocessing import Pool
    for q in (() if len(sys.argv)>1 else ((480,.02),(960,.01))): print('threshold control',*thr(*q),flush=True)
    with Pool(8) as p:
        w=csv.DictWriter(open('rates.csv','w',newline=''),['seed','d','n','P','A0','rate','prev','err','ratio']); w.writeheader()
        for r in p.imap(job,[(s,d,480) for s in range(36) for d in ((.02,.01) if s%5==3 else (.02,))]): w.writerow(r); print({k:round(float(v),4) for k,v in r.items()},flush=True)
