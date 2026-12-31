"""Search for a function G of the local variables (length dimension) with: nu + G_y pointwise convex, -G convex, G(y=0) convex. Then v-y-r = int(nu-1+G_y)dy - G(y) + G(0) would be convex.
LP over coefficients |a|<=1 of features r*lam^i*om^j*(g or c/lam..)*..., constraint = second differences of pairs at labels, each row scaled by its own size. Objective: largest t with all rows >= t*scale(-) . t>=0 needed. Trained on half of the pairs, tested on the rest.
Second problem: the same without the sign condition on -G (only: is there any G with nu+G_y pointwise convex and nontrivial?)."""
from flds import *;import itertools as it;from scipy.optimize import linprog
from multiprocessing import get_context
N=241
def feats(B,I,J):
    r,l,om,L,Z,M,C,K=[B[k][I,J] for k in('r','lam','om','L','Z','M','C','K')];q={}
    for n,x in {'1':1,'lam':l,'1/lam':1/l,'om':om,'1/om':1/om,'mu^2':(1-om)**2,'L':L,'Z':Z,'K':K,'gbar':np.exp(L)*om,'g':np.exp(L),'log om':np.log(om),'C':C,'c':C*np.exp(L),'nu':C*np.exp(L)*om,'1/g':np.exp(-L),'1/gbar':np.exp(-L)/om,'b':l/om,'L mu':L*(1-om),'K mu':K*(1-om)}.items():
        q['r*'+n]=r*x;q['M*'+n]=M*x
    for n,x in {'lam':l,'K':K,'Z':Z,'L':L,'C':C,'mu':1-om}.items(): q['v*'+n]=B['v'][J]*x
    return np.array(list(q.values())),list(q)
def job(sd):
    kind,x,f1,f2=pair(sd);v=np.linspace(0,1,N);A=[base(v,h) for h in (f1(v),f2(v),(f1(v)+f2(v))/2)]
    if any(a is None for a in A): return None
    for a in A: a['v']=v
    I,J=np.meshgrid(np.arange(6,N-6,12),np.arange(12,N,12),indexing='ij');o=J>I+8;I,J=I[o],J[o];D=lambda f:f(A[0])+f(A[1])-2*f(A[2]);d=2*v[1]
    G=D(lambda a:feats(a,I,J)[0]);Gy=D(lambda a:(feats(a,I+1,J)[0]-feats(a,I-1,J)[0])/d);nu=D(lambda a:(a['r'][I-1,J]-a['r'][I+1,J])/d);j=np.arange(12,N,12);G0=D(lambda a:feats(a,0*j,j)[0]);return nu,Gy,G,G0
if __name__=='__main__':
    with get_context('fork').Pool(4) as p: R=[q for q in p.map(job,range(160)) if q]
    nm=feats({**base(np.linspace(0,1,41),.1*np.linspace(0,1,41)),'v':np.linspace(0,1,41)},np.array([1]),np.array([20]))[1]
    def rows(R,mode):
        A=[];b=[]
        for nu,Gy,G,G0 in R:
            s=np.abs(nu).max();A.append(Gy.T/s);b.append(nu/s)
            if mode: s1=np.abs(np.r_[nu]).max();A+= [-G.T/s1,G0.T/s1];b+=[0*G[0],0*G0[0]]
        return np.concatenate(A),np.concatenate(b)
    h=len(R)//2;n=len(nm);print('pairs',len(R),'features',n,'| without G: worst nu row (scaled) %.3e'%rows(R,0)[1].min())
    for mode in (0,1):
        A,b=rows(R[:h],mode);T,tb=rows(R[h:],mode)
        for bound in (1,10,100):
            # A a + b >= -t, minimize t>=0
            q=linprog(np.r_[np.zeros(n),1],A_ub=np.c_[-A,-np.ones(len(A))],b_ub=b,bounds=[(-bound,bound)]*n+[(0,None)],method='highs');a=q.x[:n];e=T@a+tb;print('mode',mode,'coefficients bounded by',bound,': worst scaled violation train %.3e, test %.3e, share of test rows below -1e-6: %.4f'%(q.x[-1],-e.min(),(e<-1e-6).mean()),flush=True)
        o=np.argsort(-abs(a))[:12];print('   largest coefficients:',[(nm[i],round(float(a[i]),2)) for i in o])
