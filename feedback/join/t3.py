# tail on cones close to the former singular cone: r|h_r| and r phi_r per decade of r, two grids, several distances, dispersal sign, no exterior pulse
from t2 import *
f=core
for N,eps in ((2401,2e-3),(3201,5e-4)):
    lo,hi=1.39,1.40
    for _ in range(46):
        m=(lo+hi)/2;v,vp,(A,E,C,T,last,n)=run(f,m,N,eps,0,True)
        if (isfinite(T[0]) and T[2]<.5) or (not isfinite(T[0]) and v[last]<c+.02): hi=m
        else: lo=m
    s0=(lo+hi)/2
    for d in (1e-7,1e-9,1e-11):
        v,vp,(A,E,C,T,last,n)=run(f,s0*(1-d),N,eps,2,True)
        i0=int(nanargmax(abs(C[:last//2,9]/C[:last//2,0])));umax=v[2*i0]     # peak of central gradient
        for h in range(i0,last//2):
            r,th,w,mu=wprof(v,vp,A,h)
            if nanmax(abs(w[4:]))<.3 : break
        for hh in (h,h+15,h+40):
            r,th,w,mu=wprof(v,vp,A,hh);L=[]
            for j in range(0,14):
                q=(r[4:]<10**(-j/2))&(r[4:]>10**(-(j+1)/2))
                L.append('%.1e/%.1e'%(abs(w[4:][q]).max(),abs(th[4:][q]).max()) if q.sum()>3 else '-')
            print(N,eps,'s*',round(s0,11),'d',d,'peak label',round(umax,6),'cone',round(v[2*hh],6),'sup w',round(float(nanmax(abs(w[4:]))),5),'max|c|',C[hh,3],'\n    w/theta per half decade from r=1 down:',*L,flush=True)
