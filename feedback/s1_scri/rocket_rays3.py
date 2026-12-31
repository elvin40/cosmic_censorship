from rocket_rays import *
for c in (1600,3200):
    for b in (.4,.6,.8,1.,1.3):
        r=axis(c,b*(2/c)/(c/2)); print(c,b,None if r is None else round(r[1],2),flush=True)
