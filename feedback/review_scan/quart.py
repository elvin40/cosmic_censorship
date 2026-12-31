"""Item 12, weak-field limit of (E): needs K4/K2^2 >= 1/2. K4/K2^2 from two runs of dn.py with max K = 1e-3, 2e-3 (error O(K)). Minimize over data (cma.py strategy) and over rays; bases in log distance to ray 1 (one side), cosines, pulses. Refined at 1000, 2000, 4000."""
import sys,csv,os,numpy as np
from multiprocessing import get_context
import dn,cma
def basis(b,v):
    if b=='logm': l=np.log(1-v+1e-5);return np.array([np.exp(-((l-c)/.45)**2) for c in np.linspace(-11,0,22)]+[-l/3])
    if b=='logosc': l=np.log(1-v+1e-5);return np.array([f(k*l) for k in (.3,.6,1.,1.5,2.2,3.,4.) for f in (np.cos,np.sin)]+[-l/3])
    if b=='cosm': return np.array([np.cos(np.pi*k*v)/k**.7 for k in range(1,31)])
    if b=='pul': return np.array([cma.Gs(v+1e-300,c,.05) for c in np.linspace(.05,.95,24)])
def grid(b,N): return dn.grid(1.,N,1.,1e-5,.75) if b[:3]=='log' else np.linspace(0,1,N)
def rat(v,h):
    k=dn.run(v,h*1e-3/np.abs(h).max())[2];m=np.nanmax(k)
    if not m>0: return 1e3,0
    a=1e-3/np.abs(h).max()*np.sqrt(1e-3/m);x=dn.run(v,h*a)[2];y=dn.run(v,h*a*2**.5)[2];z=dn.run(v,h*a*2)[2]
    j=slice(len(v)//25,None);x,y,z=x[j],y[j]/2,z[j]/4            # x=K2 e+K4 e^2+K6 e^3 with e=1,2,4
    A=np.linalg.inv(np.array([[1,1,1],[1,2,4],[1,4,16.]]));c=A@np.array([x,y,z]);q=np.where(c[0]>.02*np.nanmax(c[0]),c[1]/c[0]**2,1e3);i=int(np.argmin(q));return float(q[i]),float(v[len(v)//25+i])
def job(z):
    b,sd,g=z;v=grid(b,400);B=basis(b,v);y,x=cma.cma(lambda a:rat(v,a@B)[0],len(B),sd,g);np.save(f'best/quart_{b}_{sd}.npy',x);o=[b,sd,'%.5f'%y]
    for N in (1000,2000,4000): v=grid(b,N);o.append('%d: %.5f v=%.5f'%(N,*rat(v,x@basis(b,v))))
    return o
if __name__=='__main__':
    F='quart.csv';done={(l[0],int(l[1])) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    with get_context('fork').Pool(8) as p,open(F,'a',newline='') as fh:
        for r in p.imap_unordered(job,[(b,s,250) for s in (0,1) for b in ('logm','logosc','cosm','pul') if (b,s) not in done]): csv.writer(fh).writerow(r);fh.flush();print(*r,flush=True)
