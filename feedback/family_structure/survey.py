"""Data of the stored echoing solutions (states are read where they are stored; nothing is written there).
Per state: period, kappa, drift, zero counts, plateau time on C, core curve in the flat plateau plane (coordinates of modecount/geom.py), Floquet rates, local growth of the leading mode on C.
usage: survey.py name=path ...   -> out/<name>.json, skipped if present"""
import sys,os,json; sys.dont_write_bytecode=True; os.environ['OMP_NUM_THREADS']='4'; os.environ['VECLIB_MAXIMUM_THREADS']='4'
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../cone_long_period']
import numpy as np; from solver import load,radau; from seed import clock
from scipy.interpolate import make_interp_spline as mis; from scipy.optimize import brentq; from scipy.special import jv
L=2+3**.5; lL=np.log(L); k0=3**-.5; n=4096
sc=lambda v:int((np.sign(np.r_[v,v[:1]])[1:]!=np.sign(v)).sum())
def spectrum(s,h,H,sg):
    cq,a=radau(5); b=s.sb; nx=s.nx; o=s.o; Q=np.eye(nx); E=[]
    for l,u in zip(b[:-1],b[1:]):
        J=o.rhs(s.at(h,l+(u-l)*cq),True)[1]; M=np.eye(5*nx)-(H*(u-l)*np.einsum('ij,jkl->ikjl',a,J)).reshape(5*nx,5*nx); E.append(np.linalg.solve(M,np.tile(np.eye(nx),(5,1)))[-nx:]); Q=E[-1]@Q
    w,V=np.linalg.eig(Q); i=np.argsort(-abs(w)); w=w[i]; v=V[:,i[0]].real; g=[]
    for l,u,e in zip(b[:-1],b[1:],E):
        th,G,B=(z[0] for z in o.fields(s.at(h,l))); A=o.A; r=v-A@v; Ga=o.I@(2*th*o.xi*r); m=Ga-(A@(G*Ga))/B; g.append((l*H,m[-1],(A@v)[-1])); v=e@v; c=abs(v).max(); v/=c; g[-1]+=(np.log(c),)
    return w,np.array(g)
def run(nm,f):
    s,h,H=load(f); sg=float(np.load(f)['sg']); g,lz,v=clock(s,h,H); t=g*H; rc=np.exp(lz)/2; hh=s.at(h,g); a=np.concatenate([s.o.fields(q)[1][:,-1] for q in np.array_split(hh,16)])-1; phC=hh@s.o.A[-1]
    q=s.cone(h,H); T=t-lz; kc=mis(t,v,k=5).derivative()(t)/mis(t,T,k=5).derivative()(t); th=hh[:,-1]-phC; F=mis(t,phC,k=5).derivative()(t); m=2 if sg<0 else 1
    r=dict(name=nm,H=H,P=m*H,kappa=q['am'],drift=0. if sg<0 else (phC[-1]-phC[0])/H,flux=q['flux'],zeros_theta_C=m*sc(th[:-1]) if sg>0 else 2*int((np.sign(th[1:])!=np.sign(th[:-1])).sum()),zeros_center=2*int((np.sign(kc[1:])!=np.sign(kc[:-1])).sum()) if sg<0 else sc(kc[:-1]),
      minima_a_below_half=m*int(((a[:-1]<np.roll(a[:-1],1))&(a[:-1]<=np.roll(a[:-1],-1))&(a[:-1]<.5)).sum()),a_range=[a.min(),a.max()],time_a_above_08=(a[:-1]>.8).mean()*H,time_a_above_099=(a[:-1]>.99).mean()*H,swing_C=np.ptp(phC),swing_center=np.ptp(v),rho_min=rc.min(),k_max=abs(kc).max(),k_mean=np.trapezoid(abs(kc),T)/H)
    if sg<0:                                                    # core curve between two arrivals of the front in the core
        tF=t[a[:-1].argmin()]; qs=lambda u:brentq(lambda y:y-.5*np.log(np.cosh(2*y*k0))-u,-90,90); Ub=2*H*L/(L-1)
        def curve(tc,N=161):
            s1=np.linspace(tc-H,tc,N)+H; ph=((tF-H+s1)%H); lx=np.log(np.interp(ph,t,rc))+.12; U=np.array([(1-k0)*2*qs(u) if u<H/2 else 2*H+(1+k0)*2*qs(u-H) for u in s1]); rho=-s1+lx+.5*np.log(2); return s1,U+2*H/(L-1),U+2*rho,np.interp(ph,t,abs(kc)),lx
        for tc in np.arange(.2,3,.01):
            c=curve(tc)
            if c[2][-1]+(c[1][-1]-Ub)/L>0: break
        s1,U,V,K,lx=c; Z=np.sqrt(3*U*-V); Zm=np.trapezoid(Z,s1)/H; nu=np.arange(Zm+1,-H/lL,-.02); f=jv(nu,Zm); z=[1+lL/H*brentq(lambda y:jv(y,Zm),nu[i+1],nu[i]) for i in np.where(f[1:]*f[:-1]<0)[0]]
        i=np.arange(161); r.update(core_meets_front=tc,Z=Zm,Z_over_H=Zm/H,Z_spread=Z.std()/Zm,curve_s=list(s1[i]/H),curve_Z_over_H=list(Z[i]/H),curve_k=list(K[i]),curve_T_over_H=list((U+V)[i]/2/H),curve_rho_over_H=list((V-U)[i]/2/H),bessel=z)
    w,G=spectrum(s,h,H,sg); lam=np.log(abs(w))/H; r['rates']=[[float(lam[j]),float(np.angle(w[j])/np.pi)] for j in range(14)]
    lg=np.r_[0,np.cumsum(G[:-1,3])]+np.log(abs(G[:,1])); r['mode_C']=[list(G[:,0]),list(lg)]; r['tF']=float(t[a[:-1].argmin()])
    os.makedirs(D+'/out',exist_ok=True); json.dump(r,open(D+'/out/%s.json'%nm,'w'),default=float); return r
if __name__=='__main__':
    for x in sys.argv[1:]:
        nm,f=x.split('=')
        if not os.path.exists(D+'/out/%s.json'%nm): run(nm,f); print('done',nm,flush=True)
