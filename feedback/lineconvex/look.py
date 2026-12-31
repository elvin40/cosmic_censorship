"""Best 'last' minimizers: Gs at the same label as amplitude varies, 2 grids."""
from radv import *
R=sorted((json.loads(l) for l in open('radv.jsonl') if '"last"' in l),key=lambda r:r['vals'][-1][0])[:4]
for r in R:
    b,f0,wm,sd=r['id'];y0,v0=r['vals'][-1][1][:2];print(r['id'],r['vals'][-1])
    for N in (361,721):
        for f in (.02,.2,.6,.9,.99,.999):
            g,_,s,KK,v,vp,H=ev(b,np.array(r['x']),f,N,1e-9,True);w,w1,w2=jets(KK);i=np.argmin(abs(v[::2]-y0));j=np.argmin(abs(v-v0));G=(1-w1**2/(2*w*w2))/w
            print(N,f,'Gs at label %.4f w %.4f'%(G[i,j],w[i,j]),'min over v on cone %.4f'%np.nanmin(np.where((np.arange(N)>2*i+8)&(np.arange(N)<N-2),G[i],9)),'K arr %.2f'%KK[-1,0,-1])
    h=H[0]/(.999*s);k=np.linspace(0,720,25).astype(int);print(np.c_[-np.log(1-v+1e-9)[k],h[k]].round(2).tolist())
