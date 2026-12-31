"""Evolution with refcode/ref.py. For data x*slow+B*pulse and direction x*slow+db*B*pulse: all quantities of (V) at all labels.
V = w''-rho w'+rho^2 w/2, rel = V/(sum of absolute terms); G=1-S'^2/(2SS''); Gn = G/(S/(v-y))."""
from data import *;import sys
def fields(D,vp):
    """D[cone//2,m,ray] Taylor coefficients of r_v dv/dx minus dv/dx -> derivatives w (H,3,N), S (H,3,N)"""
    H,M,N=D.shape;S=np.zeros_like(D)
    for i in range(H):
        cum(D[i],S[i],2*i,N,0)
    f=np.array([1,1,2.])[None,:,None];return -D/vp*f,-S*f
def quant(w,S,v,g=8):
    H,_,N=S.shape;i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];M=(j>=i+g)
    with np.errstate(all='ignore'):
        r=S[:,1]/S[:,0];t=(w[:,2],r*w[:,1],r*r*w[:,0]/2);rel=(t[0]-t[1]+t[2])/(abs(t[0])+abs(t[1])+t[2]);G=1-S[:,1]**2/(2*S[:,0]*S[:,2]);Gn=G/(S[:,0]/(v[None]-v[i]))
    return [np.where(M,q,np.nan) for q in (rel,G,Gn)]
def jets(p,v):
    a,b,ha,hb=th(v,p['eps'],p['A'],p['c'],p['sig']);z=np.zeros_like(v);return np.array([p['x']*ha+p['B']*hb,p['x']*ha+p['db']*p['B']*hb,z])
def runp(p,N,f=.35):
    v,vp=grid(N,p['eps'],p['c'],p['sig'],f);A,E,C,T,last,n=go(v,vp,jets(p,v),store=1,jump=1e9)
    return v,vp,A[:,0],E,C,last==N-1
P1=dict(x=.6,B=.1447,db=-33.31,eps=5.56e-52,A=4.562e-5,c=.05,sig=.004)
P2=dict(x=.6,B=.1364,db=-21.04,eps=6.929e-34,A=4.587e-5,c=.05,sig=.004)
if __name__=='__main__':
    for nm,p in (('P1',P1),('P2',P2)):
        for N in (601,1201):
            v,vp,D,E,C,ok=runp(p,N);w,S=fields(D,vp);rel,G,Gn=quant(w,S,v);y=v[::2]
            print(nm,N,'arrive',ok,'max|c| %.1e'%np.nanmax(C[:,8]),'max mu %.3f'%np.nanmax(C[:,4]),'min rel',np.nanmin(rel),'min G',np.nanmin(G),'min Gn',np.nanmin(Gn))
            for q in (1e-3,1e-1,1,10,1e3,1e10): a=np.argmin(abs(y-q*p['eps']));print('   y/eps %.2g'%(y[a]/p['eps']),'rel at v=1: %.5f'%rel[a,-1],'min over v %.5f'%np.nanmin(rel[a]),'G %.4f'%G[a,-1],flush=True)
