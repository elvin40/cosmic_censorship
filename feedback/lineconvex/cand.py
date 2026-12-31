"""Candidate companions of (R) on all stored minimizers, radial lines, all labels. D=s d/ds. For a function F>0: CS(F)=1-F'^2/(2FF'') (sqrt F convex iff F''>0, CS>=0).
Aconv: sqrt(r w); logc: log w convex in log s, (wD2w-(Dw)^2)/w^2 ; s2: w convex in s^2, (D2w-2Dw)/w; ysrc: w_y''-rho w_y'+rho^2w_y/2 (propagation in y), relative to the sum of abs; vV: same for w_v is not used."""
from radv import *
def cand(KK,SS,v,wmin=1e-7,g=8,i0=6):
    N=len(v);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];w,w1,w2=jets(KK);S,S1,S2=SS[:,0],SS[:,1],2*SS[:,2];r=v[None]-v[i]-S
    A,A1,A2=r*w,r*w1-S1*w,r*w2-2*S1*w1-S2*w;M=(j>=i+g)&(j<N-2)&(i>=i0)&(w>wmin);o={}
    y=v[::2];wy=[np.gradient(q,y,axis=0) for q in(w,w1,w2)];rho=w1/w
    with np.errstate(all='ignore'):
        cs=lambda F,F1,F2:np.where(F2>0,1-F1**2/(2*F*F2),-5)
        Q=dict(R=cs(w,w1,w2)/w,Aconv=cs(A,A1,A2)/w,logc=((w2+w1)*w-w1**2)/w**2/w,s2=(w2-w1)/w/w,E=(w1/w-2)/w,ysrc=(wy[2]-rho*wy[1]+rho**2*wy[0]/2)/(abs(wy[2])+abs(rho*wy[1])+rho**2*abs(wy[0])/2))
    for k,q in Q.items():
        MM=M&(j>=i+16) if k=='ysrc' else M
        z=np.where(MM,q,99.);a=np.unravel_index(np.argmin(z),z.shape);o[k]=(float('%.4g'%z[a]),float('%.3g'%v[2*a[0]]),float('%.3g'%v[a[1]]),float('%.2g'%w[a]))
    return o
if __name__=='__main__':
    out={}
    for l in open('radv.jsonl'):
        r=json.loads(l);b=r['id'][0]
        if b=='slow' and False: continue
        for f in (.6,.97,.999):
            res=[]
            for N in (361,721):
                v,vp=grid(b,N);h=prof(b,np.array(r['x']),v);h=(h-h[0])/np.ptp(h);s=thr(v,vp,h);H=np.array([s*f*h,s*f*h,0*v]);KK,SS,Kc,c=runK(v,vp,H,np.zeros((3,N)),False,True)
                if c!=-1: break
                res.append(cand(KK,SS,v))
            if len(res)<2: continue
            for k in res[0]:
                a,c=res[0][k][0],res[1][k][0];u=max(a,c)  # value that both grids reach
                if u<out.get((k,f),(9e9,))[0]: out[(k,f)]=(u,a,c,res[1][k][1:],r['id'][0],r['id'][3])
    for k in sorted(out): print(k,out[k],flush=True)
