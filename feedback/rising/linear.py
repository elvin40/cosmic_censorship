"""Small oscillation eps*cos(om*tau) of the central field about each smooth self-similar state k: complex amplitude S(om) of the non-analytic part at C, divided by eps*y^e. An echoing branch can start at k only if S(om)=0 for a real om."""
from gen import *
for k2 in (1/3,.5761319,.6968786,.7655891):
    o=[]
    for om in np.r_[.1,.25,np.arange(.5,12.01,.5)]:
        s=G(2,32,False); u=tone(s,0,om,k2**.5); w1,w2=s.lines(u); w2=max(w2,w1+3); e=1e-5; v=u.copy(); v[0]=e; r=0
        Q=s.res(np.c_[u,v],w1,w2)[0]; d=(Q[:,1]-Q[:,0])*np.sqrt(s.nt)/e; c=np.fft.fft(d)/s.nt; o.append((om,2*abs(c[1])/s.ymc**(k2/(1-k2)),np.angle(c[1])))
    o=np.array(o); j=np.argmin(o[:,1]); print('k2 %.4f min |S| %.3f at om %.2f;'%(k2,o[j,1],o[j,0]),' '.join('%.2g:%.3g'%tuple(x[:2]) for x in o),flush=True)
