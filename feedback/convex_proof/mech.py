"""Mechanism test at fixed labels (y,v). On a cone r_v = b - b M/r, b = lam/(1-mu), M = 2m. If b is concave and sqrt(b M) convex in the data, then r is concave (comparison).
Hessians (tent basis on the support) of r, lam, b, e^-Z = b(y,v)/b(0,v), M, sqrt(M), sqrt(bM). T = distance of the pulse from the center in units of its width (T large: data at past null infinity).
Output: worst signed eigenvalue ratio: for quantities expected concave, max eig/max|eig|; convex, -min eig/max|eig|. Positive = violation. Last: worst violation of sqrt(bM) with position."""
from gauge import *
def sq(a): s=np.sqrt(a[0]);return (s,a[1]/2/s,a[2]/2/s-a[1]**2/8/s**3)
def q2(v,h,d):
    O=fields(v,h,d);N=len(v);K,H,r,L,k=[Jt(*O[i]) for i in range(5)];Kc=Jt(*[np.diag(x)[:,None]*np.ones((1,N)) for x in K.a])
    with np.errstate(all='ignore'):
        lam=J1(ex,K.s(-1));mu=k*r*J1(inv,J1(ex,L)*J1(ex,Kc.s(-1)));om=Jt(1-mu.a[0],-mu.a[1],-mu.a[2]);b=lam*J1(inv,om);b0=Jt(*[x[:1]*np.ones((N,1)) for x in b.a]);M=mu*r;bM=b*M
        return {'r-':r.a,'lam-':lam.a,'b-':b.a,'eZ-':(b*J1(inv,b0)).a,'M+':M.a,'sqM+':sq(M.a),'sqbM+':sq(bM.a)}
def go(T,shape,x,n1,cells=8,q=14):
    g=T*(1-np.geomspace(1,.5/(cells*q)/max(T,1e-9),int(18*np.log(max(T*cells*q,2))))) if T else np.array([]);w=np.linspace(0,1,cells*q+1);v=np.r_[g,T+w] if T else w;N0=len(g);t=np.arange(len(w))/q
    B=np.array([np.r_[np.zeros(N0),np.clip(1-np.abs(t-i),0,None)] for i in range(1 if T else 0,cells+1)]);h=np.r_[np.zeros(N0),shape(w)];h=h*EL.thr(v,h,1e-9)*x;n=len(B);S={}
    for i in range(n):
        for j in range(i+1): S[i,j]=q2(v,h,B[i]+(B[j] if i!=j else 0))
    out={};pos={}
    for iy in list(N0+(np.array([.05,.2,.35,.5,.65,.8,.9])*cells*q).astype(int))+([N0//4,N0//2,N0-8] if T else []):
        for iw in N0+(np.array([.2,.4,.6,.8,.9,1.])*cells*q).astype(int):
            if iw<iy+4: continue
            for z in S[0,0]:
                X=np.zeros((n,n))
                for i in range(n):
                    X[i,i]=2*S[i,i][z][2][iy,iw]
                    for j in range(i): X[i,j]=X[j,i]=S[i,j][z][2][iy,iw]-S[i,i][z][2][iy,iw]-S[j,j][z][2][iy,iw]
                e=np.linalg.eigvalsh(X);s=np.abs(e).max()+1e-300;val=e[-1]/s if z[-1]=='-' else -e[0]/s
                if s>1e-10 and val>out.get(z,-9): out[z]=val;pos[z]=(v[iy]-T,v[iw]-T)
    return 'T %g x %g: '%(T,x)+' '.join('%s %.4f(%.2f,%.2f)'%(z,out[z],*pos[z]) for z in out)
if __name__=='__main__':
    sh={'bump':lambda w:np.sin(np.pi*w)**2,'osc':lambda w:np.sin(np.pi*w)**2*np.cos(7*w),'late':lambda w:w*w*(1.02-w)*3}
    for nm,f in sh.items():
        for T in (0,3,30):
            for x in (.1,.5,.9): print(nm,go(T,f,x,0),flush=True)
