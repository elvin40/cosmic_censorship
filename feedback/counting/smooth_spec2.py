"""Higher resolution spectra for the first smooth interiors; prints only eigenvalues that agree between two resolutions."""
import sys,json; from smooth_seq import *
if __name__=='__main__':
    Z=json.load(open('smooth_zeros.json')); J=[(int(n),Z[n],N) for N in (60,80) for n in ('0','1','2','3','4','5','6','7','8')]; R={}
    with Pool(9) as P:
        for r in P.imap_unordered(spectrum,J,1):
            R[r[:2]]=r[2]; n=r[0]
            if (n,60) in R and (n,80) in R:
                a,b=R[n,60],R[n,80]; f=lambda z:'%.6f'%z.real if abs(z.imag)<1e-7 else '%.4f%+.4fi'%(z.real,z.imag)
                print('n %d K %.9f converged (1e-3):'%(n,float(Z[str(n)])),[f(z) for z in b if min(abs(z-y) for y in a)<1e-3],'| not converged, N=80:',[f(z) for z in b if min(abs(z-y) for y in a)>=1e-3 and z.real>0],flush=True)
