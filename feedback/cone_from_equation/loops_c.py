"""Exact linearized operator in two labels on loops h(t+H)=-h(t): L (label fixed at C, b(1)=0) and L_c = L+V_op x b_c(1) (label fixed at the center, i.e. perturbation at fixed central time and fixed r).
If h solves the field equation, V_op=(B/x)(sigma+a theta)=h_t+x h_x is a mode and both labels have the same multipliers modulo V. On a loop V_op != h_t+x h_x and the term -V_op b_c(1) is a feedback.
Also: defect of the mass law and of the shift.  usage: loops_c.py"""
import os,sys; sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../domination']
from loops import *
D=os.path.dirname(os.path.abspath(__file__))        # loops.py defines its own D
def ops(g,h):
    o=g.o; J=o.rhs(h,True)[1]; th,G,B=o.fields(h); a=G/B-1; n=o.nx; Th=np.eye(n)-o.A; V=(B*(h@o.D.T))+(G-B)*th*o.xi; b1=[]
    for i in range(len(h)):
        Ga=o.I@((2*th[i]*o.xi)[:,None]*Th); m=Ga-(o.A@(G[i][:,None]*Ga))/B[i][:,None]; b1.append(o.I[-1]@(((1+a[i])*o.xi)[:,None]*m))
    b1=np.array(b1); return J,J+V[:,:,None]*b1[:,None,:],V,b1,a,B,th
def rates(g,J,k=5):
    e=H/g.n/2; I=np.eye(g.o.nx); W=np.linalg.solve(I-e*J,I+e*J); M=I
    for w in W: M=w@M
    Q=M[1:,1:]-M[:1,1:]; r=np.linalg.eigvals(Q); r=r[np.argsort(-abs(r))][:k]; return np.log(abs(r))/H,r
if __name__=='__main__':
    p2=np.load(D+'/../domination/data/loop2.npz')['p']; p3=np.load(D+'/../domination/data/loop3.npz')['p']
    for g in (Grid(3,16,200),Grid(4,18,400)):
        L=[('%.2f*sol1'%s,s*g.h0) for s in (1.,.9,.8,.7,.6,.56,.5,.4,.3)]+[('loop2',g.h0+g.basis(p2,14,12)),('loop3',g.h0+g.basis(p3,28,12))]
        for nm,h in L:
            J,Jc,V,b1,a,B,th=ops(g,h); W=g.dt(h,-1)+g.o.x*(h@g.o.D.T); d=abs(V-W).max()/abs(W).max(); r,z=rates(g,J); rc,zc=rates(g,Jc); s=lambda z:''.join('c' if abs(q.imag)>1e-6*abs(q) else '-+'[int(q.real>0)] for q in z)
            print('nx %d n %d %-10s <a_C> %.3f | label C: %s %s | label center: %s %s | shift defect sup|V_op-(h_t+xh_x)|/sup %.2f'%(g.o.nx,g.n,nm,a[:,-1].mean(),np.round(r,3),s(z),np.round(rc,3),s(zc),d),flush=True)
