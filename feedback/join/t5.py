from t2 import *
s0=1.39681569209
for a in (.55,.7,.8,.9,1.,1.2,1.6):
    f=lambda v:core(v)+a*exp(-((v-5.)/.35)**2)
    v,vp,(A,E,C,T,last,n)=run(f,s0*(1-1e-6),1601,2e-3,0,True)
    print(a,'trapped' if isfinite(T[0]) else 'none','cone',v[int(T[0])] if isfinite(T[0]) else None,'radius',T[2],'last cone',v[last],'max mu first cone',C[0,4],flush=True)
