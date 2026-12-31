"""General slice r=r0+x^T A x, C=A+JM, Delta=r0+Delta2(x)>0; sigma=r0 H2+sig*H_D+Y (H_D,Y quartic; C x.grad H_D=-D-Cx.B, gauge B=-S J x).
sig=projective weight (sig=0: tube). Returns normalised (Er, Q). r0=cos^2 beta, |x|=sin beta."""
import numpy as np
from hom import J
def Amid(e,c):
    b=2*e*c/(1+4*e*e); d=2*e*e*c/(1+4*e*e); return np.array([[.5+b,d-c],[d-c,.5-b]])
def qmat(C):  # matrix of C x.grad on quartics x^(4-j)y^j
    M=np.zeros((5,5))
    for j in range(5):
        m,n=4-j,j; M[j,j]=m*C[0,0]+n*C[1,1]
        if m: M[j+1,j]+=m*C[0,1]
        if n: M[j-1,j]+=n*C[1,0]
    return M
def HDof(e,c,A):
    C=A+J@np.diag([e+c,e-c]); al,be=e+c,e-c; a,b2,d=A[0,0],2*A[0,1],A[1,1]
    Dq=np.array([a*a+al*al,2*a*b2,b2*b2+2*a*d+2*al*be,2*b2*d,d*d+be*be])
    # B=-S Jx=S(y,-x): Cx.B=S[(C11x+C12y)y-(C21x+C22y)x]
    q=np.array([-C[1,0],C[0,0]-C[1,1],C[0,1]]); CB=np.zeros(5); CB[:3]+=al*q; CB[2:]+=be*q
    return C,np.linalg.solve(qmat(C),-Dq-CB)
def g4(h,x,y): 
    return (4*h[0]*x**3+3*h[1]*x*x*y+2*h[2]*x*y*y+h[3]*y**3, h[1]*x**3+2*h[2]*x*x*y+3*h[3]*x*y*y+4*h[4]*y**3,
            12*h[0]*x*x+6*h[1]*x*y+2*h[2]*y*y,3*h[1]*x*x+4*h[2]*x*y+3*h[3]*y*y,2*h[2]*x*x+6*h[3]*x*y+12*h[4]*y*y)
def ErQ(e,c,A,h2,sig,Y,bet,ph):
    C,HD=HDof(e,c,A); al,be=e+c,e-c; r0=np.cos(bet)**2; x,y=np.sin(bet)*np.cos(ph),np.sin(bet)*np.sin(ph); tr=C[0,0]+C[1,1]
    S=al*x*x+be*y*y; u=A[0,0]*x*x+2*A[0,1]*x*y+A[1,1]*y*y; r=r0+u; c1,c2=C[0,0]*x+C[0,1]*y,C[1,0]*x+C[1,1]*y
    De=r+e*S-c1*c1-c2*c2; 
    De1=2*(A[0,0]*x+A[0,1]*y)+2*e*al*x-2*(c1*C[0,0]+c2*C[1,0]); De2=2*(A[0,1]*x+A[1,1]*y)+2*e*be*y-2*(c1*C[0,1]+c2*C[1,1])
    k1,k2=2*h2[0]*x+h2[1]*y,h2[1]*x+2*h2[2]*y; p=g4([sig*HD[i]+Y[i] for i in range(5)],x,y); q=g4(Y,x,y)
    b1=r0*k1+p[0]+sig*S*y; b2=r0*k2+p[1]-sig*S*x
    b11=2*h2[0]*r0+p[2]+sig*2*al*x*y; b12=r0*h2[1]+p[3]+sig*(S+2*be*y*y); b21=r0*h2[1]+p[3]-sig*(S+2*al*x*x); b22=2*h2[2]*r0+p[4]-sig*2*be*x*y
    X=sig*(r0*r0+2*r0*u)+r0*(c1*k1+c2*k2)+c1*q[0]+c2*q[1]
    X1=sig*r0*4*(A[0,0]*x+A[0,1]*y)+r0*(C[0,0]*k1+C[1,0]*k2+2*h2[0]*c1+h2[1]*c2)+C[0,0]*q[0]+C[1,0]*q[1]+c1*q[2]+c2*q[3]
    X2=sig*r0*4*(A[0,1]*x+A[1,1]*y)+r0*(C[0,1]*k1+C[1,1]*k2+h2[1]*c1+2*h2[2]*c2)+C[0,1]*q[0]+C[1,1]*q[1]+c1*q[3]+c2*q[4]
    N=b1*b1+b2*b2; N1=2*(b1*b11+b2*b21); N2=2*(b1*b12+b2*b22); db=b11+b22
    L=X*X+De*N; L1=2*X*X1+De1*N+De*N1; L2=2*X*X2+De2*N+De*N2
    V1,V2=X*b1-N*c1,X*b2-N*c2; dV=X1*b1+X2*b2+X*db-N1*c1-N2*c2-N*tr
    U1,U2=X*c1+De*b1,X*c2+De*b2; dU=X1*c1+X2*c2+X*tr+De1*b1+De2*b2+De*db
    Er=2*r*sig*X*L+N*L/2-(L*dV-(V1*L1+V2*L2)/2)/2; Es=-(L*dU-(U1*L1+U2*L2)/2)
    Q=De*Er**2-X*Er*Es-N*Es**2/4
    l=np.sqrt(L); s=(2*r*sig*np.abs(X)+N/2+1e-300)*L; return Er/s,Q/(De*s*s),De,X     # normalised
if __name__=='__main__':
    ph=np.linspace(0,np.pi,49); 
    for e in (0,.3,1,3,20):
        for c in (0,.05,.1,.15,.2,.3):
            A=Amid(e,c); C,HD=HDof(e,c,A); Y0=np.linalg.solve(qmat(C),np.array([1,0,2,0,1.])); th=np.linspace(0,np.pi,201)[:,None]; o=[]
            sc=(.25+e*e) if 0 else (.25+e)
            E,Q,De,X=ErQ(e,c,A,np.zeros(3),np.sin(th),[np.cos(th)*v*sc for v in Y0],np.pi/2,ph[None])
            print(e,c,'Delta min',round(De.min(),3),'min Er,Q normalised',E.min().round(3),Q.min().round(3))
