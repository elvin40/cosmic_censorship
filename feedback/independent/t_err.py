from adv import *
import json
for l in open('adv.jsonl'):
    o=json.loads(l);kd,F,tg,sd=o['key'];S={'center':1e-5,'ray':1e-4,'unif':1}[kd];p=np.array(o['p']);R={}
    for N in (161,321,641,1281): P=Prob(kd,F,N,sd,S);R[N]=P.ev(p);G=(N-1)//160
    K=R[1281][0];q=(np.array([R[N][1] for N in R])-1)/K;i=q[0].argmin();
    for a in np.argsort(q[0])[:6]: print(o['key'],(P.li[a]//G,P.lj[a]//G),'K',[round(R[N][0][a],4) for N in R],'J',np.round(q[:,a],4))
    m=K>.01;b=np.where(m)[0][q[3][m].argmin()];print(' true min',(P.li[b]//G,P.lj[b]//G),q[:,b],'worst err 321:',np.abs(q[1]-q[3])[m].max(),'x',R[161][2])
