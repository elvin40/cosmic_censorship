"""Optimize the weight q in two.py; report half sum at refined resolution, against the measured rates."""
from two import *
def job(nm):
    b=make(nm,10.,.04); T=Two(b,.4,nt=8); lim=lambda p:1e3*max(0,p[2]-.93); a=b.amean(); r=rates(b.map(.8*min(a/(1-a),1),(1.,))[0],b.H,2)[0].real; p=np.zeros(3); v0=T.val([]); fs=[]
    for m in (3,9):
        p=np.r_[p,np.zeros(m-len(p))]; best=None
        for rep in range(2 if m==3 else 4):
            o=minimize(lambda p:T.val(p)+lim(p),p if best is None else best.x,method='Powell',options=dict(maxiter=6,xtol=.02,ftol=1e-3)); best=o
        p=best.x; fs.append(best.fun)
    out='%-13s <a>=%.3f rates %.3f %.3f | half sum q=1: %.3f, 3 par %.3f, 9 par %.3f'%(nm,a,r[0],r[1],v0,*fs)
    for d,Dl in ((.04,.2),(.02,.2),(.02,.1)): b2=make(nm,10.,d); s=Two(b2,Dl,nt=16).S(p); out+=' | d=%.2f D=%.1f: eig %s half sum %.3f'%(d,Dl,np.round(s[:3],2),(s[0]+s[1])/2)
    return out+' p='+str(np.round(p,2).tolist())
if __name__=='__main__':
    with Pool(5) as p:
        for r in p.imap(job,['path 1','path 0.9','path 0.8','path 0.6','path 0.4','rough 8','rough 11','rough 20','rough 22','long 3 1.8 0','long 4 1.8 0','css 0.3333333333','css 0.57613','css 0.69688'],1): print(r,flush=True)
