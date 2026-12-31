"""Cover of the parameter region by verified cells. usage: run.py TASK...   TASK in S1 S2 (mid slice: explicit path + standard cap), C1 C2 (null slice: standard cap),
N1 N2 (null slice: path).  Chart 1: eps in [0,3]; chart 2: delta=1/eps in [0,1/3].  S cells: (eps|delta, kappa), kappa=sqrt(1-k^2)<=KAP(eps). N,C cells: (eps|delta,k),
k_min(eps)<=k<=sqrt(1-KAP^2).  Results: one JSON line per finished cell in cover_TASK.jsonl (resumable); N paths in float32, base64."""
import sys, json, os, time, base64, zlib
import numpy as np
from npath import make, verify, pre, NM
from lib import *
KAP=lambda e:min(.5,.25+.3*e); KMIN=lambda e:np.sqrt(max(0.,(1-4*e*e)/2))
def needed(task,b):
    ch=int(task[1]); e0,e1=(b[0],b[1]) if ch==1 else (3.,9e9)
    if task[0]=='S': return b[2]<=KAP(e1)                    # KAP increasing, k_min decreasing in eps
    return b[3]>=KMIN(e1) and b[2]<=np.sqrt(1-KAP(e0)**2)
def pack(segs):   # nodes only; returns float32-rounded segments and their encoding
    n=len(segs)//2; out=[]; enc=[]
    for h in (segs[:n],segs[n:]):
        nodes=[h[0][3]]+[s[2] for s in h[:-1]]; nodes=[np.float32(v).astype(float) for v in nodes]; enc.append(np.float32(nodes)); sg=h[0][1]
        out+=[(0,sg,nodes[i+1],nodes[i]) for i in range(n-1)]+[(1,sg,np.zeros_like(nodes[0]),nodes[-1]/nodes[-1][0])]
    return out,base64.b64encode(zlib.compress(np.stack(enc).tobytes())).decode()
def work(task,b,lev):
    ch=int(task[1])
    if task[0]=='S':
        r,o=stdcap(ch,b,1,150000)
        if r!=1: return False,dict(cap=o.tolist())
        r2,o2=pathG(ch,b,1.,150000); return r2==1,dict(boxes=[int(o[3]),int(o2[3])])
    if task[0]=='C': r,o=stdcap(ch,b,0,150000); return r==1,dict(boxes=int(o[3]))
    why=[]
    for cfg in (0,1,2):
        try: segs,m,x=make(ch,.5*(b[0]+b[1]),.5*(b[2]+b[3]),cfg)
        except Exception as ex: why.append(repr(ex)[:60]); continue
        segs,enc=pack(segs); v=verify(ch,b,segs,3000,2)
        if v[0]: return True,dict(cfg=cfg,margin=round(float(m),4),boxes=int(v[2][0]),path=enc)
        why.append(str(v[1]))
        if v[1][0]!='pre' and cfg==1: break
    return False,dict(why=why)
if __name__=='__main__':
    for task in sys.argv[1:]:
        fn=f'cover_{task}.jsonl'; done={}
        if os.path.exists(fn):
            for l in open(fn): d=json.loads(l); done[tuple(d['b'])]=d['ok']
        f=open(fn,'a'); side=.04; X=3. if task[1]=='1' else 1/3+1e-9; ne=int(np.ceil(X/side)); nk=25; W=.5 if task[0]=='S' else 1.; nk=int(np.ceil(W/side)); stack=[(i*X/ne,(i+1)*X/ne,j*W/nk,(j+1)*W/nk,0) for i in range(ne) for j in range(nk)][::-1]; t0=time.time(); cnt=bad=0
        while stack:
            *b,lev=stack.pop(); b=tuple(b)
            if not needed(task,b): continue
            if b not in done:
                ok,info=work(task,b,lev); f.write(json.dumps(dict(b=b,ok=ok,lev=lev,**info))+'\n'); f.flush(); done[b]=ok
            cnt+=1
            if not done[b]:
                if lev>=7: bad+=1; print(task,'FAILED at finest level',b,flush=True); continue
                a0,a1,k0,k1=b; am,km=.5*(a0+a1),.5*(k0+k1); stack+=[(p,q,r,s,lev+1) for p,q in ((a0,am),(am,a1)) for r,s in ((k0,km),(km,k1))]
            if cnt%200==0: print(task,cnt,'cells, at',[round(v,4) for v in b],'level',lev,'time',round(time.time()-t0),flush=True)
        print(task,'finished: cells',cnt,'verified',sum(done.values()),'failed at finest level',bad,'time',round(time.time()-t0),flush=True)
