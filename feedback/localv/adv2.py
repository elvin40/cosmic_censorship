"""Search against (V1), the sharp form Gn=G(v-y)/S>=1, and for lines through zero (V) and Gw. Objective value must also hold on finer grid. CMA-free: Gaussian (1+1) search with step adaptation, resume by skip."""
from lines2 import *;import os,time
R0=[.12,.3,.5,.7,.85]
def basis(b,v):
    if b=='cos': return np.array([np.cos(np.pi*k*v)-1 for k in range(1,11)])
    if b=='log': l=np.log(v+1e-4);return np.array([np.tanh((l-c)/.6)-np.tanh((np.log(1e-4)-c)/.6) for c in np.linspace(-8,-.3,11)])
    return np.array([np.exp(-((v-c)/w)**2)-np.exp(-(c/w)**2) for c,w in zip(np.linspace(.08,.92,10),[.06]*10)])
def gr(b,N): return lin(1.,N) if b!='log' else clus(1.,N,0.,1e-4,.6)
def ev1(b,x,f,ob,N):
    v,vp=gr(b,N);B=basis(b,v);n=len(B);rad=ob in('Vr','Gwr');h=x[:n]@B;d=h if rad else x[n:]@B;h=h/np.ptp(h);d=d/np.ptp(d)
    s=thr(v,vp,h,16);A,E,C,T,last,_=go(v,vp,np.array([s*f*h,s*f*d,0*v]),store=1,jump=1e9)
    if last<N-1 or not np.nanmax(C[:,8])<(.02 if N<250 else .01): return 9.,None
    m=meas(*fields(A[:,0],vp),v);k=dict(Vr='V',Gwr='Gs').get(ob,ob);y=m[k][0]
    if ob in('Gn','V1','V') and min(m['S2'][0],1)<0: y=-9.
    return y,m[k]
if __name__=='__main__':
    F='adv2.jsonl';done={tuple(r['id']) for r in map(json.loads,open(F))} if os.path.exists(F) else set();T0=time.time()
    for sd in range(int(sys.argv[1]),int(sys.argv[2])):
        for ob in ('V1','Gn','Gwr','Vr'):
            for b in ('cos','log','pulse'):
                f=(.6,.95,.999)[sd%3];id_=(ob,b,f,sd)
                if id_ in done: continue
                g=np.random.default_rng(sd+100);n=len(basis(b,np.zeros(1)));x=g.normal(size=2*n);y=ev1(b,x,f,ob,161)[0];st=.4
                for it in range(220):
                    z=x+st*g.normal(size=2*n)*(g.random(2*n)<.5);u=ev1(b,z,f,ob,161)[0]
                    if u<y: x,y=z,u;st*=1.4
                    else: st*=.93
                    if st<.01: st=.3
                fin=[ev1(b,x,f,ob,N) for N in (161,321,641)]
                with open(F,'a') as o: o.write(json.dumps(dict(id=id_,vals=fin,x=list(x)))+'\n')
                print(id_,[q[0] for q in fin],fin[-1][1],'t',round(time.time()-T0),flush=True)
