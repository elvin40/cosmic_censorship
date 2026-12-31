"""First increase for the leading mode (start phase 0) and for smooth random data: time/H, place, zero of theta. From res/."""
import numpy as np,sys,os; D=os.path.dirname(os.path.abspath(__file__)); W=['center','C','interior','center+C']
for nm in sys.argv[1:]:
    z=np.load(D+'/res/%s.npz'%nm); r=z['rec']; vs=list(z['vs']); ns=list(z['names']); q=ns.index('mode1'); print(nm)
    for v in ('p','tau','N','m','dkappa','p mod V(N)','m mod V(N)'):
        x=r[(r[:,0]==0)&(r[:,1]==q)&(r[:,2]==vs.index(v))][0]; j=int((x[7]-1)%120+1); xf=z['xf'][j]; tC=z['thC']
        s=r[(r[:,1]<10)&(r[:,2]==vs.index(v))]; o=r[(r[:,1]==25)&(r[:,2]==vs.index(v))]
        b=s[s[:,4]>=0]; tb=(b[:,4]/120)
        print('  %-11s leading mode: t/H %.3f, %s, x=%.3f; theta(C)=%.2f, outermost zero of theta at x=%s | smooth random data: %d of %d increase, median time from the start %.2f H, places center/C/interior %s, counts start %.1f end %.1f (means) | p=1: %d->max %d'%(v,x[7]/120,W[int(x[8])] if x[8]==x[8] else '-',x[9],tC[j],'%.3f'%xf if xf==xf else 'none',len(b),len(s),np.median(tb),[int((b[:,8]==k).sum()) for k in range(3)],s[:,10].mean(),s[:,12].mean(),o[0,10],o[0,11]))
