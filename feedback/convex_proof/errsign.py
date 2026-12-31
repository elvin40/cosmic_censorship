"""Sign of the remainder form Err = D^2K - Main - Square and of Main on the tent basis (M cells): smallest eigenvalue relative to Hess K2. Richardson in the grid (first-order offset of omitted end rows)."""
from check import *
def forms(k,x,fr,Mc,q):
    R,f=EL.L()[k];V=fr*R;v0=np.linspace(0,R,1201);s=EL.thr(v0,f(v0+1e-300),1e-9)*x;N=Mc*q+1;v=np.linspace(0,V,N);h=s*f(v+1e-300);B=tents(Mc,q);n=len(B);T={}
    for i in range(n):
        for j in range(i+1): d=B[i]+(B[j] if i!=j else 0);T[i,j]=np.array([*decomp(v,h,d)[:3],2*K2(v,d)])
    X=np.zeros((4,n,n))
    for i in range(n):
        X[:,i,i]=T[i,i]
        for j in range(i): X[:,i,j]=X[:,j,i]=(T[i,j]-T[i,i]-T[j,j])/2
    return X,run(v,h,0*h)[0][-1]
if __name__=='__main__':
    for k,x,fr in (('control',.3,1.),('control',.9,1.),('control',.99,.7),('pair',.9,1.),('pair',.9,.6),('rand1',.9,.85),('rand1',.99,1.),('rand3',.9,1.),('inner',.9,1.),('inner',.99,.7),('ker',.9,1.)):
        r=[forms(k,x,fr,12,q) for q in (12,24,48)];o=[]
        for a,b in ((0,1),(1,2)):
            X=2*r[b][0]-r[a][0];W=r[b][0][3];w,U=np.linalg.eigh(W);m=w>1e-7*w[-1];P=U[:,m]/np.sqrt(w[m]);e=lambda A:np.linalg.eigvalsh(P.T@A@P);E=X[0]-X[1]-X[2];o.append('Err [%.4f,%.3g] Main min %.4f Hess min %.4f'%(e(E)[0],e(E)[-1],e(X[1])[0],e(r[b][0][0])[0]))
        print(k,x,'V/R',fr,'K %.3f'%r[2][1],' | '.join(o),flush=True)
