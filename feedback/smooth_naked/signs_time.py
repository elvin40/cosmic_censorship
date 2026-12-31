"""Zero times of d_u h at fixed r, at the center and at the cone, and the number of sign changes inside the cone: threshold background."""
import sys; sys.path[:0]=['.','../delay_direction','..']
from lib import *
def sc(v): s=np.sign(v); return int((np.diff(s)!=0).sum())
for tag in ('200_0.35_3.0','200_0.6_3.5'):
    B=BG(tag,128); S=march(B,B.h0*(1+B.a),B.R0,B.u0,8.2,store=8)[1]; o=B.o; X=np.linspace(0,1,1200); D=[]
    for u,R,h,_ in S:
        T=-np.log(B.us-u)
        if T<5: continue
        k,a=o.rhs(h); ht=k-o.x*(o.D@h)*a; xc=float(B.rc(T))/R; v=o.ev(ht/R,X*xc)*np.exp(-T); D.append((T,v[0],v[-1],sc(v),abs(v).max()))
    D=np.array(D); T=D[:,0]; z=lambda c:T[1:][np.diff(np.sign(D[:,c]))!=0]
    print(tag,'zeros at center',np.round(z(1),3),'at cone',np.round(z(2),3)); 
    m=(T>5.2)&(T<5.2+HE); n,c=np.unique(D[m,3],return_counts=True); print('   sign-change count over one half period: fraction of time',dict(zip(n.astype(int).tolist(),np.round(c/m.sum(),3).tolist())))
