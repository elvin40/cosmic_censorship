"""delta(div dK')=-nu(div h-d tr h) for the perturbed homothety, on the Kasner mode nu=2/3 plus a non-harmonic gauge term."""
from jets import *
z=lambda T:max((abs(a.v()) for a in T),default=0)
# perturbed homothety: d*dK' = -nu(div h - d tr h), K'=K+i_Kh, on the Kasner mode nu=2/3, plus a gauge term to make div h nonzero
geo,K,(T,x,y,s)=kasner((1,Q(1,2),Q(2,3),Q(-3,5))); nu=Q(2,3)
h=[[j(0)]*4 for _ in R4]; h[1][3]=h[3][1]=T**-2*y
V=[T**-5*x,j(0),T**-5*x*0+T**-1*y*0,j(0)]   # T^-5 x d_T: [K,V]=-nu V, not harmonic
kl=geo.low(V); Dk=geo.D1(kl); h=[[h[i][l]+Dk[i][l]+Dk[l][i] for l in R4] for i in R4]
LKh=[[su(K[q]*h[i][l].d(q)+h[q][l]*K[q].d(i)+h[i][q]*K[q].d(l) for q in R4)-(2-nu)*h[i][l] for l in R4] for i in R4]
D=geo.D2(h); divh=[su(geo.G[a][b]*D[a][b][c] for a in R4 for b in R4) for c in R4]; tr=su(geo.G[a][b]*h[a][b] for a in R4 for b in R4)
eta=[divh[c]-tr.d(c) for c in R4]
def maxw(e):
    g2=[[geo.g[i][l]+e*h[i][l] for l in R4] for i in R4]; G2=Geo(g2,j(1)); HH=G2.dform(G2.low(K)); DD=G2.D2(HH)
    return [su(G2.G[a][b]*DD[a][b][c] for a in R4 for b in R4).v() for c in R4]
e=Q(1,10**9); A=maxw(e); B=maxw(-e); d=[float((A[c]-B[c])/(2*e)) for c in R4]
print('perturbed: L_Kh=(2-nu)h',z(sum(LKh,[]))==0,'linRic=0',z(sum(geo.riclin(h),[]))==0,'\n  delta(div dK)=',d,'\n  -nu(div h-d tr h)=',[float(-nu*q.v()) for q in eta])
