"""Claim 8: the curve phi_u=0 (fixed r) on the threshold solution: which slices it crosses, and its slope against the ingoing null direction (spacelike iff it moves inward faster than the ingoing ray)."""
from rs import *
B,S=bgrun(TAGS[0],128,Tend=7.8); o=Ops(64); TT=np.arange(4.4,6.6,.02); Z=[]
for T in TT:
    C,h,R,u,Tb=state(B,S,T,64); pu=bgf(o,h,1.)[2]; y=np.linspace(0,1,4001); v=o.ev(pu,y); i=np.where(v[1:]*v[:-1]<0)[0]; Z.append((Tb,u,R,[y[j]-v[j]*(y[1]-y[0])/(v[j+1]-v[j]) for j in i],o.ev(o.geo(h)[2],y)))
print('T: zeros of phi_u in x'); print([(round(z[0],2),[round(q,3) for q in z[3]]) for z in Z[::4]])
r=[]
for p,q in zip(Z[:-1],Z[1:]):
    if len(p[3])==1==len(q[3]) and q[1]>p[1]: gb=np.interp(p[3][0],np.linspace(0,1,4001),p[4]); r.append((round(p[0],2),round(p[3][0],3),round((q[3][0]*q[2]-p[3][0]*p[2])/(q[1]-p[1])/(-gb/2),2)))
print('(T, x, dr/du of the curve over dr/du of the ingoing ray; >1 = spacelike)',r[::3])
