from core import *
for name,p in {'gauss':lambda v:np.exp(-v**2),'osc':lambda v:np.cos(6*v)*np.exp(-v**2),'pow':lambda v:(.01+v)**(-.7)*np.exp(-v**4)}.items():
    for V in (100,1000):
        for s in (.1,.5,.8):
            for N in (401,801):
                v,vp=grid2(V,N,.05);h=hof(p,v);o=quant(v,vp,h,s)
                if o is None: print(name,V,s,N,None);continue
                y=o['y'];k=[np.argmin(abs(y-a)) for a in (.1,.5,1,2,5)];print(name,V,s,N,'L0 %.3f cerr %.0e'%(o['L0'],o['cerr']),*[ (np.round(y[j],2),*[float('%.5g'%o[q][j]) for q in ('Sy','RT','RP','TC')]) for j in k],flush=True)
