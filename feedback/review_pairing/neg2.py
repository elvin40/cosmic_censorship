from mid import *
for sd in (141,55):
    a=(sd,300);g=np.random.default_rng(sd);v=lin(300);f1,f2=g.choice(FM,2);h1,h2=[(lambda h:h*thr(v,h,1e-9))(rnd(g,v,f)) for f in (f1,f2)]
    if g.random()<.5: h2=-h2
    x,e=(.9999,5e-5);A,B,M=x*h1+e*(h2-h1),x*h1-e*(h2-h1),x*h1;KA,KB,KM=[allK(v,z)[2] for z in (A,B,M)];d=(A-B)/2;t=1e-3/np.ptp(d);W=allK(v,t*d)[2]/t**2
    gc=(np.exp(-KM)-(np.exp(-KA)+np.exp(-KB))/2);j=np.argsort(gc)[:5];print(sd,f1,f2,'h1 critical ray',v[allK(v,h1*(1+1e-6))[1]-1]);
    for i in j: print('v %.4f K %.4f %.4f %.4f gap conc %.3g gapK2 %.3g gapK %.3g'%(v[i],KA[i],KM[i],KB[i],gc[i],W[i],(KA[i]+KB[i])/2-KM[i]))
