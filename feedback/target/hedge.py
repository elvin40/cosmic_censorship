"""Hedgehog maps, target al*(dF^2 + w(F)^2 dOmega^2). x=log rho, z=1 on C:  (1-z^2)(F''+F'-al F'^3(1+z^2)) = 2 w w'/A, A(1-al(1-z^2)F'^2)=1-2 al w^2.
Part 1: S^3 (curvature 1/al): F_n for n=0,1,2 up to al -> 1/2, by shooting from C with slope b, exterior with stable_naked/hom.py.
Part 2: w = sinh, F, sinh(sqrt3 F): shooting from the center with free amplitude; F and F_x near C. Two tolerances."""
import sys,json; sys.path.insert(0,'../stable_naked')
import numpy as np; from scipy.integrate import solve_ivp; from scipy.optimize import brentq
import hom
def inward(b,al,tol,X=26.):
    s=-1.; e=1e-5; A0=1-2*al
    # g=pi/2-F: near C  F=pi/2+b x, 
    f=lambda x,y:[y[1],2*np.sin(y[0])*np.cos(y[0])/(y[2]*(1-np.exp(2*y[3])))-y[1]+al*y[1]**3*(1+np.exp(2*y[3])),-2*al*y[2]*y[1]**2,1+al*(1-np.exp(2*y[3]))*y[1]**2]
    b1=(b/A0-b+2*al*b**3)/2 if 1 else 0      # F''(C): from (−2x)(F''+F'−2alF'^3)= -2bx/A
    b1=b/A0-b+2*al*b**3
    ev=lambda x,y:abs(y[0]-np.pi/2)-np.pi/2; ev.terminal=True
    return solve_ivp(f,[-e,-X],[np.pi/2-b*e+b1*e*e/2,b-b1*e,A0*(1+2*al*b*b*e),-e],rtol=tol,atol=tol*1e-2,method='DOP853',events=ev)
def nz(b,al,tol):
    q=inward(b,al,tol); return int((np.diff(np.sign(q.y[0]-np.pi/2))!=0).sum()),(np.sign(q.y[0,-1]-np.pi/2) if len(q.t_events[0]) else 0),q
if __name__=='__main__':
    out=open('hedge.jsonl','a')
    def w(**k): out.write(json.dumps(k)+'\n'); out.flush(); print(k,flush=True)
    for al in (() if len(sys.argv)>1 else (0.,.03,.068,.1,.2,.3,.4,.45,.48,.49)):   # any argument: part 2 only
        B=np.geomspace(1e-3,60,600); S=[nz(b,al,1e-9)[:2] for b in B]; got={}
        for i in range(len(B)-1):
            if S[i][1]*S[i+1][1]<0:                    # exit side changes: a regular center in between
                r=[]
                for tol in (1e-9,1e-12):
                    lo,hi,sl=B[i],B[i+1],nz(B[i],al,tol)[1]
                    for _ in range(50):
                        m=(lo+hi)/2; k,sg,_q=nz(m,al,tol)
                        if sg==0: break
                        lo,hi=(m,hi) if sg==sl else (lo,m)
                    r.append((lo+hi)/2)
                q=inward(r[1],al,1e-12); j=np.argmin(np.where(np.arange(len(q.t))>5,q.y[1]**2+2*np.sin(q.y[0])**2,9)); n=int((np.diff(np.sign(q.y[0][:j]-np.pi/2))!=0).sum()); jump=(q.y[1]**2+2*np.sin(q.y[0])**2)[j]
                if jump<1e-4 and n<=2 and n not in got:
                    ex=hom.exterior(r[1],al,1.); got[n]=1; w(target='S3',curv=(1/al if al else None),al=al,n=n,b=r[1],db=abs(r[0]-r[1]),center=float(jump),A_C=1-2*al,ext=ex[0],Aext=ex[2])
    T={'H3 (sinh F)':(np.sinh,np.cosh,1.),'flat (F)':(lambda F:F,lambda F:1.,1.),'SL3 hedgehog (sinh sqrt3 F)':(lambda F:np.sinh(3**.5*F),lambda F:3**.5*np.cosh(3**.5*F),2.)}
    for nm,(W,Wp,l) in T.items():
        for al in (.03,.5,1.,4.):
            row=[]
            for a in np.geomspace(1e-2,10,13):
                v=[]
                for tol in (1e-8,1e-10):
                    x0=-9-np.log(a+1)/l; eps=a*np.exp(l*x0)
                    f=lambda x,y:[y[1],2*W(y[0])*Wp(y[0])/(y[2]*(1-np.exp(2*y[3])))-y[1]+al*y[1]**3*(1+np.exp(2*y[3])),-2*al*y[2]*y[1]**2,1+al*(1-np.exp(2*y[3]))*y[1]**2]
                    stop=lambda x,y:y[3]+1e-6; stop.terminal=True; big=lambda x,y:y[2]-1e-6; big.terminal=True
                    q=solve_ivp(f,[x0,9],[eps,l*eps,1.,x0],rtol=tol,atol=1e-24,method='LSODA',events=[stop,big]); v.append((q.y[0,-1],q.y[1,-1],q.y[2,-1],q.y[3,-1],bool((np.diff(q.y[0])>0).all())))
                row.append(v)
            w(target=nm,al=al,amp=[1e-2,10],Fmin=min(v[1][0] for v in row),monotone=all(v[k][4] for v in row for k in (0,1)),reached=int(sum(v[1][3]>-2e-6 for v in row)),of=len(row),slope_at_1e_6=[min(v[1][1] for v in row),max(v[1][1] for v in row)],FC_over_a_small=row[0][1][0]/1e-2,dtol=max(abs(v[0][0]/v[1][0]-1) for v in row if v[1][3]>-2e-6))
