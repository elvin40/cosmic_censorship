"""High-frequency limit H->infinity on the plateau: Y_UV=(3/4)Y grows like exp(sqrt3 * proper time), d(tau)^2=dU dV, along timelike paths that stay outside the core curve.
S(p)=largest growth exponent over one period: maximum over paths of nodes on the core curve (straight timelike chord allowed only if it stays outside the core) with the boost identification (U,V)->(U/L,VL).
Output per H: rate limit 1+S/H, and the local growth on C, 1+2 d/dU max_p [S(p)+sqrt3 tau(p,(U,0))], against the measured growth of the leading mode."""
import json,numpy as np; g=lambda n:json.load(open('out/%s.json'%n)); L=2+3**.5; M=80
def run(n):
    r=g(n); H=r['H']; T=np.array(r['curve_T_over_H'])[::2]; x=np.array(r['curve_rho_over_H'])[::2]; U,V=T-x,T+x; m=len(U)-1; q=np.sqrt(U[-1]/U[0]*V[0]/V[-1])
    # three consecutive periods in the flat plane
    P=np.concatenate([np.c_[U[:-1]*L**j,V[:-1]/L**j] for j in (-2,-1,0,1)]); N=len(P); lgx=lambda u:np.interp(np.log(u),np.log(P[:,0]),np.log(-P[:,1]))
    W=np.full((N,N),-np.inf)
    for i in range(N):
        for j in range(i+1,min(N,i+m+1)):
            dU,dV=P[j]-P[i]
            if dV<=0: continue
            s=np.linspace(0,1,14)[1:-1]
            if j==i+1 or (np.log(-(P[i,1]+s*dV))<=lgx(P[i,0]+s*dU)+1e-6).all(): W[i,j]=np.sqrt(3*dU*dV)
    S=np.full(N,-np.inf); i0=m; S[i0]=0                          # longest path from one node of the second period
    for j in range(i0+1,N): S[j]=(S[:j]+W[:j,j]).max()
    lam=1+S[3*m]-S[2*m]
    sg=np.linspace(.1,.9,9); Uq=2*sg+2/(L-1)
    def C(u):
        b=np.linspace(0,1,42)[1:-1]; o=[]
        for i in np.where((P[:,0]<u)&np.isfinite(S))[0]:
            if (np.log(-P[i,1]*(1-b))<=lgx(P[i,0]+b*(u-P[i,0]))+1e-6).all(): o.append(S[i]+np.sqrt(3*(u-P[i,0])*-P[i,1]))
        return max(o)
    e=.08; loc=[1+2*(C(u*L+e)-C(u*L-e))/(2*e)*L for u in Uq]      # evaluated one boost later, where the path is long; derivative rescaled
    return H,lam,loc
if __name__=='__main__':
    for n in ('s3B','s4C','s5B','p6','y7'):
        H,lam,loc=run(n); r=g(n); print('%-4s H %.3f limit rate for this core curve %.3f | 1+c log L %.3f | measured %.3f'%(n,H,lam,1+r['Z_over_H']*np.log(L),r['rates'][0][0])); print('   local growth on C at s/H=.1,...,.9 (limit form):',np.round(loc,2))
