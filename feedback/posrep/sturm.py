"""Sturm comparison on the last ingoing ray: r''=-q r, q=phi_l^2, l affine from the center. min over the ray of s d_s q/q, s d_s A/A at fixed area radius and at fixed affine length, s d_s Q at fixed l with Q=int r^2 q dl... central differences in s."""
from chk import *
from scipy.interpolate import CubicSpline as CS
def ray(v,vp,h):
    N=len(v);X,k=first(vp,h[None]);D=np.zeros((1,N));W=np.zeros((11,1,N));mk=lambda:np.zeros((1,N));rec=[]
    def f(D,X,k,i):
        a,b,c=mk(),mk(),mk();ref.rhs(vp,D,X,k,i,N,a,b,c,W);return a,b,c
    for i in range(0,N-6,2):
        e0=f(D,X,k,i);rec.append((W[1,0,-1],W[6,0,-1]/W[5,0,-1]))      # r, zeta
        e1=f(D+e0[0],X+e0[1],k+e0[2],i+1);e2=f(D+e1[0],X+e1[1],k+e1[2],i+1);e3=f(D+2*e2[0],X+2*e2[1],k+2*e2[2],i+2)
        D,X,k=(u+(a+2*b+2*c+d)/3 for u,a,b,c,d in zip((D,X,k),e0,e1,e2,e3));D[:,:i+2]=0;k[:,:i+2]=1
    r,z=np.array(rec)[::-1].T;r=np.r_[0,r];z=np.r_[0,z];g=np.r_[0,z[1:]**2/r[1:]];A=CS(r,g).antiderivative()(r);l=CS(r,np.exp(A)).antiderivative()(r);return r,z,A,l
if __name__=='__main__':
    d=data()
    for nm in ('v','v^3','1-(1-v)^6','cos 4pi v','sin 12v','pulse','two pulses, opposite','step','stored minimizer two','stored minimizer cos'):
        gr,f=d[nm];o=[]
        for N in (401,801):
            v,vp=gr(N);h=f(v)-f(v)[0]
            if N==401: s=thr(v,vp,h)
            for fr in (.5,.95):
                e=1e-3;P=[ray(v,vp,s*fr*(1+t)*h) for t in (-e,e)];R=np.linspace(.03,.995,300)*v[-1];a,b=(CS(p[0],p[2])(R) for p in P);m=a>1e-6*a[-1];DA=((b-a)/(2*e)/a)[m].min()
                L=R*min(p[3][-1] for p in P)/v[-1];a,b=(CS(p[3],p[2])(L) for p in P);m=a>1e-6*a[-1];DL=((b-a)/(2*e)/a)[m].min()
                a,b=(CS(p[0],p[1])(R)**2 for p in P);Dq=((b-a)/(2*e)).min()/a.max();o.append('%.3g %.3g %.2g'%(DA,DL,Dq))
        print('%-24s'%nm,'N401 .5:',o[0],'| .95:',o[1],'| N801 .5:',o[2],'| .95:',o[3],flush=True)
