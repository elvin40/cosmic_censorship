"""Resolution study of single quantities at the worst labels: zoom.py seed ; prints D/scale at y,v for several N"""
from scan import *
def two(sd,names,Ns=(321,641,1281)):
    for N in Ns:
        kind,x,f1,f2=pair(sd);v=np.linspace(0,1,N);s=labels(N);A=[lib(base(v,h),s,v) for h in (f1(v),f2(v),(f1(v)+f2(v))/2)]
        for n in names:
            q1,q2,qm=[a[n] for a in A];D=q1+q2-2*qm;w=abs(q1-qm)+abs(q2-qm)+1e-300;i=np.nanargmin(D);j=np.nanargmin(np.where(abs(qm)>1e-6*np.nanmax(abs(qm)),D/w,0));print(sd,kind,x,N,'%-22s min D %.3e (max %.3e) at %.2f %.2f Q %.4g %.4g mid %.4g | min D/incr %.3e at %.2f %.2f, D %.2e Q %.3g %.3g %.3g'%(n,D[i],np.nanmax(D),v[s[0][i]],v[s[1][i]],q1[i],q2[i],qm[i],D[j]/w[j],v[s[0][j]],v[s[1][j]],D[j],q1[j],q2[j],qm[j]),flush=True)
if __name__=='__main__':
    two(280,['sqrt 1-lam','sqrt v-r','sqrt K','sqrt K+Kc','sqrt Kc']);two(274,['sqrt K']);two(233,['M0/r']);two(23,['r-M','sqrt r-M','sup mu past','log(r-M)','sqrt r^2-M^2'],(321,641))
