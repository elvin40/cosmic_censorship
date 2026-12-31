"""Labels L1-L9 of INDEX_FORMULA.md from the background fields. Run with $PY after . ../refcode/env.sh"""
import os,sys,json; D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D+'/../stable_naked'); sys.path.insert(0,'.')
from second import *
def full(f,alt):
    u=np.array([z for z in json.load(open(f)) if 'u' in z][-1]['u'])
    if not alt: return u
    k=(len(u)-2)//2; K=2*k; w=np.zeros(2*K+2); w[0:K:2]=u[:k]; w[K:2*K:2]=u[k:2*k]; w[-1]=u[-1]+np.log(2); return w
zc=lambda f:int(np.sum(f*np.roll(f,-1)<0)); ext=lambda f:zc(np.roll(f,-1)-f)
def wind(a,b): z=a+1j*b; return float(np.angle(np.roll(z,-1)/z).sum()/2/np.pi)
def lab(n,f,alt,nt):
    u=full(f,alt); s,h,P,kp=sample(u,nt,8,11); th,G_,B=s.fields(h); g1=(G_@s.eC)[:,None]; Dt=lambda q:s.D1@q/P
    a=G_@s.eC-1; F=Dt(h@s.AC)+kp; tc=th@s.eC; b=h[:,0]; pc=h@s.A.T
    # phi_t at fixed x; phi_x=theta/x. at fixed r: phi_t|_r = phi_t|_x + x phi_x (x=r e^t). center: h_t with h(0)=phi_c
    ph_r=Dt(pc)+kp+th; hx=h@s.D.T; i=(s.x>.02)&(s.x<.985); c1=Dt(b)+kp   # rate of phi_c in t; one period is one loop
    # the rate in central proper time U differs by a positive factor. second derivative through s=time order: winding only needs sign
    U_=1/(1/g1[:,0]);  c2=Dt(c1)
    sl=lambda q:[int(np.sum(r[1:]*r[:-1]<0)) for r in q[:,i]]
    r=dict(P=P,k=kp,am=(a*s.W).mean(),L1=zc(c1),L2=zc(tc),L3=wind(F,tc),L4=wind(c1,c2),L8=(ext(a),ext(tc)),L6={m:(min(v),max(v)) for m,v in (('theta',sl(th)),('phi_u',sl(ph_r)),('h_x',sl(hx)))}); r['L5']=r['L3']-r['L4']; r['L7']=int(r['am']/(1-r['am'])); T=s.t(P) if 0 else np.cumsum(s.W)*P/nt; r['zeros F']=zc(F); r['F range']=(F.min(),F.max()); r['th range']=(tc.min(),tc.max())
    # radius up to which winding of (phi_t+..,theta) equals the central one
    return r
if __name__=='__main__':
    R='../rising/st/'; S_=[('1',R+'ref_CT_37.json',1,1),('2',R+'ref_L_21.json',1,3),('3',R+'ref_HT_22.json',1,5),('3.940',R+'ref_E_28.json',0,2),('4.580','sol/D3_4.json',0,3),('5.153','sol/D4_12.json',0,4),('9.227','sol/D2_34.json',0,4)]
    for n,f,al,N in S_:
        for nt in (97,145):
            r=lab(n,f,al,nt); print(n,'N',N,'nt',nt,{k:(round(v,3) if isinstance(v,float) else v if not isinstance(v,tuple) else tuple(round(float(q),3) for q in v)) for k,v in r.items()},flush=True)
