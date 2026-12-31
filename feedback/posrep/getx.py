import json;from advc_f import *
o={}
for sd,k in ((1,2),(2,3)):
    g=np.random.default_rng(1000+sd);b='step';t=time.time();x=g.normal(size=13);F=lambda x:max(ob(b,x,N,k)[0] for N in (161,241));y=F(x);st=.4
    while time.time()-t<30:
        z=x+st*g.normal(size=13)*(g.random(13)<.5);u=F(z)
        if u<y: x,y=z,u;st*=1.4
        else: st*=.93
        if st<.01: st=.3
    o['c%d'%(k+1)]=x.tolist();print(k,y,ob(b,x,961,k),flush=True)
json.dump(o,open('stepx.json','w'))
