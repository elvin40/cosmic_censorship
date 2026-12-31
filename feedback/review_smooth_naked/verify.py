"""(1) symbolic identities; (2) repeat of extreme scan cases at finer resolution, n=192, M=12; (3) sign-symmetric data; (4) amount of excluded seeds."""
import os; os.environ['OMP_NUM_THREADS']='1'
import sympy as sp; from scan import *
def rep(s):
    H,f,fam,ze,P=data(s,192); c=series(ze,P,12); r=[rays(c,**k) for k in (dict(dt=.005,gap=.015),dict(dt=.0025,gap=.0075))]; r.append(rays(series(ze,P,8),dt=.005,gap=.015)); return s,c['ab'],abs(c['m']),[x[0] for x in r],march(c,rtol=1e-11)[0]
if __name__=='__main__':
    a,t,z=sp.symbols('a t z');q,w,J,B=sp.symbols('q w J B');k=1+a; ds=lambda F:sp.diff(F,a)*k*(t*t-a)+sp.diff(F,t)*q+sp.diff(F,z)*(-a*z-t); Y=a*t+z;b=k*t*(t*t-1)-Y
    print('dq/dt:',sp.expand((a-1)*Y+ds(Y)+(a-1)*q-((2*a-1)*q+b)),' B_s:',sp.expand(ds(b)+a*b-k*t*(t*t-1)**2-(k*(3*t*t-1)-a)*q),' (qJ^2)-w q J^2-w B J^2:',sp.expand(w*((2*a-1)*q+B)*J**2+2*q*J*w*(1-a)*J-w*q*J**2-w*B*J**2),' (1-a)_s:',sp.expand(ds(1-a)-k*(a-t*t)))
    L=[l.strip().split(',') for l in open('scan.csv')]; D={int(l[0]):l for l in L}; N=[l for l in L if l[14]=='naked']; F=lambda l,i:float(l[i])
    A=sorted([l for l in N if F(l,4)<.5],key=lambda l:-F(l,5)/F(l,4))[:12]; Bq=sorted(N,key=lambda l:-F(l,5))[:8]; C=[l for l in N if l[15]=='trapped']; E=[l for l in N if .5<=F(l,4)<.88]; H=[l for l in L if l[13]=='1']; T=[l for l in L if F(l,7)>=1 and l[13]=='0']
    r=np.random.default_rng(0); pick_=lambda X,m:[X[i] for i in r.permutation(len(X))[:m]]
    with Pool(12) as p:
        for nm,S in (('largest ratio',A),('largest mean',Bq),('rays naked, march trapped',C),('naked, .5<=<a><.88',pick_(E,150)),('(H)',pick_(H,100)),('theta0>=1 without (H)',pick_(T,60)),('all, random',pick_(L,300))):
            R=p.map(rep,[int(l[0]) for l in S]); same=[all(x==D[q[0]][14] for x in q[3]) for q in R]; print(nm,len(R),'unchanged in all three repeats',sum(same),'march(M=12) outcomes',{x:sum(q[4]==x for q in R) for x in set(q[4] for q in R)},flush=True)
            if len(S)<=12: [print('   ',q[0],'<a> %.4f m %.4f ratio %.4f'%(q[1],q[2],q[2]/q[1]),q[3],q[4]) for q in R]
            elif sum(same)<len(R): print('   changed:',[(q[0],round(q[1],3),D[q[0]][14],q[3]) for q,s in zip(R,same) if not s])
    fam=np.array([int(l[3]) for l in L]);f=np.array([F(l,2) for l in L]);ab=np.array([F(l,4) for l in L]);n=np.array([l[14]=='naked' for l in L])
    print('sign-symmetric data, naked/total'); 
    for P in (.25,.5,1,2,4): print(P,[('%.1f-%.1f'%(x,x+.1),'%d/%d'%((n&(fam==1)&(f==P)&(ab>=x)&(ab<x+.1)).sum(),((fam==1)&(f==P)&(ab>=x)&(ab<x+.1)).sum())) for x in np.arange(.2,.9,.1)])
    print('data without the symmetry, .49<<a><.51: naked %d of %d'%((n&(fam!=1)&(abs(ab-.5)<.01)).sum(),((fam!=1)&(abs(ab-.5)<.01)).sum()))
    miss=[s for s in range(9000) if s not in D]; b=0
    for s in miss:
        try: b+=series(*data(s)[3:])['ab']>.93
        except Bad: pass
    print('excluded seeds',len(miss),'of these <a> above 0.93:',b,'no periodic solution with 0<1-mu<=1:',len(miss)-b)
