import near;from near import *
for k,q in ((3,0),(0,0)):
    h=prof(k);vc=critray(h);N=1201;v,vp=sinhgrid(1.,N,vc,5e-5,.7);H=h(v)-h(v[:1]);s=thr(v,vp,H,1e-13);D=H*s
    W=run(v,vp,ser(0*H,D,0*H))[1]
    for e in (1e-6,1e-7,6e-8,1e-8,1e-9):
        KK,SS,Kc,c=run(v,vp,ser(s*(1-e)*H,D,0*H));print(k,q,N,e,'code',c,look(v,H,SS,W,N) if c==-1 else '',flush=True)
