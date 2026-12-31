from fields import *; import time
U=grid(P0,480); 
for d in (.04,.025):
    t=time.time(); print(run('thr',A()(U),P0,d=d),time.time()-t,flush=True)
for K in (1/3,.57613): 
    U=grid(P0,480); print(run('css %.3f'%K,K**.5*U,P0,dr=K**.5*P0),flush=True)
t=time.time(); print(run('2f',*twofreq(1.5,.5,8,5)),time.time()-t)
