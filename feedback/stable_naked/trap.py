"""Trapped spheres outside C, by direct evolution with ../refcode/ref.py. Data = the solution on one outgoing cone (r_C=1), 0<=x<=xmax, exterior part from ext.py. The singular point has label v=1. args as ext.py"""
import sys; sys.path[1:1]=['../refcode','../rising']; from ref import *; from ext import *; from scipy.interpolate import make_interp_spline
def data(u,alt,i,nt=None,cfl=1.2):
    K=(len(u)-2)//2; nt=nt or 4*K+(16 if K<16 else 0); nt+=nt%2; s=G(K,nt,alt,cfl=cfl); w1,w2=s.lines(u); L=s.march(u[:,None],[w2],keep=True); q=s.cone(L[-1][1][...,0],np.exp(u[-1]),u[-2]); i=int(i*nt)
    x=np.array([l[1][0,i,0] for l in L])/q['XC'][i]; h=np.array([l[1][1,i,0] for l in L]); w,E=ext(s,u,.01,rtol=1e-9); xe=np.array([np.exp(y[4,i]) for _,y in E]); he=np.array([y[0,i] for _,y in E]); mu=np.array([1-y[3,i]/y[2,i] for _,y in E])
    y=np.linspace(-.0095,.02,12); hs=sum(c[i]*y**k for k,c in enumerate(q['h'][:14])); j=x<.975; keep=np.r_[True,np.diff(np.maximum.accumulate(xe))>1e-7]; xe,he=xe[keep],he[keep]; b=xe<2.
    X=np.r_[0,x[j],(1-y)[::-1],xe[b]]; H=np.r_[(s.Od@u[:-2])[i],h[j],hs[::-1],he[b]]; return make_interp_spline(X,H,k=5),X[-1],mu.max()
for f in sys.argv[1:]:
    if f.startswith('known'): u=np.load('st/%s.npz'%f)['u']; alt=True
    elif f=='css': u=np.zeros(18); u[-2]=3**-.5; u[-1]=np.log(3.); alt=False
    else: o=[z for z in json.load(open(f)) if 'u' in z][-1]; u=np.array(o['u']); alt=o['q']['kap']==0
    for i in (0.,.25,.5,.75):
        sp,xm,m=data(u,alt,i); xm=min(xm,1.5)
        for N in (1601,3201):
            v,vp=clus(xm,N,1.,1e-3); A,E,C,T,last,n=go(v,vp,sp(v),trap=True)
            print(f,'phase',i,'xmax %.4f'%xm,'N',N,'TRAPPED: label %.5f (C at 1) r/r_C(0) %.4f, on the cone of center label %.4f, 1-2m/r %.3f, r_x/k %.3f, constraint error %.0e'%(v[int(T[1])],T[2],v[int(T[0])],T[4],T[3],T[5]) if np.isfinite(T[0]) else 'no trapped sphere resolved; last center label %.6f, active rays to label %.5f, max mu %.4f'%(v[max(last,0)],v[n-1],np.nanmax(C[:,4])),flush=True)
