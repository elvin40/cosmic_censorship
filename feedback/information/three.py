"""Sigma model, three perturbations: remove the shift of the singular time, then test convergence of the flux."""
import sys, numpy as np, attract as T
e=T.e; A,al,n,V=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
h=[lambda r:r*T.b1(r),lambda r:r*T.b2(r),lambda r:r*r*np.exp(-1.5*(r-.8)**2)]
rec={}
for i,j in ((0,1),(0,2),(1,2)):
    last=[1e9]; L=rec[i,j]=[]
    def cb(u,r,Fs,c,fl,O0,k):
        p=Fs[0].real[2]/r[2]; d=2/p
        if not 0<d<last[0]*.5: return 0<d<1e-4
        last[0]=d; L.append((u,d,c[-1],fl,c[-1]+fl-O0,np.interp(.5*d,r,c),*[F.imag[2]/r[2]/e/p**2 for F in Fs]))
    T.run(V,n,lambda r:A*r*np.exp(-(r-1)**2),h[i],h[j],al,True,8.,cb)
print('al=%g A=%g n=%d | delta | Omega_u, flux per e-fold of delta, core share: pair (1,2) | same for the shift-free pair'%(al,A,n))
prev=None
for a,b,c in zip(rec[0,1],rec[0,2],rec[1,2]):
    s1,s2,s3=a[6],a[7],b[7]; f=lambda k:c[k]+(s3/s1)*a[k]-(s2/s1)*b[k]
    row=(a[2],a[3],a[5],f(2),f(3),f(5),s2/s1,s3/s1)
    if prev: ds=np.log(prev[0]/a[1]); print('%.2e %9.5f %9.5f %10.3e | %9.5f %9.5f %10.3e | shifts %.5f %.5f'%(a[1],row[0],(row[1]-prev[1][1])/ds,row[2],row[3],(row[4]-prev[1][4])/ds,row[5],*row[6:]))
    prev=(a[1],row)
