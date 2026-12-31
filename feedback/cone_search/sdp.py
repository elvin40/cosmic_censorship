"""Maximize m: P'QP/t - Q >= m I, -I<=Q<=I, in an L2-orthonormal basis of dh modulo translation (gauge dphi(1)=0), n polynomials.
full: any symmetric Q. local: Q=int(-a dh^2 + b (gV/x^3)^2), a>=0, b free, 9 Gaussian hats each. localw: -a w^2/max|w|^2 instead of dh^2. Then sampling test, and size of the admissible error of P."""
from best import *
def run(tag,T,n=16,M=64):
    B,S=bgrun(tag,128,Tend=7.5); K=kit(B,S,T,M); o,h=K['o'],K['h']; Qp,P=quot(K); Ev,Z=ortho(o,n,None,Qp,M); y=(np.polynomial.legendre.leggauss(160)[0]+1)/2; sw=np.sqrt(np.polynomial.legendre.leggauss(160)[1]/2); PZ=P@Z; k=Z.shape[1]
    I=np.eye(k); A=Z.T@Ev.T@Ev@PZ; hats=[np.exp(-((y-c)/.12)**2) for c in np.linspace(0,1,9)]; Vh=sw[:,None]*(o.ev(o.A@np.diag(o.x**2)@K['W'],y))/y[:,None]**2; Wm=sw[:,None]*o.ev(K['W'],y)
    out={}
    for nm,Fm in (('full',None),('local',Ev),('localw',Wm)):
        for t in (100.,1000.,4000.):
            m=cp.Variable()
            if nm=='full':
                # images leave the polynomial space; the projected part is used for Q, the rest is penalized with Q=-1 there
                Q=cp.Variable((k,k),symmetric=True); R=PZ-Z@A; rest=(Ev@R).T@(Ev@R); D=A.T@Q@A/t-rest/t-Q; q0=Q; cons=[]
            else:
                s1=np.linalg.norm(Fm@Z,2)**2; s2=np.linalg.norm(Vh@Z,2)**2; a=cp.Variable(9,nonneg=True); b=cp.Variable(9); f=lambda X,Y:[(X@Y).T@(hh[:,None]*(X@Y)) for hh in hats]
                g0=[-u/s1 for u in f(Fm,Z)]+[u/s2 for u in f(Vh,Z)]; g1=[-u/s1 for u in f(Fm,PZ)]+[u/s2 for u in f(Vh,PZ)]; v=cp.hstack([a,b]); q0=sum(v[i]*g for i,g in enumerate(g0)); D=sum(v[i]*g for i,g in enumerate(g1))/t-q0
            pr=cp.Problem(cp.Maximize(m),[(D+D.T)/2>>m*I,(q0+q0.T)/2<<I,(q0+q0.T)/2>>-I])
            try:
                pr.solve(solver=cp.CLARABEL); e=np.linalg.eigvalsh((q0.value+q0.value.T)/2); out[nm,t]=(round(float(m.value),4),int((e>1e-6).sum()),int((e<-1e-6).sum()))
                if nm=='local' and t==1000. and m.value>1e-3: coef=np.round(v.value/abs(v.value).max(),2).tolist()
            except Exception as ex: out[nm,t]=('solver',str(ex)[:30])
    print(tag[4:],'T %.2f n %d'%(K['T'],n),out); 
    if out['local',1000.][0]!='solver' and out['local',1000.][0]>1e-3: print('    local: a',coef[:9],'b',coef[9:])
    return K,o,Qp,P
if __name__=='__main__':
    for tag,T in ((TAGS[0],4.86),(TAGS[0],4.0),(TAGS[0],4.3),(TAGS[0],4.6),(TAGS[0],5.05),(TAGS[0],5.2),(TAGS[0],5.6),(TAGS[1],4.36)): K,o,Qp,P=run(tag,T); sys.stdout.flush()
    K,o,Qp,P=run(TAGS[0],4.86,24); x0=Qp@K['h']; l=ell(K,o,.45,x0); Ev,Z=ortho(o,24,None,Qp,64); nr0=np.linalg.norm(Ev@x0); PZ=P@Z; print('|P| in L2 %.1f'%np.linalg.norm(Ev@PZ,2),' |l| |x0| %.3f'%(np.linalg.norm(l@Z)*nr0))
    G=(Ev@Z).T@(Ev@Z)/nr0**2/1.24; q0=np.outer(l@Z,l@Z)-G; q1=np.outer(l@PZ,l@PZ)-(Ev@PZ).T@(Ev@PZ)/nr0**2/1.24; ev=np.linalg.eigvalsh(q1-900*q0)[0]; print('min eig of P\'QP-900Q %.1f, |Q| %.2f, admissible L2 operator error of P %.2f'%(ev,abs(np.linalg.eigvalsh(q0)).max(),ev/(2.2*abs(np.linalg.eigvalsh(q0)).max()*np.linalg.norm(Ev@PZ,2))))
    rng=np.random.default_rng(1); f=rng.normal(size=(Z.shape[1],200000)); e=np.linalg.solve(Z.T@Ev.T@Ev@Z,Z.T@Ev.T@Ev@x0); f=f/np.linalg.norm(f,axis=0)*np.linalg.norm(e)*np.exp(rng.normal(size=200000)*.7)*.6+e[:,None]; ins=np.einsum('ij,ij->j',f,q0@f)>=0; v=np.einsum('ij,ij->j',f,q1@f); print('sampling: %d data in the cone, images outside: %d, l(Pf)/l(f) min %.1f'%(ins.sum(),((v<0)&ins).sum(),((l@PZ@f)/(l@Z@f))[ins].min()))
    s=np.eye(1); sh=Qp@np.ones(64); q=(l@sh)**2-np.linalg.norm(Ev@sh)**2/nr0**2/1.24; print('field shift: Q = %.3f (negative: outside the cone), l %.3f, |shift|/|x0| %.3f'%(q,l@sh,np.linalg.norm(Ev@sh)/nr0))
    mu=[(-np.log(0+1e-300),0)]; B,S=bgrun(TAGS[0],128,Tend=7.5); t=np.array([-np.log(B.us-s_[0]) for s_ in S]); mm=np.array([(1-B.o.geo(s_[2])[2]/B.o.geo(s_[2])[1]).max() for s_ in S]); i=[j for j in range(1,len(t)-1) if mm[j]>mm[j-1] and mm[j]>=mm[j+1]]; print('peaks of max mu at T',np.round(t[i],3)); hc=np.array([s_[2][0] for s_ in S]); i=[j for j in range(1,len(t)-1) if (hc[j]-hc[j-1])*(hc[j+1]-hc[j])<0]; print('extrema of the central field at T',np.round(t[i],3))
    B,S=bgrun(TAGS[1],128,Tend=7.5); t=np.array([-np.log(B.us-s_[0]) for s_ in S]); hc=np.array([s_[2][0] for s_ in S]); i=[j for j in range(1,len(t)-1) if (hc[j]-hc[j-1])*(hc[j+1]-hc[j])<0]; print('second family: extrema of the central field at T',np.round(t[i],3))
