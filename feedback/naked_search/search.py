"""search.py family k0 k1 [N]: for each shape k a line of amplitudes p. 48 values, then zoom on each class transition, each jump of the first trapped cone, and the two highest local maxima of the depth D. One JSON line per shape in <family>.jsonl; finished shapes are skipped; stops after 19 minutes."""
import sys,os,json,time;D_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D_)
import numpy as np
from dn import *
import dn
from families import ALL
def fitlaw(S,p):
    out=[]
    for sg in (-1,1):
        x=np.array([(-np.log(abs(q[0]/p-1)),q[1]) for q in S if (q[0]/p-1)*sg>0 and 1e-10<abs(q[0]/p-1)<3e-3 and q[1]>-8])
        out.append([float(np.polyfit(x[:,0],x[:,1],1)[0]),float(x[:,0].max()-x[:,0].min())] if len(x)>5 and np.ptp(x[:,0])>4 else None)
    return out
def job(name,k,N):
    q,fam,st,(lo,hi)=ALL[name](k)
    dn.AUX[0]=(0.,q['rho']) if 'rho' in q else (1.,q['eps']) if 'eps' in q else None
    if name=='cascade':
        f1=lambda v,A:A*P1(v);from families import P;P1=lambda v:P(v,3*q['w1'],q['w1']);a,b=.05,8.
        for _ in range(45):
            m=(a*b)**.5;c=depth(lambda v:f1(v,m),R=.8,N=N)
            if c['cls']==REG: a=m
            else: b=m
        q['A']=a*(1+q['d1']);q['pin']=a;o=depth(lambda v:f1(v,q['A']),R=.8,N=N);dn.AUX[0]=(o['V'],.3*np.exp(-o['D']/1.6));q['Din']=o['D']
        s=np.linspace(.03,3,24);ps=np.concatenate([-s[::-1],s])
    else:
        # rough first threshold on a coarse grid, then the interval [0.4,6] times it
        a,b=lo,hi
        for _ in range(9):
            m=(a*b)**.5
            if depth(lambda v:fam(v,m),N=N,start=st)['cls']==REG: a=m
            else: b=m
        ps=b*np.concatenate([np.geomspace(.4,1.5,30),np.geomspace(1.6,4,18)]);q['p1']=b
    L=[]
    for p in ps:
        o=depth(lambda v:fam(v,p),N=N,start=st);n=N
        while o['cls']==UNR and n<1600: n=2*n-1;o=depth(lambda v:fam(v,p),N=n,start=st)   # undecided: repeat with more rays
        L.append((float(p),o));Dv=np.array([x[1]['D'] if np.isfinite(x[1]['D']) else -9 for x in L]);out=[]
    ev=lambda p:depth(lambda v:fam(v,p),N=N,start=st)
    todo=[]
    for i in range(len(L)-1):                                                # class transitions, and jumps of the first trapped cone
        x,y=L[i][1],L[i+1][1]
        if {x['cls'],y['cls']}=={REG,TRAP}: t=lambda o,x=x:o['cls']==x['cls']
        elif x['cls']==y['cls']==TRAP and abs(np.log(x['yT']/y['yT']))>.4:
            m=(x['yT']*y['yT'])**.5;t=lambda o,m=m,s=x['yT']>m:o['cls']==TRAP and (o['yT']>m)==s
        else: continue
        a,b=L[i][0],L[i+1][0];X=[x,y]
        while abs(b-a)>1e-6*abs(b):
            m=(a+b)/2;o=ev(m)
            if t(o): a=m;X[0]=o
            else: b=m;X[1]=o
        if x['cls']==y['cls'] and (X[0]['cls']!=X[1]['cls'] or abs(np.log(X[0]['yT']/X[1]['yT']))<.2): continue      # continuous change, no jump
        yT=min(o['yT'] for o in X+[x,y] if o['cls']==TRAP) if x['cls']!=y['cls'] else max(o['yT'] for o in X)
        w=20*abs(b-a) if N<1600 else 1e-3*abs(b);X=max(X,key=lambda o:o['V'] if o['cls']==REG else (o['yT'] or 0));X['yT']=yT;todo.append((x['cls']+y['cls'],a-w,b+w,X))
    for i in sorted([i for i in range(1,len(L)-1) if Dv[i]>-8 and Dv[i]>=max(Dv[i-1],Dv[i+1])],key=lambda i:-Dv[i])[:2]: todo.append((-1,L[i-1][0],L[i+1][0],L[i][1]))
    for kind,a,b,X in todo[:6]:
        R=X['R'];V=X['V'];e0=min(2*X['e'],.02);ymin=0.
        if kind>=0:V=1.02*X['yT'];e0=.02*max(X['yT'],.05);ymin=.6*X['yT']      # later collapse: earlier curvature peaks do not count
        for _ in range(3):
            p,g,D,S,H=zoom(fam,a,b,V,R=R,N=N,stages=3,e0=e0,wmin=1e-13,ymin=ymin)
            Vb=max(h[5] for h in H)
            if Vb<.8*R: break
            R*=3;V=min(Vb,.9*R)                                              # singular label near or beyond the end of the domain: larger domain
        base=float(max(S[0][1],S[-1][1])) if kind<0 else float(single(lambda v:fam(v,p*(1-1e-2)),g,ymin)[1]);lev={}
        for d in (2,4,6,8,10):                                              # relative width of the set D > base+d around the maximum
            z=[x[0] for x in S if x[1]>base+d]
            lev[d]=float((max(z)-min(z))/abs(p)) if len(z)>1 else None
        z=sorted(S);cl=[x[2] for x in z if abs(x[0]/p-1)>1e-11 and abs(x[0]/p-1)<1e-2]
        out.append(dict(kind=kind,p=p,D=D,base=base,law=fitlaw(S,p),width=lev,cls=[cl.count(j) for j in range(4)],ymin=float(ymin),V=float(Vb),R=R,conv=[round(float(h[3]),2) for h in H]))
    return dict(k=k,N=N,q=q,line=[[x[0],x[1]['cls'],round(float(d),3)] for x,d in zip(L,Dv)],peaks=out)
if __name__=='__main__':
    name,k0,k1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);N=int(sys.argv[4]) if len(sys.argv)>4 else 801;fn=f'{D_}/{name}_{N}.jsonl';T=time.time()
    done={json.loads(l)['k'] for l in open(fn)} if os.path.exists(fn) else set()
    for k in range(k0,k1):
        if k in done: continue
        if time.time()-T>1140: break
        t=time.time()
        try: o=job(name,k,N)
        except Exception as e: o=dict(k=k,N=N,err=repr(e)[:200])
        o['t']=round(time.time()-t,1);open(fn,'a').write(json.dumps(o)+'\n')
