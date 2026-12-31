import json,numpy as np
S=json.load(open('data/seq.json')); q=[S['thr_two'],S['second_K64'],S['P3a_K56']]; F=[S[k] for k in S if k.startswith('p4')]
g=lambda k:[r[k] for r in q]+[float(np.mean([r[k] for r in F]))]; sp=lambda k:max(r[k] for r in F)-min(r[k] for r in F)
for k in ('P','a','e','P1a','Pa','mumax','muC','amin','amax','swing0','swingC','time_a_above_09'): v=np.array(g(k)); print('%-16s'%k,v.round(6),'steps',np.diff(v).round(5),'second differences',np.diff(v,2).round(5),'spread of solution 4: %.1e'%sp(k))
P=np.array(g('P')); e=np.array(g('e')); n=np.arange(1,5); c=np.array(g('P1a'))
print('1-amax',1-np.array(g('amax')),'c4-c_n',c[3]-c,'e-(P/c4-1)',e-(P/c[3]-1))
p=np.polyfit(n[1:],P[1:],1); print('P linear n=2..4',p,'residual',P-np.polyval(p,n)); p=np.polyfit(n,e,1); print('e linear n=1..4',p,'residual',e-np.polyval(p,n))
p=np.polyfit(np.log(n),np.log(P),1); print('P power law',np.exp(p[1]),p[0],'residual',P-np.exp(np.polyval(p,np.log(n))))
top=np.array([2.674078,2.877418,3.092523]); print('top rate steps',np.diff(top),'top/a',top/g('a')[:3] if 0 else top/np.array(g('a')[:3]),'top*H',top*P[:3]/2)
print('P5 from last step',P[3]+(P[3]-P[2]))
print('THEIRS, steps of the period at other D')
T={5:{3:8.541469592818,4:11.16955146069},6:{3:6.694770372137,4:8.570119162751},7:{3:5.546740588227,4:6.908310122774,5:8.278286184495},7.5:{4:6.321292761727,5:7.508786832074},8:{2:3.7640916,4:5.843296296642,5:6.884854642214,6:7.927955356294},12:{3:3.396245950236,4:3.881116805972,5:4.361442040370,6:4.839178841659},20:{4:2.702078779315,5:2.892606621573,6:3.082399582878,7:3.271797401444,8:3.460989873458,9:3.650095546557,10:3.839196232948,11:4.028353274846},24:{4:2.446049431903,6:2.716361529337,7:2.852154397670,8:2.988310514742,9:3.124786765157,10:3.261549813981,11:3.398575376785}}
for D,r in T.items(): k=sorted(r); st=[(r[b]-r[a])/(b-a) for a,b in zip(k,k[1:])]; print(D,k,np.round(st,5),'times (D-2)^1.5',np.round(np.array(st)*(D-2)**1.5,2))
print('D=4 OURS',np.diff(P).round(4),'times 2^1.5',(np.diff(P)*2**1.5).round(2))
Dl={1:1.643893745,2:1.496022781,3:1.385298618,4:1.298614211,5:1.228212336,6:1.169417644,7:1.1192519,8:1.0757192,9:1.0374245,10:1.003357,11:.972766,75:.462308,100:.407594}
w={k:(2*np.pi/v)**2 for k,v in Dl.items()}; print('D=inf THEIRS omega^2 steps',[(k+1,round(w[k+1]-w[k],4)) for k in range(1,11)],(w[100]-w[75])/25)
