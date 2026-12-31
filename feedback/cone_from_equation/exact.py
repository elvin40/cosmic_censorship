"""Exact solutions of the linearized equation on a stored background, perturbations at fixed central time and fixed r (label of the center).
E_tr ~ e^t V/u_t.. here V=h_t+x h_x; second: h_t in this label = h_t|_x + c V with c'=... (phase); we use the two-dimensional space span(V,h_t) (invariant modulo nothing else).
Reports per solution: zeros of V, V_x, h_t, h_tx, theta, theta^2-mu; kernel sign region; sign of p of the leading mode. usage: exact.py names"""
import os,sys; sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]
import numpy as np, state; from kernel import kern
evm=lambda o,x:o.ev(np.atleast_1d(x))
state.D=D
state.GR.update(s5B=(1000,52,14,.003),s4C=(700,40,14,.008),d32B=(500,34,14,.03),d21B=(400,34,14,.04),d31B=(400,34,14,.04),d41B=(400,34,14,.04))
def sc(f,x,lo=0,tol=1e-6):                               # number of sign changes on (0,1]
    f=f[x>lo]; f=f[abs(f)>tol*abs(f).max()]; return int((np.diff(np.sign(f))!=0).sum())
def main(nm):
    c=state.get(nm); s=c.s; x=s.x; n=c.n; N=70; ii=np.arange(N)*n//N; md=np.load(D+'/../domination/data/%s.npz'%nm); assert abs(md['x']-x).max()<1e-12
    xl=np.exp(np.linspace(np.log(.1*c.rc[c.i0]),0,260)); E=evm(s.o,xl); R=[]
    for i in ii:
        h=s.hs[i]; hx=s.o.D@h; ht=s.f[i]-0; V=ht+x*hx; k,c1,c2,Q,_=kern(xl,E@s.th[i],E@(s.G[i]/s.B[i]-1),E@s.B[i],E@(x*hx)); th=E@s.th[i]; r=k/np.nanmax(abs(k),1)[:,None]; bad=(np.nanmin(r,1)<-1e-3); xb=xl[bad.argmax()] if bad.any() else 1.
        z=lambda f:xl[np.argmax(f<0)] if (f<0).any() else np.nan; e0=np.sign(th[0]); hxl=E@hx
        d=md['d'][i]; # leading mode, label of C -> any label differs by a multiple of V: is there c with p-c V_x of one sign?
        Vx=s.o.D@V; p=s.o.D@d; htx=s.o.D@ht; hh=x>.05*c.rc[c.i0]
        def onesign(p,q):                                # exists c with p-c q >=0 (or <=0) on the nodes hh
            P,G=p[hh],q[hh]; o=[]
            for sg in (1,-1):
                a=sg*P; up=np.min(a[G>0]/G[G>0]) if (G>0).any() else np.inf; dn=np.max(a[G<0]/G[G<0]) if (G<0).any() else -np.inf; o.append(dn<=up)
            return any(o)
        R.append((sc(V,x),sc(Vx,x),sc(ht-ht[0]*0,x),sc(htx,x),z(e0*th),z(c1),xb,onesign(p,Vx),onesign(htx,Vx),onesign(p,np.zeros_like(p))))
    R=np.array(R,float); f=lambda j:'%d-%d'%(R[:,j].min(),R[:,j].max()); hz=~np.isnan(R[:,4]); hm=~np.isnan(R[:,5])
    print('%-5s zeros in (0,1]: V %s V_x %s h_t %s h_tx %s | phases with a zero of theta %.2f, with theta^2<mu somewhere %.2f | first failure of k>=0: median x/rho_c %.2f, share of phases with k>=0 up to C %.2f | first failure / first x with theta^2<mu: min %.2f | share of phases: V_x one sign %.2f, h_tx-cV_x one sign for some c %.2f, p_mode-cV_x one sign for some c %.2f'%(nm,f(0),f(1),f(2),f(3),hz.mean(),hm.mean(),np.median(R[:,6]/c.rc[ii]),(R[:,6]>=1).mean(),np.nanmin(R[:,6]/R[:,5]) if hm.any() else np.nan,(R[:,1]==0).mean(),R[:,8].mean(),R[:,7].mean()),flush=True)
if __name__=='__main__':
    for nm in sys.argv[1:]: main(nm)
