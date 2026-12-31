"""Corrected linear program (robust scaling, explicit noise). Replaces search.py/entsearch.py for all stated LP results.
Features scaled by their 5-95 % range over the collapsing orbits; increments over dt~0.6 (stride 4); increments with a scaled entry > 20 dropped (outliers at the start of some orbits).
c=p-m, p,m>=0, sum(p+m)=1. Maximize gamma: c.dF >= gamma*q - eta, q = mean_i |dF_i|. eta = noise level, measured on the late constant part of the loops. A strict Lyapunov function gives gamma>0 for every data set and eta."""
import re,sys,time; from load import *; from scipy.optimize import linprog; from gen import NAMES; from ent import EN
P=np.load('periodic.npz'); O={f:[load(x) for x in sorted(glob.glob('orb/%s_*.npz'%f))] for f in ('rand','near','scales','homo')}; O={f:[o for o in v if len(o['t'])>20 and o['err']<.05] for f,v in O.items()}
for v in O.values():
    for o in v: k=~np.isnan(o['G']).any(1); o['ga']=np.r_[0,np.cumsum(np.diff(o['t'])*(o['c'][1:,0]+o['c'][:-1,0])/2)][k]; o['X']=np.c_[o['F'],o['G']][k]; o['t']=o['t'][k]; o['b']=o['b'][k]
A=O['rand']+O['near']+O['scales']; N=NAMES+EN; Z=np.vstack([o['X'] for o in A]); sc=np.maximum(np.quantile(Z,.95,0)-np.quantile(Z,.05,0),1e-12); st=4
PX={k[1:]:np.c_[P[k],P['G'+k[1:]]] for k in P.files if k[0]=='F'}
def dX(o): x=o['X']/sc; return x[st:]-x[:-st]
def rows(s_): d=np.vstack([dX(o) for o in s_]); return d[abs(d).max(1)<20]
def prow(): return np.vstack([np.roll(x,-j,0)-x for x in PX.values() for j in (7,)])/sc
late=np.vstack([dX(o)[-12:] for o in O['homo']]); noise=np.quantile(abs(late),.95,0)
def lp(D,cols,eta,extra=None,E=None):
    q=abs(D).mean(1); D=D[:,cols]
    if extra is not None: D=np.c_[D,extra]
    n=D.shape[1]; e=np.full(n,eta); M=[np.c_[-D-e,D-e,q]]; b=[np.zeros(len(D))]
    if E is not None: E=E[:,cols]; M+=[np.c_[-E-e,E-e,np.zeros(len(E))],np.c_[E-e,-E-e,np.zeros(len(E))]]; b+=[np.zeros(2*len(E))]
    r=linprog(np.r_[np.zeros(2*n),-1],A_ub=np.vstack(M),b_ub=np.concatenate(b),A_eq=np.r_[np.ones(2*n),0][None],b_eq=[1],bounds=[(0,None)]*(2*n)+[(None,None)],method='highs',options=dict(time_limit=300))
    return (None,np.nan) if r.status!=0 else (r.x[:n]-r.x[n:2*n],r.x[-1])
def share(c,s_,cols): 
    o=[]
    for x in s_:
        d=dX(x); d=d[abs(d).max(1)<20][:,cols]@c
        if len(d)>3: o.append(-d[d<0].sum()/abs(d).sum())
    return np.array(o)
if __name__=='__main__':
    print({f:len(v) for f,v in O.items()},'noise per feature (scaled, median, 95%% of features, max): %.1e %.1e %.1e'%(np.median(noise),np.quantile(noise,.95),noise.max()))
    w=lambda n:(lambda m:2*int(m[1])+int(m[2])+int(m[3]) if m else 0)(re.search(r'mu\^(\d) th\^(\d) ze\^(\d)',n)); ok=noise<2e-3; print('features kept (noise<2e-3): %d of %d'%(ok.sum(),len(ok)))
    n0=len(NAMES); I=np.arange(len(N)); D_={'degree 2':I[(I<n0)&ok&np.array([w(n)<=2 for n in N])],'degree 4':I[(I<n0)&ok&np.array([w(n)<=4 for n in N])],'degree 6':I[(I<n0)&ok],'entropy':I[(I>=n0)&ok]}; D_['entropy + degree 2']=np.r_[D_['degree 2'],D_['entropy']]
    tr,ho=A[::2],A[1::2]; H=O['homo']; E=prow()
    for eta in (1e-5,1e-4,1e-3):
        ga=np.concatenate([(o['ga'][st:]-o['ga'][:-st])[abs(dX(o)).max(1)<20] for o in A+H]); c,g=lp(rows(A+H),D_['degree 2'],eta,extra=ga); print('eta %.0e positive control (degree 2 + int a_C dt), collapsing + loops: gamma %.3f, weight of the control %.2f'%(eta,g,c[-1]),flush=True)
        for lab,cols in D_.items():
            t=time.time(); c,g=lp(rows(tr),cols,eta); s=''
            if c is not None: a=share(c,ho,cols); h=share(c,H,cols); s='wrong-sign share: held-out median %.3f max %.3f, %d of %d above 1%%, loops %.3f..%.3f'%(np.median(a),a.max(),(a>.01).sum(),len(a),h.min(),h.max())
            o=[lp(rows(x),cols,eta,E=e)[1] for x,e in ((A,None),(A+H,None),(A+H,E))]
            print('eta %.0e %-19s %3d features | gamma: train %.4f, all collapsing %.4f, + loops %.4f, + loops + periodic %.4f | train candidate: %s | %.0fs'%(eta,lab,len(cols),g,*o,s,time.time()-t),flush=True)
