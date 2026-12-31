# Rational rounding of storage-function certificates. Problem = unknown scalars z (free), PSD blocks, nonneg scalars, linear identities.
import numpy as np,cvxpy as cp,scipy.sparse as sp,sys,pickle
from fractions import Fraction as Fr
class Prob:
    def __init__(s):s.n=0;s.terms={};s.rhs={};s.blocks=[];s.nn=[];s.lin=[];s.names={}
    def free(s,name):s.names[name]=s.n;s.n+=1;return s.n-1
    def put(s,p,i,rp=0,c=1):   # add c*z_i*p*rho^rp to the identity  "sum = 0"; i=None constant
        for k,x in p.items():
            kk=k[:-1]+(k[-1]+rp,);x=Fr(x).limit_denominator(1000)*Fr(c)
            if i is None:s.rhs[kk]=s.rhs.get(kk,0)-x;s.terms.setdefault(kk,{})
            else:
                t=s.terms.setdefault(kk,{});t[i]=t.get(i,0)+x
    def nonneg(s,p,rp=0):i=s.free(('nn',len(s.nn)));s.nn.append(i);s.put(p,i,rp,-1)
    def gram(s,ent,rps):       # ent[i][j] polynomials, rps[i]+rps[j] = power of rho   (constraint identity - <ent,X> = 0)
        n=len(ent);idx=[[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i,n):
                q=s.free(('g',len(s.blocks),i,j));idx[i][j]=idx[j][i]=q;s.put(ent[i][j],q,rps[i]+rps[j] if rps is not None else 0,-1 if i==j else -2)
        s.blocks.append(np.array(idx))
    def matrix(s):
        K=[k for k in s.terms if s.terms[k] or s.rhs.get(k,0)!=0];r,c,v=[],[],[]
        for a,k in enumerate(K):
            for i,x in s.terms[k].items():
                if x: r.append(a);c.append(i);v.append(x)
        return K,r,c,v,[s.rhs.get(k,Fr(0)) for k in K]
    def solve(s,fix,maximize=None,margin=False,verbose=False,bound=None):
        K,r,c,v,b=s.matrix();A=sp.csr_matrix(([float(x) for x in v],(r,c)),shape=(len(K),s.n));z=cp.Variable(s.n);t=cp.Variable() if margin else 0
        con=[A@z==np.array([float(x) for x in b])]+[z[s.names[k]]==float(x) for k,x in fix.items()]
        for B in s.blocks:
            n=len(B);X=cp.Variable((n,n),symmetric=True) if n>1 else None
            if n==1:con.append(z[int(B[0,0])]>=t);continue
            iu=np.triu_indices(n);con+=[cp.hstack([X[i,j] for i,j in zip(*iu)])==z[B[iu]],X-t*np.eye(n)>>0]
        if s.nn:con.append(z[np.array(s.nn)]>=t)
        for co,d in s.lin:con.append(sum(float(x)*z[s.names[k]] for k,x in co.items() if k in s.names)+float(d)>=0)   # linear >=0
        if bound:con.append(cp.abs(z)<=bound)
        if margin:con.append(t<=1)
        pr=cp.Problem(cp.Maximize(t if margin else (z[s.names[maximize]] if maximize else 0)),con)
        try:pr.solve(solver=cp.CLARABEL,verbose=verbose)
        except Exception as x:print('solver',x);return None
        return pr.status,pr.value,z.value
    def exact(s,z,fix,den=10**6):
        """rationalize: fix values, then solve the linear identities exactly by correcting pivot variables"""
        K,r,c,v,b=s.matrix();rows=[{} for _ in K]
        for a,i,x in zip(r,c,v):rows[a][i]=x
        zz=[Fr(float(x)).limit_denominator(den) for x in z];fx={s.names[k]:Fr(x) for k,x in fix.items()}
        for i,x in fx.items():zz[i]=x
        res=[b[a]-sum(x*zz[i] for i,x in rows[a].items()) for a in range(len(K))]
        # gaussian elimination on correction w: rows*w=res, w_i=0 for fixed; prefer pivots with large coefficient
        M=[({i:x for i,x in rows[a].items() if i not in fx},res[a]) for a in range(len(K))];piv=[]
        todo=sorted(M,key=lambda q:len(q[0]))
        done=[]
        while todo:
            row,y=todo.pop(0)
            if not row:
                if y!=0:return None
                continue
            p=max(row,key=lambda i:(abs(row[i]),i));q=row[p];row={i:x/q for i,x in row.items()};y=y/q
            new=[]
            for R,Y in todo:
                if p in R:
                    f=R[p];R=dict(R)
                    for i,x in row.items():
                        n=R.get(i,0)-f*x
                        if n==0:R.pop(i,None)
                        else:R[i]=n
                    Y=Y-f*y
                new.append((R,Y))
            todo=sorted(new,key=lambda q:len(q[0]));done.append((p,row,y))
        w={}
        for p,row,y in reversed(done):w[p]=y-sum(x*w.get(i,0) for i,x in row.items() if i!=p)
        for i,x in w.items():zz[i]+=x
        return zz
    def verify(s,zz):
        for k,t in s.terms.items():
            if sum(x*zz[i] for i,x in t.items())!=s.rhs.get(k,0):return 'identity fails'
        for i in s.nn:
            if zz[i]<0:return 'nn'
        for co,d in s.lin:
            if sum(Fr(x)*zz[s.names[k]] for k,x in co.items() if k in s.names)+Fr(d)<0:return 'lin'
        for q,B in enumerate(s.blocks):   # LDL^T over Q, strict pivots
            A=[[zz[i] for i in row] for row in B];n=len(A)
            for i in range(n):
                if A[i][i]<=0:return 'block %d pivot %d'%(q,i)
                for j in range(i+1,n):
                    f=A[j][i]/A[i][i]
                    if f:
                        for l in range(i,n):A[j][l]-=f*A[i][l]
        return 'OK'
