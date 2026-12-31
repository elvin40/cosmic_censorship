"""Runs the cover; one line per K range is appended to cert_run.log (skip if present)."""
from cert import *
from t6 import run
if __name__=='__main__':
    # validation: enclosures contain the independent floating solution (up to its own error 1e-8)
    for Ks in ('0.55','0.7','0.95'):
        K=arb(Ks); dl=arb('0.0625'); c=center(K,dl); x=[c[0],c[1],arb(0),K]; t=dl.mid(); r=run(float(Ks)); ON[0]=False; w=0
        while float(t)<3.:
            h=min(.04,float(t)/10); x=step(x,h)[0]; t=t+arb(h); y=r.sol(float(t)); w=max(w,abs(float(x[0].mid())-y[0]),abs(float(x[1].mid())/y[1]-1))
        print('K',Ks,'largest difference from scipy (w absolute, P relative) %.1e, radii %.1e %.1e'%(w,float(x[0].rad()),float(x[1].rad())),flush=True); assert w<1e-7
    done=open('cert_run.log').read() if os.path.exists('cert_run.log') else ''
    with Pool(8) as P:
        for lo,hi,m,n in ((5000000,5500000,'bar',64),(9000000,10000000,'grow',64),(7000000,9000000,'grow',256),(6000000,7000000,'grow',512),(5700000,6000000,'grow',512),(5550000,5700000,'grow',1024),(5500000,5550000,'grow',1024)):
            key='%s [%d,%d]e-7'%(m,lo,hi)
            if key in done: continue
            t0=time.time(); r=cover(lo,hi,m,n,P); l='%s %s %.0fs'%(key,r,time.time()-t0); print(l,flush=True); open('cert_run.log','a').write(l+'\n')
