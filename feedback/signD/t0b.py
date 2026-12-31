from core import *
for d in (.05,.025):
    b=make('path 1',10.,d); h=1e-3; k=int(round(.5/d))
    for t in (b.t0,b.t0+.7):
        A,B,M,c=b.L(t,parts=True); w=b.wt(t); wt=(b.wt(t+h)-b.wt(t-h))/2/h; r=wt-(A+B)@w; print(d,'xi=0,.5,..,7:\n w ',np.round(w[:15*k:k],2),'\n wt',np.round(wt[:15*k:k],2),'\n res',np.round(r[:15*k:k],3))
