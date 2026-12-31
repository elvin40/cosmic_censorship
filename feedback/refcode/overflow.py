"""Audit 3.2 on dn.py: return codes and corrected-state validity. Counts, on lines of pairing, how often dn returns 0 (dispersal) with an invalid final state, and how often high-side returns are code 9 (non-finite) and not mu>=0.995."""
import sys;sys.path[:0]=['../pairing','../review_scan','../scan'];import numpy as np,dn,ev_lines as EL
for n,(R,f) in EL.L().items():
    for N in (401,1601):
        v=np.linspace(0,R,N);h=f(v+1e-300);t=EL.thr(v,h,1e-13);o=[]
        for e in 10.**-np.arange(1,12.1,.5):
            for s in (1,-1): q=dn.run(v,h*t*(1+s*e));o.append((s,e,q[0],np.nanmax(q[2]),q[4]))
        up=[a for a in o if a[0]==1 and a[2]!=0];lo=[a for a in o if a[2]==0]
        print('%-8s N %4d above: code1 %2d code9 %2d (code9 at e: %s) | returned 0: %2d runs, max mu there %.3f, largest K %.3g'%(n,N,sum(a[2]==1 for a in up),sum(a[2]==9 for a in up),' '.join('%.0e'%a[1] for a in up if a[2]==9)[:60],len(lo),max(a[4] for a in lo),max(a[3] for a in lo)))
# collapse confined to the last cells: last ray critical data
v=np.linspace(0,1,201);h=np.zeros(201)
for b in (1e2,1e3,1e4):
    h=b*np.maximum(v-v[-2],0);q=dn.run(v,h);print('datum zero except the last ray, value %.3g: dn code %d max mu %.4f K_c(last) %.3g'%(h[-1],q[0],q[4],q[2][-1]))
