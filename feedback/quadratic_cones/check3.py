"""M(t,gamma) against a dense test of positive semidefiniteness."""
from cone import *
b=Bg('1'); P,dt=prep(b,'amp',(1,1,1,1,0)); print('background sign',b.sg)
for i in (10,60,100):
    La,u,d,_=P[i]
    for g in (.8,.3,.05):
        v,s=M(P[i],g); f=lambda v,s:np.linalg.eigvalsh(np.diag(2*g*(s-La)-g*v)+np.outer(u,d)+np.outer(d,u)-2*s*np.outer(u,u))[0]; best=max(f(v+.05,t) for t in np.linspace(s-3,s+3,241)); print(i,g,'M %.4f s %.3f min eig at M-1e-3: %.1e; best min eig at M+0.05 over s: %.1e'%(v,s,f(v-1e-3,s),best))
