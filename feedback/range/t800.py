from major import *
for n,s in dict(linear=1.868,pulse=.480,pair=.475,packet=.276,step=.838).items():
    R,h,hp=P[n];ok,K,H=major(s*cells(n,hp,R,800),R/800);print(n,s,ok,'max K bound %.3f'%K.max(),flush=True)
