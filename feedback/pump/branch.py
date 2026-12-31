"""Branch of phi for solution 1 (real, simple for all eps): zeros over a period of the mass response q of its eigenvector and of the second branch. usage branch.py NAME STEPS ne k"""
import sys; A=sys.argv[:]; sys.argv=['track.py',A[1],A[2],'1']+A[3:]
src=open(__file__.replace('branch.py','track.py')).read(); src=src[:src.index("w0=hom(0.)")]; exec(compile(src,'t','exec'))

for e in np.linspace(0,1,21):
    w,R,U,E=mul(lambda i:(A0[0][i]+e*A1[0][i],A0[1][i]+e*A1[1][i]),True); o=np.argsort(-abs(w)); r=[]
    for k in o[:2]:
        if abs(w[k].imag)>1e-7*abs(w[k]): r.append('complex'); continue
        lam=np.log(abs(w[k]))/H; v=np.r_[0,R[:,k].real]; q=[]
        for i in range(m+1): q.append(d['q'][i]@v*np.exp(-lam*ts[i])); v=E[i]@v if i<m else v
        q=np.array(q); q=q/q[abs(q).argmax()]; r.append('rate %+.4f q in [%+.3f,1] sign changes %d'%(lam,q.min(),(q[1:]*q[:-1]<0).sum()))
    print('eps %.2f'%e,' | '.join(r),flush=True)
