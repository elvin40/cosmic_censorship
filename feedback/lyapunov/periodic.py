"""Feature series over one period on the computed echoing solutions, and values on self-similar solutions K_0..K_3 -> periodic.npz"""
import os,sys; D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D+'/../stable_naked'); sys.path.insert(0,'.'); sys.path.insert(0,'../index')
from second import *; from labels import full; from full import S
sys.path.insert(0,D); src=open(D+'/gen.py').read(); src=src[src.index('IJK='):src.index('def cones')]; exec(src)
R='../rising/st/'; out={}
import ent; os.chdir(D); os.chdir(D+'/../stable_naked')
def Q_(s,h):
    th,G_,B=s.fields(h); M=s.ev(ent.x); return [ent.dens(M@(1-B[i]/G_[i]),M@th[i]) for i in range(len(h))]
def per_(T,P,Q):
    n=len(T); os.chdir(D); r=ent.series(np.r_[T-P,T],Q+Q)[n:]; os.chdir(D+'/../stable_naked'); return r
def F_(s,h):
    th,G_,B=s.fields(h); o=[]; I=np.r_[s.AC]; ix=s.x<=1
    for i in range(len(h)):
        mu=1-B[i]/G_[i]; ze=-(s.I@(B[i]*th[i]*s.xi))/B[i]; e=lambda f:s.eC@f
        P=lambda f:f
        # values at x=1 by interpolation: append as last entry
        x=np.r_[s.x,1.]; m,t,z=[np.r_[q,e(q)] for q in (mu,th[i],ze)]; x_=np.minimum(x,1.)
        o.append(feats(m,t,z,x_,lambda f:s.AC@(np.r_[0,f[1:-1]]*s.xi),(s.D@h[i])[0]))
    return np.array(o),G_@s.eC-1,th@s.eC
if __name__=='__main__':
    L=[('1',R+'ref_CT_37.json',1),('2',R+'ref_L_21.json',1),('3',R+'ref_HT_22.json',1),('(2,1)',R+'ref_E_28.json',0),('(3,1)','sol/D3_4.json',0),('(4,1)','sol/D4_12.json',0),('(3,2)','sol/D2_34.json',0)]
    from data import css; h0,xm=css(0); s=S(1,8,14,.04,X1=1.03); K0=Q_(s,h0(s.x)[None])[0]; u=full(L[0][1],1); s,h,P,kp=sample(u,97,8,11); np.savez(D+'/refdens.npz',K0=K0,E1=Q_(s,h))
    for n,f,al in L:
        u=full(f,al); s,h,P,kp=sample(u,97,8,11); F,a,t=F_(s,h); T=np.cumsum(s.W)*P/97; print(n,'P %.4f <a> %.4f'%(P,(a*s.W).mean()),F.shape,flush=True); out['F'+n]=F; out['t'+n]=T; out['G'+n]=per_(T,P,Q_(s,h)); out['a'+n]=a
    for n,f in (('(5,1)','../index/sol/last_s51_81.npz'),('(6,1)','../index/sol/last_s61_113.npz')):
        z=np.load(f); nt,nx=z['h'].shape; ok=False
        for eps in (.04,.03,.02,.05,.025):
            for k in (9,10,11,12,13):
                if (nx-1)%(k-1)==0:
                    for X1 in (1.04,1.02,1.03,1.08,float(z['x'][-1])):
                        s=S(nt,(nx-1)//(k-1),k,eps,W=z['W'],X1=X1)
                        if abs(s.x-z['x']).max()<1e-9: ok=True; break
                if ok: break
            if ok: break
        print(n,ok,eps,k,X1)
        if ok: F,a,t=F_(s,z['h']); P=float(z['P']); out['F'+n]=F; out['t'+n]=np.cumsum(s.W)*P/nt; out['G'+n]=per_(out['t'+n],P,Q_(s,z['h'])); out['a'+n]=a; print(n,'P %.4f <a> %.4f'%(P,(a*s.W).mean()))
    sys.path.insert(0,'../exit_echo'); from data import css
    for n in range(1):
        h0,xm=css(n); s=S(1,8,14,.04,X1=1.03); F,a,t=F_(s,h0(s.x)[None]); out['S%d'%n]=F[0]; print('K_%d a_C %.6f theta_C %.5f (1/k=%.5f)'%(n,a[0],t[0],a[0]**-.5))
    np.savez(D+'/periodic.npz',**out)
