"""Direct check: s dA/ds < 0 near the center on a ray that arrives just before a stationary point of the central field. Datum 'two pulses, opposite', .9 of threshold."""
from sturm import *
gr,f=data()['two pulses, opposite'];v,vp=gr(801);s=thr(v,vp,f(v)-f(v)[0])*.9
for V in (.80,.82,.83,.5467+.01,.5467+.02):
    o=[]
    for N in (401,801):
        v,vp=lin(V,N);h=f(v)-f(np.zeros(1))[0];e=1e-3;P=[ray(v,vp,s*(1+t)*h) for t in (-e,e)];R=np.array([.02,.05,.1,.2,.4,1.])*V;R[-1]*=.999;a,b=(CS(p[0],p[2])(R) for p in P);K=[np.log(p[3][-1]/V) for p in P];o.append((((b-a)/(2*e)/((a+b)/2)).round(3).tolist(),'kappa/K %.3f'%((K[1]-K[0])/(2*e)/K[0])))
    print('V',V,'s dA/ds/A at r/V=.02,.05,.1,.2,.4,1:',*o,flush=True)
