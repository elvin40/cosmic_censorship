from t3 import *
if __name__=='__main__':
    J=[(k,x,N,0) for N in (201,401,801,1601) for k,x in (('ref_log1_E_3.0_0',.3),('ref_log1_M_1.5_0',.1),('ref_log1_M_1.5_0',.01))]
    with get_context('fork').Pool(6) as p:
        for r in p.imap(job,J): print(r['z'],'all %.5f y %.3f v %.3f K %.3g eig %.5f'%tuple(r['all']),'arr %.5f y %.3f v %.3f K %.3g eig %.5f'%tuple(r['arr']),flush=True)
