from chop_pin import *
om=119513/65536; S=Solver(Sph(16),M=13,parity=True,over=8); T=Solver(Sph(20),M=19,parity=True,over=8)
f=lambda th,Y:np.stack([diagcone([1,1,1],[1.3]*3)(th,Y)[:,k,l] for k,l in PAIR]+[0*Y[:,0]],1); u=S.fit(f,om)
for s in (.3,.6,.8,.9,1.): u,H=S.newton(u,it=20,ex=cpin(om,s))
v=lift(S,T,u); v,H=T.newton(v,it=40,ex=cpin(om,1.)); print('T pinned',H[-1],T.merit(v),'qmax',T.bq(v)[0].max(),flush=True); np.save('runs/chop_pinT.npy',v)
v,H=T.newton(v,it=45,stall=99,verbose=True)
