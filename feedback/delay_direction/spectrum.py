"""Half-echo map of the linearized flow inside the past cone: eigenvalues, right and left leading vectors. Usage: spectrum.py tag"""
import sys
from lib import *
def bgrun(tag,N,Tend=9.5):
    B=BG(tag,N);D=(np.ones((N,1))); return B,march(B,B.h0*(1+B.a),B.R0,B.u0,Tend,D=D,store=2)[1]
def state(B,S,T,M,fac=1.0):                         # background at time T on [0,fac*r_c], M nodes
    i=int(np.argmin([abs(-np.log(B.us-s[0])-T) for s in S])); u,R,h,_=S[i]; Tb=-np.log(B.us-u); C=BG(B.tag,B.N); C.__dict__.update(B.__dict__); C.o=Ops(M); C.N=M
    R1=fac*float(B.rc(Tb)); return C,B.o.ev(h,C.o.x*R1/R),R1,u,Tb
def hmap(B,S,T,M,eps=(1,1,1),length=HE,sign=-1):    # map of dh(r/r_c) over one half echo; sign -1 undoes the sign change of the background
    C,h,R,u,Tb=state(B,S,T,M); out=march(C,h,R,u,Tb+length,D=np.eye(M),eps=eps,store=1,trim=False,cf=12. if M<100 else 12.)[1]
    (u1,R1,h1,D1),(u2,R2,h2,D2)=out[-2:]; t1,t2=[-np.log(B.us-q) for q in (u1,u2)]; f=(Tb+length-t1)/(t2-t1)
    return sign*((1-f)*D1+f*D2),C,h,R,u,Tb
if __name__=='__main__':
    tag=sys.argv[1]
    for N,M in ((128,64),(128,48),(128,96)):
        B,S=bgrun(tag,N)
        for T in (4.0,5.0,6.0):
            P,C,h,R,u,Tb=hmap(B,S,T,M); w=np.linalg.eigvals(P); w=w[np.argsort(-abs(w))][:9]
            print(N,M,'T0 %.3f'%Tb,'ln|w|/half echo',np.round(np.log(abs(w))/HE,4),'\n    w',np.round(w,4),flush=True)
