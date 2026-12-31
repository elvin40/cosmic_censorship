from chop_pin import *
T=Solver(Sph(20),M=19,parity=True,over=8); V=Solver(Sph(26),M=29,parity=True,over=8); 
for Q in (V,): Q.sc[:]=1.; Q.sc[-1]=.3
v=lift(T,V,np.load('runs/chop_w1..npy')); print('N active',V.ma.sum()); v,H=V.newton(v,it=40,stall=99); print('M=29 n=26 m %.3e fine %.3e om %.6f Delta %.6f'%(H[-1],V.fine(v),v[-1],2*np.pi/v[-1])); np.save('runs/chop_ok.npy',v)
