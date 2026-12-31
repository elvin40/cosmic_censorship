"""Quadratic form of the twist response of the diamond area, o at T=0 on the axis, p at proper time tau, on a polarized base. Basis of twist data (om, om_t). Response = d/d(eps^2) of A(tau)/(pi tau^2) at fixed tau, by symmetric use of eps and 2 eps (Richardson).
usage: cylq.py amp  (base psi=amp*G(1.2,.5))"""
from cyl import *
import sys
def data(R):
    G=lambda c,w:np.exp(-((R-c)/w)**2)+np.exp(-((R+c)/w)**2);z=0*R
    return [(G(0,.5),z),(G(.8,.4),z),(G(1.5,.4),z),(G(2.2,.4),z),(z,G(0,.5)),(z,G(.8,.4)),(z,G(1.5,.4)),(z,G(2.2,.4))]
def Atau(S,taus,h,n=20):
    """A/(pi tau^2) at the given proper times"""
    tt=S.tau();Tm=S.T;m=[];
    out=[]
    for t in taus:
        T1=CS(tt(Tm),Tm)(t);j=int(round(T1/h));js=[j-1,j,j+1,j+2] if T1>j*h else [j-2,j-1,j,j+1];y=[S.diamond(0,q,n)[0]/np.pi/tt(Tm[q])**2 for q in js];out.append(np.polyfit(tt(Tm[js])-t,y,3)[-1])
    return np.array(out)
if __name__=='__main__':
    amp=float(sys.argv[1]);N=int(sys.argv[2]) if len(sys.argv)>2 else 321;R=np.linspace(0,8,N);h=R[1];G=lambda c,w:np.exp(-((R-c)/w)**2)+np.exp(-((R+c)/w)**2);psi=amp*G(1.2,.5);z=0*R
    taus=np.array([1.,2.,3.]);D=data(R);n=len(D);f=lambda o,ot,e:Atau(Sol(R,psi,z,e*o,e*ot,6.),taus,h);A0=f(z,z,0.);print('A0/(pi tau^2)',A0,flush=True)
    q=lambda o,ot:(16*(f(o,ot,.1)-A0)/.01-(f(o,ot,.2)-A0)/.01)/12
    Q=np.zeros((3,n,n))
    for i in range(n):
        for j in range(i,n):
            Q[:,i,j]=q(*D[i]) if i==j else q(D[i][0]+D[j][0],D[i][1]+D[j][1])
    for i in range(n):
        for j in range(i+1,n): Q[:,i,j]=Q[:,j,i]=(Q[:,i,j]-Q[:,i,i]-Q[:,j,j])/2
    np.save('cylq_%g_%d.npy'%(amp,N),Q)
    for k in range(3):
        e,U=np.linalg.eigh(Q[k]);print('tau',taus[k],'diag',np.round(np.diag(Q[k]),5),'\n   eig',np.round(e,6),'\n   lowest vector',np.round(U[:,0],3),flush=True)
