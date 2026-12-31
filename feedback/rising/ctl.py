"""controls: scan of the smooth self-similar states; Newton on the known solutions 1,2,3 with their rates of K_c; oscillations about the smooth self-similar states"""
import sys,os; from gen import *; import time
from scipy.optimize import brentq
def known(K=8):
    sys.path.insert(1,'../third'); import dn; T='../third/'; o={}
    for n,f in ((1,'thr_two'),(2,'second_K64')): c,H,_=dn.from_two(dn.DN(K,48),T+'sol/%s.npz'%f); o[n]=np.r_[c,0,np.log(H)]
    return o
if __name__=='__main__':
    what=sys.argv[1]
    if what=='css':
        s=G(2,16,False)
        def f(k2,full=False):
            u=tone(s,0,2.,k2**.5); w=s.lines(u); Y1,Y2=s.march(u[:,None],list(w)); q=s.cone(Y2[...,0],np.exp(u[-1]),u[-2]); y=1-Y1[0,0,0]/q['XC'][0]; a=k2; return (Y1[1,0,0]-sum(z*y**k for k,z in enumerate(q['h']))[0])/y**(a/(1-a))
        k=np.linspace(.02,.96,95); v=np.array([f(x) for x in k])
        for i in range(94):
            if v[i]*v[i+1]<0: print('sign change',round(k[i],3),round(k[i+1],3),'%.3g %.3g'%(v[i],v[i+1]), 'root %.7f'%brentq(f,k[i],k[i+1],xtol=1e-9),flush=True)
        print(' '.join('%.2f:%.2g'%z for z in zip(k,v)))
    if what=='known':
        for n,u in known().items():
            for K,nt in ((8,48),(12,64),(16,96)):
                s=G(K,nt,True); t=time.time(); u=pad(u,K); u,tr,st=s.newton(u); q=s.info(u); q.pop('rt'); print(n,K,nt,st,{k:float('%.5g'%v) for k,v in q.items()},'%.0fs'%(time.time()-t),flush=True)
            np.savez('st/known%d.npz'%n,u=u,alt=True)
        s=G(8,48,False); u=np.load('st/known1.npz')['u']; k=(len(u)-2)//2; z=np.zeros(18); 
        for m in range(4): z[2*m]=u[m]; z[8+2*m]=u[k+m]
        z[-1]=u[-1]+np.log(2); r=np.random.default_rng(0); t=time.time(); z0=z.copy(); z0[:8]+=.02*r.standard_normal(8)*np.exp(-.4*np.arange(8)); z0[8:16]+=.02*r.standard_normal(8)*np.exp(-.4*np.arange(8)); z0[-2]=.02
        z1,tr,st=s.newton(z0,verb=True); q=s.info(z1); q.pop('rt'); print('general class -> solution 1',st,{k:float('%.5g'%v) for k,v in q.items()},'even part',np.abs(z1[1:8:2]).max(),'%.0fs'%(time.time()-t),flush=True)
