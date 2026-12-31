"""independent mode count: half-period map of the linearized equation on polynomials in x (dss.floquet), field sampled from dn.py. args: third|second|file nx,.. nt sub"""
from cross import *; import dss
from scipy.interpolate import CubicSpline
def sampled(nm,nt,nx):
    if nm=='second': d=DN(32,192,ymatch=.25,oC=10,w0=.01,cfl=.8); c,H,_=from_two(d,'sol/second_K64.npz')
    elif nm=='thr': d=DN(16,96,ymatch=.25,oC=10,w0=.01,cfl=.8); c,H,_=from_two(d,'sol/thr_two.npz')
    elif 'p4_' in nm: u=np.load(nm)['u']; K=(len(u)-1)//2; d=DN(K,192,ymatch=.25,oC=10,w0=.01,cfl=.8); c,H=u[:-1],np.exp(u[-1])
    else: sg,O,H,e=center_tau(nm); K=32; d=DN(K,192,ymatch=.25,oC=10,w0=.01,cfl=.8); c=np.r_[2/512*np.cos(np.outer(d.w,sg))@O,2/512*np.sin(np.outer(d.w,sg))@O]
    w1,w2=d.lines(c,H); L=d.march(c[:,None],np.array([H]),[w2],keep=True); q=d.cone(L[-1][1][...,0],H); n=d.nt
    lx=np.log(q['XC'])/H; e2=lambda f,t:np.real(np.exp(2j*np.pi*np.outer(t,d.k))@np.fft.fft(f,axis=0)/n); eo=lambda f,t:np.real(np.exp(1j*np.pi*np.outer(t,2*d.k+1))@np.fft.fft((f.T*np.exp(-1j*np.pi*d.tau)).T,axis=0)/n)
    t=np.arange(nt)/nt; T=t.copy()
    for _ in range(4000): T=T+.3*(t-(T-e2(lx,T)))
    XC=e2(q['XC'],T); X=np.array([e2(l[1][0,:,0],T) for l in L])/XC; h=np.array([eo(l[1][1,:,0],T) for l in L]); h0=eo(d.Od@c,T); hC=np.array([eo(z,T) for z in q['h']]); o=dss.X(nx); out=np.zeros((nt,nx))
    for i in range(nt):
        x=np.r_[0,X[:,i]]; y=np.r_[h0[i],h[:,i]]; j=x<.97; sp=CubicSpline(x[j],y[j]); f=o.x<.9; out[i,f]=sp(o.x[f]); yy=1-o.x[~f]; out[i,~f]=sum(hC[k][i]*yy**k for k in range(len(hC)))
    return out,H,q['am']
if __name__=='__main__':
    nm=sys.argv[1]; nt=int(sys.argv[3]); sub=int(sys.argv[4])
    for nx in map(int,sys.argv[2].split(',')):
        h,H,a=sampled(nm,nt,nx); p=dss.Prob(4,nx); p.nt=nt; p.n=nt*nx; u=np.r_[h.ravel(),.5/H]
        w,r=dss.floquet(p,u,sub=sub); print(nm,'nx',nx,'nt',nt*4*sub,'P %.6f 1-<a> %.5f'%(2*H,1-a),'\n   rate, argument/pi:',[(round(float(x),4),round(float(np.angle(z)/np.pi),3)) for x,z in zip(r[:14],w[:14])],flush=True)
