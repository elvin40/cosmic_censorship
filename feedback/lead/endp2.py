"""end of the jump curve: general version. The jump is present for c on one side. usage: endp2.py slice N cin cout rounds out ; cin = c with a jump, cout = c without a jump; b guess from the a-file and the out-file"""
from stage import *
def go(f,N,ci,co,rounds,out,nc=8,cut=4.5,npl=28):
    fs=[f.replace('.npz','a.jsonl'),out]; bw=None
    for k in range(rounds):
        A=[d for g in fs if os.path.exists(g) for d in map(json.loads,open(g))]; K=[(d['c'],d['lo']['b'],d['db'],abs(d['hi']['v']-d['lo']['v'])) for d in A if d['db']<1e-6 and abs(d['hi']['v']-d['lo']['v'])>.04]; K.sort(key=lambda x:abs(x[0]-co)); q=K[:5]; p=np.polyfit([x[0]-co for x in q],[x[1] for x in q],min(2,len(q)-1)); bf=lambda c:np.polyval(p,c-co); fit=max(abs(bf(x[0])-x[1]) for x in q); bw=max(abs(co-ci)*.1/(1+2*k),5*fit)
        print('round',k,ci,co,'bw %.2e'%bw,flush=True); R=jumps(f,N,np.linspace(ci,co,nc),bf,bw,npl,out,aw=1e-5,pb=(float(bf((ci+co)/2)),(ci+co)/2),cut=cut); J=[r for r in R if r['db']<1e-7*max(1,bw*1e2) and abs(r['hi']['v']-r['lo']['v'])>.04]
        if not J: print('no jump'); return
        s=np.sign(co-ci); c=max((r['c'] for r in J),key=lambda c:c*s); h=(co-ci)/(nc-1); ci,co=c-h*.5,c+h*1.5
if __name__=='__main__': a=sys.argv; go(a[1],int(a[2]),float(a[3]),float(a[4]),int(a[5]),a[6])
