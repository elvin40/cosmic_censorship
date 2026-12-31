"""margin along the three families; six data; amplitudes relative to the threshold of each model"""
import sys,json,numpy as np;from fam import *
from multiprocessing import Pool
def dat(k,v):
    b=lambda c,w:(v-c)/w*np.exp(-((v-c)/w)**2)
    return {'lin':.5+0*v,'sq':2*v/3,'pulse':b(.4,.15),'two':b(.25,.08)-.8*b(.7,.1),'last':-np.minimum(.5/(1-v+.02),12)/12,'step':np.exp(-((v-.5)/.05)**2)}[k]
D=['lin','sq','pulse','two','last','step']
def job(a):
    fam,x,k,N=a
    q=dict(refl=dict(e=x),coup=dict(f=x),dim=dict(n=x,f=x,e=(1+x)/2))[fam]
    v=np.linspace(0,1,N);p=dat(k,v);s=thr(v,p,**q);o=[]
    if not np.isfinite(s): s=1e3
    for fr in(.02,.5,.9,.99):
        K,kk,ok=sol(v,p,s*fr,store=True,**q);M=marg(K,kk);i,j=np.triu_indices(N,1);g=K[i,j]>1e-9
        g&=(i>3)&(j-i>=0);d=np.where(np.diag(K)>1e-9,marg(np.diag(K),np.diag(kk)),9e9)[4:]
        MM=M[i,j][g];b=np.argmin(MM);o.append([fr,d[-1],np.nanmin(d),MM[b],v[i[g][b]],v[j[g][b]],K[-1,-1]])
    return fam,x,k,N,s,o
if __name__=='__main__':
    fam=sys.argv[1];N=int(sys.argv[2]);X=[float(t) for t in sys.argv[3].split(',')]
    with Pool(2) as P:
        for r in P.imap(job,[(fam,x,k,N) for x in X for k in D]):
            fam,x,k,N,s,o=r;print(fam,x,k,N,'s*=%.4g'%s,' | '.join('%.2f: arr %.4g minarr %.4g min %.4g (%.2f,%.2f) K %.3g'%tuple(t) for t in o),flush=True)
            open('scan.jsonl','a').write(json.dumps(r)+'\n')
