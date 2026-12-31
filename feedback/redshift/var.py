"""Check of the exact first variation (REDSHIFT.md Section 4) in labels (y,v): thdot=(1+kap)th+D, D(v)=f-avg f+avg_w[kap(w)(phi(w)-phi(v))], f_y=K_y D+kap phi_y, and
kap_y=K_y(2-kap_c+2 avg kap)+(e^{-Kc}/r^2) int[th^2(kap+Ldot)+2 th D] g lam dv, Ldot=(log g)dot. Finite differences in s and y."""
from red import *
def cone(a,k,o,r0):                                      # cone from ray o: arrays over labels v>=o with the center added
    B=a[7+1][k];v=np.r_[r0[o],r0[o+1:]];z=lambda q,c:np.r_[c,B[q][o+1:]]
    r=z(0,0.);h=z(4,2*B[4][o+1]-B[4][o+2]);g=z(1,1.);K=z(3,a[6][o]);return v,r,h,g,K
def ci(f,x): return np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(x))]
def test(N,R,f,s,ev=None,d=1e-3):
    r0=grid(R,N);n=q(r0,f(r0)*s)[1]-10;o=np.arange(N//50,n-N//20,2);runs=[run(r0,f(r0)*s*(1+e),E0,o.astype(np.int64)) for e in (-d,0,d)]
    out=[];fold=np.zeros(N);L=None;S1=S2=S3=S0=0.
    for k in range(len(o)):
        c=[cone(a,k,o[k],r0) for a in runs];v,r,h,g,K=c[1];avg=lambda F:np.r_[F[0],ci(F,r)[1:]/r[1:]]
        P=[];T=[]
        for x in c: p=np.r_[x[2][0],ci(x[2],x[1])[1:]/x[1][1:]];P.append(p);T.append(x[2]-p)
        th=T[1];thd=(T[2]-T[0])/(2*d);kap=(c[2][4]-c[0][4])/(2*d);Ld=(np.log(c[2][3])-np.log(c[0][3]))/(2*d)
        # f from hdot: hdot=h+e, e=kap*th+f
        F=(c[2][2]-c[0][2])/(2*d)-h-kap*th
        lhs=thd;DD=F-avg(F)+avg(kap*P[1])-P[1]*avg(kap);rhs=(1+kap)*th+DD;S1=max(S1,np.abs(lhs-rhs)[3:].max());S0=max(S0,np.abs(lhs)[3:].max())
        cur=dict(y=r0[o[k]],v=v,F=F,K=K,phi=P[1],kap=kap,dF=DD);
        I=ci(((kap+Ld)*th**2+2*th*DD)*g,r);ga=np.r_[1,ci(g,r)[1:]/r[1:]];Ky=np.exp(-K[0])*np.r_[0,(g[1:]-ga[1:])/r[1:]]
        cur['R']=np.r_[0,Ky[1:]*(2-kap[0]+2*avg(kap)[1:])+np.exp(-K[0])*I[1:]/r[1:]**2];cur['Ky']=Ky
        if L is not None:                                 # centered differences in y at fixed v
            m=lambda q:L[q][2:];dy=cur['y']-L['y'];A=lambda q:(cur[q]+m(q))/2;D=lambda q:(cur[q]-m(q))/dy;w=slice(N//50,None)
            if len(cur['v'])>N//50+5:
                S2=max(S2,np.abs(D('F')-A('Ky')*A('dF')-A('kap')*D('phi'))[w].max()/max(1e-9,1));S3=max(S3,np.abs(D('kap')-A('R'))[w].max());out.append((np.abs(D('F'))[w].max(),np.abs(D('kap'))[w].max(),D('kap')[w].min()))
        L=cur
    o=np.array(out);print('N',N,'s',s,'| theta-dot: err %.1e size %.2g | f_y: err %.1e size %.2g | kappa_y: err %.1e size %.2g, min kappa_y %.3g'%(S1,S0,S2,o[:,0].max(),S3,o[:,1].max(),o[:,2].min()),flush=True)
if __name__=='__main__':
    ps=.227777427554514
    for s in (.7,.95):
        for N in (1000,2000,4000): test(N,3.,lambda r:gauss(r,ps,.35),s)
