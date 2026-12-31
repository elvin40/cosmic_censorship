"""Second code for the negative Taylor coefficient: coefficient of a^3 b in K(1; a H2 + b H7), H_i = ramp steps of steps.py, from the evolution dn.py. Odd part in b, fit c11 ab + c31 a^3 b + ... ; expected c31 = 4 P4(2,2,2,7) = -1.10e-3."""
import sys;sys.path[:0]=['../review_scan']
import dn,numpy as np
for q in (20,40,80):
    v=np.linspace(0,1,8*q+1);H=[np.clip(v*8-i,0,1) for i in range(8)];b=.05;K=lambda a,b:dn.run(v,a*H[2]+b*H[7])[2][-1]
    a=np.array([.1,.2,.3,.4,.5]);y=np.array([(K(x,b)-K(x,-b))/2/b for x in a]);c=np.linalg.solve(np.array([a,a**3,a**5,a**7,a**9]).T,y);print(8*q+1,'c11 %.6e (2 P2(2,7)) c31 %.4e'%(c[0],c[1]))
# the same coefficient for W=1-e^{-K}; and W_2(ray) for the combination h=a H2+b H7 as a quartic form (sum of all coefficients) stays positive
for q in (20,40,80):
    v=np.linspace(0,1,8*q+1);H=[np.clip(v*8-i,0,1) for i in range(8)];b=.05;W=lambda a,b:1-np.exp(-dn.run(v,a*H[2]+b*H[7])[2][-1])
    a=np.array([.1,.2,.3,.4,.5]);y=np.array([(W(x,b)-W(x,-b))/2/b for x in a]);c=np.linalg.solve(np.array([a,a**3,a**5,a**7,a**9]).T,y)
    m=[]
    for z in (.2,.5,1.,2.,5.):
        s=np.array([.05,.1,.15])/max(1,z);w=np.array([W(t,z*t) for t in s]);m.append(np.linalg.solve(np.array([s**2,s**4,s**6]).T,w)[1])
    print(8*q+1,'W: c31 %.4e'%c[1],'W_2 on h=H2+z H7, z=.2,.5,1,2,5:',' '.join('%.3e'%x for x in m))
