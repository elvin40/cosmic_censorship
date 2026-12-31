"""Conservation of the symplectic current for (amplitude, second datum), (amplitude, scaling); identities (S), (T), (A), (K), (W), (Q). Usage: check1.py"""
from pair import *
import ev_lines as EL
def test(name,R,f,s,N,e=1e-3):
    v=np.linspace(0,R,N+1);h=s*f(v+1e-300);w=.05*np.cos(2.3*v)*np.exp(-(v/(.6*R))**2)
    b,p,m,p2,m2=S(v,h),S(v,h*(1+e)),S(v,h*(1-e)),S(v,h+e*w),S(v,h-e*w);o={}
    I=[0,N//5,N//2,4*N//5];r1=dlt(p.ray(),m.ray(),e);r2=dlt(p2.ray(),m2.ray(),e);rs=scale(b.ray())
    for nm,g in (('amp x datum2',lambda i:dlt(p2.cone(i),m2.cone(i),e)),('amp x scaling',lambda i:scale(b.cone(i)))):
        rr=r2 if 'dat' in nm else rs;F=[]
        for i in I: d1=dlt(p.cone(i),m.cone(i),e);F.append(trap(J(d1,g(i)),v[i:])+trap(J(r1,rr)[:i+1],v[:i+1]))
        F.append(trap(J(r1,rr),v));o[nm]=(max(F)-min(F),max(abs(x) for x in F))
    # ray and cone functions at fixed r. t=log r
    r,ph,lg,lb,K,hh=b.A[:,:,-1];rd,pd=[(p.A[k,:,-1]-m.A[k,:,-1])/(2*e) for k in (0,1)];pr=D(ph,v)/(-np.exp(lb-b.Kc));psi=pd-pr*rd
    r0,p0,lg0,lb0,_,h0=b.A[:,0];th=h0-p0;V=R
    rint=lambda F:-trap(F,r);l1=lambda q:np.log(1-(1-np.exp(q.A[3,0,-1]-q.A[2,0,-1])))   # log(1-mu0(V))
    T2=(l1(p)-l1(m))/(2*e);
    pst=D(psi,v)/(-np.exp(lb-b.Kc))     # d psi/dr on the ray
    Kv=K[-1];kap=(p.Kc[-1]-m.Kc[-1])/(2*e);Din=rint(r*pr**2);T1=2*rint(r*pr*pst)
    o['K = Din+log(1-mu0)']=(Kv-Din-l1(b),Kv);o['kap = T1+T2']=(kap-T1-T2,kap)
    lin=rint(r*r*pr*(r*pst+psi));lout=trap(r0*th*(th+p0),r0);o['(S) scaling']=(lin+lout+.5*V*V*T2,.5*V*V*abs(T2))
    o['shift charge']=(rint(r*r*pr)+trap(r0*th,r0),trap(r0*th,r0))
    rdA=(p.A[0]-m.A[0])/(2*e);ec=np.exp(-b.Kc)[:,None];lam=np.exp(-b.A[4]);R_=b.A[0];thA=b.A[5]-b.A[1]
    def bulk(F): return trap(np.array([trap(F[i,i:],v[i:]) if i<N else 0. for i in range(N+1)]),v)
    phy=np.zeros_like(R_)
    for j in range(2,N+1): phy[:j+1,j]=D(b.A[1][:j+1,j],v[:j+1])
    # r phi_v = theta lam
    o['(A) amplitude']=(rint(r*r*(pst*ph-pr*psi))-2*rint(r*r*pr*pr*rd)+4*bulk(phy*thA*lam*rdA),abs(rint(r*r*pst*ph)))
    o['(V) volume']=(bulk(4*np.exp(b.A[2]-b.A[4])*ec)-2*V*V,2*V*V)
    o['(E) phi*phi']=(2*bulk(R_*phy*thA*lam)+trap(r0*p0*th,r0)+rint(r*r*ph*pr),trap(abs(r0*p0*th),r0))
    i=N//5;q,_=b.cone(i);dq=dlt(p.cone(i),m.cone(i),e)[0];rc=q[0];thc=thA[i,i:];phr=np.r_[0,thc[1:]/rc[1:]];phr[0]=2*phr[1]-phr[2];ps=dq[2]-phr*dq[0]
    gb=np.exp(b.A[3,i,i:]);Yv=phy[i,i:]/np.exp(-b.Kc[i]);Y=Yv/2+gb/2*phr       # central time du=2e^{-Kc}dy; Y=d_u phi at fixed r
    mm=lambda q:q.A[0,i,i:]/2*(1-np.exp(q.A[3,i,i:]-q.A[2,i,i:]));dm=(mm(p)-mm(m))/(2*e)-D(mm(b),v[i:])/np.exp(-b.A[4,i,i:])*dq[0]
    j=len(rc)*2//3;C=trap((rc**2*(D(ps,rc)*Y-D(Y,rc)*ps))[:j+1],rc[:j+1]);g=np.exp(b.A[2,i,i:]);o['(T) translation']=(g[j]*dm[j]-C+rc[j]**2*ps[j]*(Y[j]-gb[j]*phr[j]),g[j]*abs(dm[j]))
    print(name,'s/s* or s',round(s,5),'N',N,'max mu %.3f K %.3f kap %.3f'%(b.mx,Kv,kap));[print('    %-22s err %+.2e  size %.3g'%(k,x[0],x[1])) for k,x in o.items()];sys.stdout.flush()
if __name__=='__main__':
    for nm,(R,f,s) in EL.few().items():
        for N in (200,400,800): test(nm,R,f,s,N)
