"""Family many, dispersal side: maximum of the central curvature over cones y > 1 only (the early pulses give a fixed curvature 4e5 at y < 0.02). usage: late.py N"""
import sys,json,os,numpy as np,scan,ref
N=int(sys.argv[1]);f=scan.F['many'];V=[json.loads(l) for l in open(scan.D+'/scan_many_1601.jsonl')][0]['V']
g=scan.grid(N,[(0.,.02,.3),(V,3e-4,1.)]);ps=scan.tune(f,g,.8895,.8899)
with open(scan.D+f'/late_many_{N}.jsonl','w') as o:
    for i in range(61):
        d=10**(-1-i/6);C=ref.go(*g,f(g[0],ps*(1-d)),jump=1e9)[2];q=np.log(2*(C[:,9]/C[:,0])**2+1e-300);q[g[0][::2]<1]=-700;j=int(np.nanargmax(q[2:-2]))+2
        a,b,c=q[j-1:j+2];t=(a-c)/(2*(a-2*b+c)) if a-2*b+c<0 else 0.
        o.write(json.dumps(dict(side='-',i=i,d=d,ps=ps,Rmax=float(np.exp(b-(a-c)*t/4)),mu=float(np.nanmax(C[:,4])),err=float(np.nanmax(C[:,8]))))+'\n')
