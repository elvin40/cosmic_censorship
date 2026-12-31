"""(1) Exact charge law: int_ray r^2 phi_y dy = -int_cone0 r^2 phi_v dv. (2) Affine length: e^K V = l_V with dl = e^A dr, A=int r phi_r^2 dr on the ray."""
from taylor import *
import ref
def march(v,vp,h):
    N=len(v);X,k=first(vp,h[None]);D=np.zeros((1,N));W=np.zeros((11,1,N));q=[];mk=lambda:np.zeros((1,N))
    def f(D,X,k,i):
        a,b,c=mk(),mk(),mk();ref.rhs(vp,D,X,k,i,N,a,b,c,W);return a,b,c
    rec=[]
    for i in range(0,N-6,2):
        e0=f(D,X,k,i)
        if i==0: ch=np.trapezoid(W[1,0]*W[3,0]) 
        rec.append((i,W[1,0,-1],W[6,0,-1],W[5,0,-1]))
        e1=f(D+e0[0],X+e0[1],k+e0[2],i+1);e2=f(D+e1[0],X+e1[1],k+e1[2],i+1);e3=f(D+2*e2[0],X+2*e2[1],k+2*e2[2],i+2)
        D,X,k=(u+(a+2*b+2*c+d)/3 for u,a,b,c,d in zip((D,X,k),e0,e1,e2,e3))
        D[:,:i+2]=0;k[:,:i+2]=1
    i,r,z,nu=np.array(rec).T;flux=np.trapezoid(r*z,i);r_=np.r_[r[::-1]];dphi=(z/r)[::-1];A=np.r_[0,np.cumsum((lambda g:(g[1:]+g[:-1])/2*2)( (z**2/r/-nu)[::-1]))]
    ea=np.exp(A);l=r_[0]*1+np.sum((ea[1:]+ea[:-1])/2*np.diff(r_));return ch,flux,np.log(l/r[0]),-np.log1p(D[0,-1]/vp[-1])
if __name__=='__main__':
    d=data()
    for nm in ('v','sin 12v','two pulses, opposite','step'):
        gr,f=d[nm]
        for N in (401,801):
            v,vp=gr(N);h=f(v)-f(v)[0]
            if N==401: s=thr(v,vp,h)
            for fr in (.5,.99): c,fl,Ka,K=march(v,vp,fr*s*h);print(nm,N,fr,'charge %.6f flux %.6f sum/abs %.1e | log(l/V) %.4f K near arrival %.4f'%(c,fl,(c+fl)/abs(c),Ka,K),flush=True)
