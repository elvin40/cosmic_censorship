"""floating-point eigenpair (s,h) of L(s)h=(O+s)h+A h=0 for solution 1; h normalized. Writes data/mode1.npz (ref pack with a=h) . args: out M N"""
import os,sys; os.environ.setdefault('SH','0.7331796597')
import common; from cols import *
import scipy.linalg as sl
out,Mb,Nb=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); S=float(os.environ['SH']); z=np.load('data/bg1.npz'); cf=json.load(open('cfgm.json'))
def pack(h): np.savez_compressed(out,mu=float(z['mu']),w=z['w'],a=h,H=H,s=common.SH,dist=z['dist'],dmu=z['dmu'])
H=np.zeros(1); pack(np.zeros((4,Mb,Nb),complex)); cf['ref']=out; s=Cols(cf); s.index(); Kc,Nc=cf['Mc']//2,cf['Nc']; n=len(s.ci[0]); U=np.eye(n)
for q in range(n): x=np.zeros((4,Nc,Kc,2)); x[tuple(a[q] for a in s.ci)]=1; U[:,q]+=s.TA(x,0.,0,cf['Mi'],cf['Ni'])[0][s.ci]
lu=sl.lu_factor(U); v=np.random.default_rng(0).standard_normal(n)
for _ in range(6): v=sl.lu_solve(lu,v); v/=np.linalg.norm(v)
print('smallest singular direction residual',np.linalg.norm(U@v),'normalization coefficient',v[s.ig]/abs(v).max())
K=Mb//2; H=np.zeros((4,Nb,K,2))
Hc=np.zeros((4,Nc,Kc,2)); Hc[s.ci]=v/v[s.ig]; H[:,:Nc,:Kc]=Hc; pw=np.array([s.pw(k) for k in range(Nb)])
def arr(H): 
    h=np.zeros((4,Mb,Nb),complex); X=H/pw[None,:,None,None]
    for i in range(4): h[i,SM[i]::2]=(X[i,...,0]+1j*X[i,...,1]).T
    return h
W=(2*s.N.g[0]*s.W(K,Nb,0,1,0))[...,None]; ok=np.ones(H.shape,bool); ok[0,::2]=False; ok[:3,:,0,1]=False
for it in range(7):
    s.ref['a']=arr(H); s.Ma,s.Na=Mb,Nb
    if it==0: s.V=None; f='data/tmpcore.npy'; s.core(f); s.V=np.load(f); os.remove(f)
    r=(H+s.TA(H,0.,0,130,300 if Nb>=200 else 200)[0])*ok; nr=(abs(r)*W).sum(); 
    def V0(z): x=z.copy(); v=(s.V@z[s.ci].astype(np.float32)).astype(float); l=v[s.ig]; v[s.ig]=0; x[s.ci]=v; return x,l
    def Uo(z): x,l=V0(z); return (x/W+s.TA(x/W,l,0,100,180)[0])*W*ok
    b=-r*W; nb=np.linalg.norm(b); Q=[b/nb]; Hs=np.zeros((41,40))
    for k in range(1,31):
        q=Uo(Q[-1])
        for a,c in enumerate(Q): Hs[a,k-1]=np.vdot(c,q); q-=Hs[a,k-1]*c
        Hs[k,k-1]=np.linalg.norm(q); Q.append(q/Hs[k,k-1]); y,rs=np.linalg.lstsq(Hs[:k+1,:k],np.r_[nb,np.zeros(k)],rcond=None)[:2]
        if np.sqrt(rs[0])<1e-9*nb: break
    x,l=V0(sum(a*c for a,c in zip(y,Q))); H=(H+x/W)*ok; common.SH+=l; import cols; cols.SH=common.SH; print('it',it,'|h+T h| %.3e'%nr,'ds %.3e'%l,'s %.16f'%common.SH,'|h|',(abs(H)*W).sum(),'gmres',k,flush=True)
    if it and nr>.3*old: break
    old=nr
pack(arr(H)); a=abs(H).max((0,2,3))/pw; print('decay in n',a[[0,20,40,80,120,min(Nb-2,158)]],'in m',(abs(H)/pw[None,:,None,None]).max((0,1,3))[::10]); mu=float(z['mu']); K_=1.7227262011139106; print('z',np.exp(2*np.pi*common.SH),'rate',2*np.pi*common.SH/K_,'gamma',K_/2/np.pi/common.SH)
