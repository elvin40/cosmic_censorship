"""Round the solution of sdp4.py to an exact rational certificate cert_cut.json."""
import json,numpy as np,scipy.linalg as sl,sdp4;from sdp4 import *;from flint import fmpq,fmpq_mat;from fractions import Fraction as Fr
s,e,v_,X=solve();print(s,e)
cols=[];val=[];R={};rhs={}
row=lambda k_:R.setdefault(k_,len(R))
for c in ('D','A','B'):
    gr,C,vv=rows(c)
    for i in range(3):
        for q,x in C[i].items():
            if x: rhs[row((c,i,q))]=rhs.get(row((c,i,q)),Fr(0))-Fr(x)
vs=rows('D')[2]
for i,M,_ in vs:
    col={}
    for c in ('D','A','B'):
        P_=(Po({M:3-i})+flow(M)) if c=='D' else Po({M:-1})
        for q,x in P_.items():
            if x: col[row((c,i,q))]=Fr(x)
    cols.append((('v',i,M),col));val.append(float(v_[i,M].value))
for c in ('D','A','B'):
    for nm,z,B,k_ in rows(c)[0]:
        Y,dl=X[c,nm];Yv=Y.value+float(dl.value)*np.eye(len(B))
        for i in range(len(B)):
            for j in range(i,len(B)):
                r,P_=entry(z,B[i],B[j],k_);col={}
                for q,x in P_.items():
                    if x: col[row((c,r,q))]=-Fr(x)*(1 if i==j else 2)
                cols.append(((c,nm,i,j),col));val.append(float(Yv[i,j]))
n,N=len(R),len(cols);A=np.zeros((n,N))
for j,(_,col) in enumerate(cols):
    for i,x in col.items(): A[i,j]=float(x)
q,r,piv=sl.qr(A,mode='economic',pivoting=True);rk=int((abs(np.diag(r))>1e-9*abs(r[0,0])).sum());print('rows',n,'cols',N,'rank',rk)
_,_,rp=sl.qr(A[:,piv[:rk]].T,mode='economic',pivoting=True);rs=sorted(rp[:rk]);pc=piv[:rk]
Q=[Fr(round(x*2**30),2**30) for x in val];b=[rhs.get(i,Fr(0)) for i in range(n)]
for j,(_,col) in enumerate(cols):
    for i,x in col.items(): b[i]-=x*Q[j]
f=lambda x:fmpq(x.numerator,x.denominator)
S=fmpq_mat(rk,rk,[f(cols[j][1].get(i,Fr(0))) for i in rs for j in pc]);y=S.solve(fmpq_mat(rk,1,[f(b[i]) for i in rs]))
mx=0
for t,j in enumerate(pc): dy=Fr(int(y[t,0].p),int(y[t,0].q));mx=max(mx,abs(float(dy)));Q[j]+=dy
print('largest correction',mx)
bad=[rhs.get(i,Fr(0)) for i in range(n)]
for j,(_,col) in enumerate(cols):
    for i,x in col.items(): bad[i]-=x*Q[j]
print('exact identity on all monomials:',all(x==0 for x in bad))
st=lambda P_:'+'.join('(%s)*%s'%(Fr(x),name(q).replace('^','**').replace(' ','*') or '1') for q,x in P_.items() if x) or '0'
o=dict(v=[[k_[1],st(Po({k_[2]:1}))[4:],str(q_)] for (k_,_),q_ in zip(cols,Q) if k_[0]=='v'],gram=[])
ent={}
for (k_,_),q_ in zip(cols,Q):
    if k_[0]!='v': ent.setdefault(k_[:2],[]).append(q_)
for c in ('D','A','B'):
    for nm,z,B,k_ in rows(c)[0]: o['gram'].append(dict(case=c,mult=st(z),rpow=k_,basis=[[[st(x) for x in e_[0]],e_[1]] for e_ in B],upper=[str(x) for x in ent[c,nm]]))
json.dump(o,open('cert_cut.json','w'),indent=0);print('written')
