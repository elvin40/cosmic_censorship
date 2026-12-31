"""Secondary curves of SCAN.md 1.9 from runs.csv (uniform grids, 61-point scan and thresholds). Reports every interval of s where mass, radius, stop time, or max mu goes against the expected order."""
import csv,json,numpy as np
D=[l for l in csv.reader(open('runs.csv'))][1:];C=json.load(open('changes.json'));out={}
for l,c in C.items():
    S=c['scan_s']
    for N in (1200,2400):
        q={float(x[3]):x for x in D if x[0]==l and x[1]=='uniform' and int(x[2])==N};T=np.array([[s]+[float(y) for y in q[s][4:10]] for s in S]);co=T[T[:,1]==1];di=T[T[:,1]==0]
        def rev(x,y,sign):  # intervals where sign*y decreases
            d=sign*np.diff(y);i=np.where(d<-1e-3*abs(y[:-1]))[0];r=[]
            for k in i:
                if r and r[-1][1]==k: r[-1][1]=k+1
                else: r.append([k,k+1])
            return ['s %.4g-%.4g: %.4g->%.4g'%(x[a],x[b],y[a],y[b]) for a,b in r]
        s0=c['changes'][0][1]
        x=co[:,0]/s0;print(l,N,'n_coll',len(co),'n_disp',len(di),'s/s* used below');print('   mass  up  violated:',rev(x,co[:,5],1));print('   u_stop down violated:',rev(x,co[:,2],-1));print('   max mu(disp) up violated:',rev(di[:,0]/s0,di[:,3],1))
        print('   u at mu=.9 down violated:',rev(x,co[:,6],-1))
        if N==2400: print('   mass(s/s*):',' '.join('%.3f:%.4g'%(a,b) for a,b in zip(x[::2],co[::2,5])))
        e=T[T[:,1]==0]; bad=[y for y in e if y[6]>=0]
        if bad: print('   crossed 0.9 then dispersed:',bad)
print('undecided',{l:(min(float(x[3]) for x in D if x[0]==l and x[4]=='9'),set(x[5] for x in D if x[0]==l and x[4]=='9')) for l in C if any(x[0]==l and x[4]=='9' for x in D)},'total runs',len(D))
