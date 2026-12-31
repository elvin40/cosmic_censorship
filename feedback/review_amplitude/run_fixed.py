"""Full cover and controls with the corrected center loop (2N+4 passes). One line per range, skip if present."""
import sys; sys.dont_write_bytecode=True
from cert_fixed import *
R=((5000000,5500000,'bar',64),(9000000,10000000,'grow',64),(7000000,9000000,'grow',256),(6000000,7000000,'grow',512),(5700000,6000000,'grow',512),(5550000,5700000,'grow',1024),(5500000,5550000,'grow',1024))
if __name__=='__main__':
    L='run_fixed.log'; done=open(L).read() if os.path.exists(L) else ''
    with Pool(8) as P:
        for lo,hi,m,n in R:
            k='%s [%d,%d]e-7'%(m,lo,hi)
            if k in done: continue
            t0=time.time(); l='%s %s %.0fs'%(k,cover(lo,hi,m,n,P),time.time()-t0); print(l,flush=True); open(L,'a').write(l+'\n')
        for k,r in zip((3333333,4000000,5000000,5300000,5340000,5345000),P.map(one,[((k,10**7),(k+1,10**7),'grow') for k in (3333333,4000000,5000000,5300000,5340000,5345000)])):
            l='control %.7f %s'%(k/1e7,r[1:]); print(l); open(L,'a').write(l+'\n')
        l='control 0.5347 %s'%(one(((53470000,10**8),(53470001,10**8),'grow'))[1:],); print(l); open(L,'a').write(l+'\n')
        # negative control for the barrier: smooth interior K=0.5761 region and K=1/3 are outside its range; test that K=0.62 'bar' is not a tautology
