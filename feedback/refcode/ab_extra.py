"""Second pass for lines of ab.py that were unresolved: other grids. Same columns, ab_extra.jsonl"""
import lines,ab,json,os
from ab import *
cr0=ab.cray
def job2(z):
    n,e,N=z
    if n.startswith('ref_log_'): ab.cray=lambda R,f,*a:(1.,lambda e:(lambda m:clus(2.,m,1.,1e-5,.8)))
    elif n.startswith('ref_log1'): ab.clus=lambda R,m,c,eps,f:clus(R,m,c,1e-8,.75)
    else: ab.cray=lambda R,f,N0,ex,last,core=.1:cr0(R,f,1601,ex,last,.3)
    return ab.job(z)
if __name__=='__main__':
    J=[(n,e,N) for N in (801,1601) for n in ('ref_log_E_0.02_0','ref_log_E_0.5_0','ref_log_E_1.5_0','ref_log_E_3.0_0') for e in (1e-2,1e-3,1e-4)]+[(n,1e-6,N) for N in (801,1601) for n in ('ref_log1_M_0.3_0','ref_log1_M_1.5_0')]+[(n,e,N) for N in (1601,3201) for n,E_ in (('echo3',(1e-2,1e-4,1e-6)),('ref_ker_E_0.5_0',(1e-2,1e-3,1e-4)),('ref_ker_E_3.0_0',(1e-4,)),('steps',(1e-6,)),('echo2b',(1e-6,))) for e in E_]
    P=H+'/ab_extra.jsonl';done={tuple(json.loads(l)['z']) for l in open(P)} if os.path.exists(P) else set();J=[j for j in J if j not in done]
    with get_context('fork').Pool(3,maxtasksperchild=1) as p,open(P,'a') as fh:
        for r in p.imap_unordered(job2,J): fh.write(json.dumps(r)+'\n');fh.flush()
