"""(1) accumulation value 1+sqrt(3(k^2-1)); (2) drift of the core of solutions 2-4, position of the core and the static-tail phase; (3) top rates of the truncated self-similar core against the measured top rates"""
from core import *; from full import load; from center import cen; import sys
for k in (1.4,2.,3.): print('k',k,'formula',round(1+np.sqrt(3*(k*k-1)),4),'largest rate for log X1 = 6, 9, 12:',[round(modes(k,X1=np.exp(L),ne=int(L*1.6),kk=16,eps=.6)[0][0].real,4) for L in (6,9,12)])
for f,meas in zip(sys.argv[1:],((2.877,1.761,1.113),(3.0925,2.1906,1.6793,1.1275,.7126),(3.2127,2.4421,2.0138,1.5582,1.2037,.8279,.5279))):
    s,h,H=load(f+'.npz'); q=s.cone(h,H); t=s.t(H); B=q['B'][:,0]; Z=np.linalg.solve(s.De.toarray()/H-np.eye(s.nt),-2*B); XC=2/Z; g=lambda y:(s.Dt@y)/H; tr=1/(g(0*t+1)*0+1-(s.De@np.log(Z))/H)   # dt/dtau
    kc=abs(g(h[:,0])*tr); pl=q['a']>.9; i=np.argmax(q['a']); mu=q['mu']; xp=np.array([s.x[np.argmax(m*(s.x<.9))] for m in mu]); lp=np.log(xp)
    print(f,'swing/H = mean drift k\' %.4f'%(2*abs(h[:,0]).max()/H),'drift |dphi0/dtau| while a>0.9: %.3f to %.3f, median %.3f'%(kc[pl].min(),kc[pl].max(),np.median(kc[pl])),'X_C %.2f to %.2f, at a_max %.2f'%(XC.min(),XC.max(),XC[i]),'x of max mu: min %.4f at a_max %.4f'%(xp[pl].min(),xp[i]))
    k=np.median(kc[pl]); 
    for X1 in (np.exp(np.mean(np.log(XC))),XC.max()): print('    core k=%.3f cut at X=%.1f: rates'%(k,X1),np.round(modes(k,X1=X1,ne=5,kk=20,eps=.6)[0][:7],3))
    print('    measured',meas)
