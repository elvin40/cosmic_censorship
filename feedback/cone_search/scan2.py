from twosided import *; import itertools
from multiprocessing import Pool
def job(a):
    tag,T=a; B,S=bgrun(tag,128,Tend=7.0); K=kit(B,S,T,48); o=K['o']; Q,P=quot(K); x=o.x; GV=o.J@np.diag(x**2)@K['W']; x0=Q@K['h']; out=[]
    if o.N and abs(K['pu'][-1])<.05: return K['T'],None
    for i in (12,18,21,24,27,30,36,47):
        l=GV[i]*np.sign(GV[i]@x0)
        for nm,om in [('1',x*0+1)]+[('1/(1+(x/%.1f)^%d)'%(s,p),1/(1+(x/s)**p)) for s in (.3,.5,.7) for p in (1,2,4)]+[('|h|+.3',abs(K['h'])/abs(K['h']).max()+.3)]:
            m=max((margin(P,l,x0,om,d)[0],d) for d in np.geomspace(.1,3,12)); out.append((round(float(m[0]),3),round(float(m[1]),2),round(float(x[i]),2),nm))
    return K['T'],sorted(out)[::-1][:4]
if __name__=='__main__':
    with Pool(12) as p:
        for tag,Ts in ((TAGS[0],np.arange(4.0,5.72,.06)),):
            for r in p.imap(job,[(tag,T) for T in Ts]): print('%.3f'%r[0],r[1],flush=True)
