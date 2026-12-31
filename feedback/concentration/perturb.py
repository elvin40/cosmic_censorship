"""threshold data (1-s/s*=1e-9) with the exterior changed by A (v-c)_+^p, c = first singular ray. interior untouched"""
from main import *
N=int(sys.argv[1]);st=max(2,2*((N-1)//800));out=open('perturb.jsonl','a')
for n in('one pulse','pulse pair'):
    R,f=FAM[n];c,mk=cray(R,f,last=1e-8);v,vp=mk(1e-9)(N);s=thr(v,vp,f(v))*(1-1e-9)
    for p,A in((.3,.3),(.3,1.),(.5,1.),(.5,3.),(.3,-1.),(1.,3.),(1.,10.)):
        h=s*f(v)+A*np.where(v>c,np.maximum(v-c,0)**p,0)*np.exp(-((v-c)/1.)**2)
        F=run(v,vp,h,st=st);d=dict(fam=n,p=p,A=A,N=N,c=float(c),res=float(np.nanmax(F['C'][:min(F['iT'],F['H'])*st//2,8])),last=int(F['last']));d.update(evaluate(F))
        out.write(json.dumps(d)+'\n');out.flush();print(json.dumps(d),flush=True)
