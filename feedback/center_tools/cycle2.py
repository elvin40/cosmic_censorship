"""k-step invariance (cycles of cones). Part 1: cone modulo the shift (0,2.2,-1,4) and fixed-label cone (0,2.2,-3.5,5), k=1,2,3, x0=1.7rho_c. Part 2: cone around psi_1 given by a rule:
K_om={|tau^[psi]-l(psi)tau^_1|<=om*S*l(psi)}, tau^=tau of psi-G(psi)V, G=least-squares coefficient of N on N[V] on (0,x0), psi_1=(sigma S_H)^2 psi_0, N[psi_0]=X^2/(1+X^2), X=x/rho_c(t0), S=sup|tau^_1|, l=coefficient of tau^_1 in L^2(dx). om is the same for all solutions.
Entries: sup over K_om of |tau^[T^k psi]-l tau^_1|/(S l) (needed <om), gain of l, projective diameter. Part 3: narrow perturbations: jump of tau on one ray, factor A/|z|^k. usage: cycle.py state shift(s) part"""
import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../cone_long_period']; from hilbert import *
def rays(c,nm,d,k=1,ny=60):
    """end point and factor A=exp int aB/x dt of rays starting at y at phase d, after k half periods"""
    s,h,H=load(D0+'/st/'+nm); t0=c.t0[d]; y=1-np.geomspace(1e-4,.98,ny); la=np.zeros(ny); x=y.copy(); n=400*k; dt=k*H/n; o=s.o
    def f(t,x):
        th,G,B=o.fields(s.at(h,t%1.)); E=o.ev(np.clip(x,1e-9,1)); b=E@B[0]; a=E@(G[0]/B[0]-1); return x-b,a*b/np.maximum(x,1e-9)
    al=x>0
    for i in range(n):
        t=t0+i*dt/H; k1,l1=f(t,x); k2,l2=f(t+dt/2/H,x+dt/2*k1); x=x+dt*k2; la=la+dt*l2; al&=x>0; x=np.where(al,x,1e-9)
    return y[al],x[al],np.exp(la[al])
if __name__=='__main__':
    nm=sys.argv[1]; tag=os.path.basename(nm)
    for d in [float(v) for v in sys.argv[2].split(',')]:
        parts=sys.argv[3]; c=QN(nm,[d]); x0=1.7*c.rc(c.t0[d]); S0=c.S[d].copy()
        if '1' in parts:
            for lab,K in (('modulo shift',(0.,2.2,-1.,4.)),('fixed label',(0.,2.2,-3.5,5.))):
                c.setx(d,x0) if lab=='modulo shift' else c.f[d].__setitem__('N',c.N0[d]); c.po=c.po0-np.outer(c.V[d],np.zeros(len(c.po0[0]))) if lab!='modulo shift' else c.po
                b=c.mode(d,x0); o=[]
                for k in (1,2,3): c.S[d]=np.linalg.matrix_power(S0,k); r=c.image(d,x0,K); o.append('k=%d %s'%(k,('INVARIANT ' if r['ok'] else 'no ')+'%.2f %.2f %.2f %.2f'%tuple(r['R']) if 'R' in r else r['why']))
                c.S[d]=S0; print('%s shift %.2f x0 %.3f cone %s %s: mode %.2f %.2f %.2f %.2f %s | '%(tag,d,x0,lab,K,*b[:4],'(in cone)' if b[0]>K[0] and b[1]<K[1] and b[2]>K[2] and b[3]<K[3] else '(NOT in cone)')+' | '.join(o),flush=True)
        if '2' in parts or '3' in parts:
            c.setx(d,x0); c.S[d]=S0; V=c.V[d]; x=c.x; ix=c.ix; g=np.geomspace(.005*x0,x0,200); W=c.s.o.ev(g)@c.N0[d]*(x0/g)[:,None]; v=W@V; G=v@W/(v@v); Pr=np.eye(len(x))-np.outer(V,G); Th=c.Th@Pr
            X=x/c.rc(c.t0[d]); A_=np.vstack([c.N0[d],c.mean[None]]); u0=np.linalg.pinv(A_,rcond=1e-10)[:,:len(x)]@(X**2/(1+X**2)); u1=S0@S0@u0; w=c.s.o.I[-1]; t1=Th@u1; t1/=abs(t1).max(); l=(w*t1)@Th/((w*t1)@t1)
            P=c.po0[:,ix]; q0=lambda M:l@M; nx=len(ix); T1=Th@P; l1=l@P; ev=c.ev; e1=ev@t1; f=Th@u1; f1=S0@u1; f1t=Th@f1/(l@f1); defe=abs(f1t-t1).max()
            for om in (.05,.1,.2):
                A=np.vstack([om*l1-(T1-np.outer(t1,l1))[ix],om*l1+(T1-np.outer(t1,l1))[ix]]); A/=abs(A).max(1)[:,None]; sup=LP(A); o=[]
                for k in (1,2):
                    Q=np.linalg.matrix_power(S0,k)@P; lq=l@Q; M=ev@(Th@Q)-np.outer(e1,lq); J=np.arange(0,len(M),3); gmin=-sup(-lq,l1); 
                    if not gmin>0: o.append('k=%d l<=0 in the image'%k); continue
                    r=np.array([max(sup(M[i],lq),sup(-M[i],lq)) for i in J]); i=J[r.argmax()]; qq=r.max(); o.append('k=%d ratio %.4f at x=%.3f %s gain %.3f rate>=%.2f'%(k,qq,c.xs[i],'INVARIANT' if qq<om else 'no',gmin,(k*np.log(abs(c.w[0]))+np.log(gmin))/(k*c.H)))
                    if qq<om and '2' in parts:
                        F=np.vstack([om*lq-M[J],om*lq+M[J]]); hi=np.array([sup(z,lq) for z in F[::4]]); lo=np.array([-sup(-z,lq) for z in F[::4]]); o[-1]+=' Delta<=%.3f'%(2*np.log(hi/lo).max())
                print('%s shift %.2f om %.2f (distance psi_2,psi_1 %.4f): '%(tag,d,om,defe)+' | '.join(o),flush=True)
        if '3' in parts:
            z=abs(c.w[0]); th0=c.f[d]['th']; tt=lambda q:c.s.o.ev(np.maximum(q,1e-9))@th0; o=[]
            for k in (1,2): y,x1,A=rays(c,nm,d,k); r=A*z**0/np.exp(0)/z**k; rN=abs(tt(x1)/tt(y))*A/z**k*y/x1; o.append('k=%d jump of tau: max A/|z|^k %.2e; in units of the N bounds %.2e'%(k,r.max(),np.nanmax(rN)))
            zr=np.where(th0[1:-1]*th0[2:]<0)[0]; print('%s shift %.2f narrow perturbations: '%(tag,d)+' | '.join(o)+' | zeros of theta(t0,.) in (0,1): %d, min|theta|/min(x,rho_c)*rho_c %.3f'%(len(zr),(abs(th0[1:])*np.maximum(1,c.rc(c.t0[d])/c.x[1:])).min()),flush=True)
