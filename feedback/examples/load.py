"""How to load the saved solutions. load(D) -> Prob p, packed unknown u (u[:p.n]=h on (time node, x node), u[p.n]=1/P). Self-check: residual of the equations."""
import os; from dss import *; H=os.path.dirname(os.path.abspath(__file__))+'/sol/'
def load(D=4.):
    z=np.load(H+('threshold.npz' if D==4 else 'thr_D%.2f.npz'%D)); p=Prob(int(z['nt']),int(z['nx']),N=float(z['D'])-2); return p,z['u']
if __name__=='__main__':
    import json
    for D in (4.,3.8,5.,6.,8.,10.): p,u=load(D); r=abs(p.F(u)).max(); assert r<1e-8; print(D,'residual %.1e'%r,{k:round(float(v),6) for k,v in info(p,u).items()})
    from u1 import U1; z=np.load(H+'u1_w1.9154.npz'); q=U1(z['H'].shape[1]); w=float(z['w']); F=q.f(z['H']); r=abs(w*np.stack([-z['H'][1],z['H'][0]])-F).max(); assert r<1e-8; print('two fields, omega',w,'residual %.1e'%r)
    p,u=load(4.); h=u[:p.n].reshape(p.nt,p.nx)[:,0]; c=np.fft.fft(np.r_[h,-h])/(2*p.nt); json.dump(dict(model='real massless scalar field, D=4, Ric=2 dphi dphi',P=1/u[p.n],time='t=-log r_C(u), one period = [0,P); antiperiodic with P/2',center_function_harmonics={int(k):[2*c[k].real,-2*c[k].imag] for k in range(1,42,2)},convention='phi(center,t)=sum_k A_k cos(2 pi k t/P)+B_k sin(2 pi k t/P), k odd, value [A_k,B_k]'),open(H+'threshold_center.json','w'),indent=1)
