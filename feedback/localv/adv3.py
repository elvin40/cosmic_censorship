"""Search in the class of data that refutes (V): slow core over many scales plus 4 log-Gaussian pulses, free direction. Objectives V1, Gn (general direction), Vr, Gwr (line through zero)."""
from lines2 import *;from scipy.special import erf;import os
from prof import grid2
EPS=np.exp(-40.)
def hh(v,am,lc,s):   # am[0]: slow core up to e^-9; pulses
    A=np.exp(-9.);sl=.5*(np.log1p((v/EPS)**2)-np.log1p((v/A)**2));a=v*v/(v*v+EPS**2)*A*A/(v*v+A*A);h=am[0]*(sl+a);l=np.log(np.maximum(v,1e-300))
    for q in range(4): z=(l-lc[q])/s[q];h=h+am[q+1]*(s[q]*np.sqrt(np.pi)/2*(1+erf(z))+np.exp(-z*z))
    return h
def ev3(x,f,ob,N):
    v,vp=grid2(N,EPS);lc=-8*(1/(1+np.exp(-x[:4])));s=.2+1.*(1/(1+np.exp(-x[4:8])));h=hh(v,x[8:13],lc,s);d=h if ob in('Vr','Gwr') else hh(v,x[13:18],lc,s);h=h/np.ptp(h);d=d/np.ptp(d)
    t=thr(v,vp,h,14);A,E,C,T,last,_=go(v,vp,np.array([t*f*h,t*f*d,0*v]),store=1,jump=1e9)
    if last<N-1 or not np.nanmax(C[:,8])<(.03 if N<250 else .01): return 9.,None
    m=meas(*fields(A[:,0],vp),v);k=dict(Vr='V',Gwr='Gs').get(ob,ob);return (m[k][0] if m['S2'][0]>0 else -9.),m[k]
if __name__=='__main__':
    F='adv3.jsonl';done={tuple(json.loads(l)['id']) for l in open(F)} if os.path.exists(F) else set()
    for sd in range(int(sys.argv[1]),int(sys.argv[2])):
        for ob in ('V1','Gn','Gwr','Vr'):
            f=(.6,.95,.999)[sd%3];id_=(ob,'slow',f,sd)
            if id_ in done: continue
            g=np.random.default_rng(sd+500);x=g.normal(size=18);x[8]=.8;y=ev3(x,f,ob,241)[0];st=.4
            for it in range(200):
                z=x+st*g.normal(size=18)*(g.random(18)<.5);u=ev3(z,f,ob,241)[0]
                if u<y: x,y=z,u;st*=1.4
                else: st*=.93
                if st<.01: st=.3
            fin=[ev3(x,f,ob,N) for N in (241,481,961)]
            with open(F,'a') as o: o.write(json.dumps(dict(id=id_,vals=fin,x=list(x)))+'\n')
            print(id_,[q[0] for q in fin],fin[-1][1],flush=True)
