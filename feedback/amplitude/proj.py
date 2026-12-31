"""Coefficient of the amplitude perturbation h (data of Z on the cone of phase t0) in the growing modes. Linear flow of h_t=(gb/gb1-x)h_x+(g-gb)theta/(x gb1) on polynomials in x (third/dss.py).
M=-S_H half-period map; left eigenvectors l_j(t), right v_j(t) (max|v_j|=1 on [0,1]); c_j(t)=l_j.h/(l_j.v_j). Source S=Lh-h_t: c_j'=lam c_j-l_j.S.  args: n nx,.. sub"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import expm
n=int(sys.argv[1]);D=os.path.dirname(os.path.abspath(__file__));P=D+'/../third';os.chdir(P);sys.path.insert(0,P);sys.argv0=sys.argv[:]
import dss
def field(nx,nt=128):
    if n==3:
        from flo import sampled
        h,H,a=sampled('sol/P3c_K48.npz',nt,nx); return h,H,a
    from load import load,sample
    s,u=load('sol/'+{1:'thr_two',2:'second_K64'}[n]+'.npz'); o=dss.X(nx); return sample(s,u,o.x)[0],u[-1],s.info(u)['a']
known={1:[2.674],2:[2.877,1.761,1.11],3:[3.0925,2.1906,1.6793,1.1275,.7126]}[n]
for nx in map(int,sys.argv[2].split(',')):
    h,H,a=field(nx); p=dss.Prob(4,nx); o=p.o; nt=len(h); sub=int(sys.argv[3]); m=nt*4*sub; dt=H/m
    full=np.r_[h,-h]; nn=len(full); c=np.fft.fft(full,axis=0)/nn; k=np.fft.fftfreq(nn,1/nn); s3=np.sqrt(3)/6
    F=lambda t:np.real(np.exp(1j*np.pi/H*np.outer(np.atleast_1d(t),k))@c)
    nph=16; U=[]; 
    for q in range(nph):
        M=np.eye(nx)
        for i in range(q*m//nph,(q+1)*m//nph):
            L=dss.rhs(o,F(np.array([i+.5-s3,i+.5+s3])*dt),True)[1]; M=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1]))@M
        U.append(M)
    M=np.eye(nx)
    for u_ in U: M=u_@M
    w,vl=np.linalg.eig(-M.T); w2,vr=np.linalg.eig(-M)
    print('solution',n,'nx',nx,'nt',nt,'steps',m,'H %.7f <a> %.6f'%(H,a),flush=True)
    for lam0 in [1-a]+known:
        j=np.argmin(abs(w-np.exp(lam0*H))); i=np.argmin(abs(w2-w[j])); lam=np.log(abs(w[j]))/H; l=np.real(vl[:,j]); v=np.real(vr[:,i])
        ls=[None]*nph+[l]; vs=[v]                       # l(t) backward, v(t) forward
        for q in range(nph-1,-1,-1): ls[q]=np.exp(-lam*H/nph)*(U[q].T@ls[q+1])
        for q in range(nph): vs.append(U[q]@vs[-1]*np.exp(-lam*H/nph))
        cs=[];src=[]
        for q in range(nph):
            t=q*H/nph; ht=F(t)[0]; f,L=dss.rhs(o,ht[None],True); S=L[0]@ht-f[0]; vv=vs[q]/abs(vs[q]).max(); vv=vv*np.sign(vv[0] if abs(vv[0])>.05 else vv[-1]); nrm=(-1.)**0*ls[q]@vv
            cs.append(ls[q]@ht/nrm); src.append(ls[q]@S/(ls[q]@vs[q])*np.sign(ls[0]@F(0.)[0]/(ls[0]@vs[0])))
        cc=np.array([ls[q]@F(q*H/nph)[0]/(ls[q]@vs[q]) for q in range(nph)]); cc=cc*np.sign(cc[0]); src=np.array(src)
        # Floquet closure: v(H)=-v(0) up to sign handled by continuity
        print('  rate %.5f mult %.3f%+.0ej  |c| (h on mode of sup norm 1) by phase:'%(lam,w[j].real,w[j].imag),np.round(np.abs(cs),3),'min %.4f max %.4f'%(np.abs(cs).min(),np.abs(cs).max()),'| c(t) one sign:',bool((cc>0).all()),'| source l.S one sign:',bool((src>0).all()),'| identity lam*mean c/mean(l.S) %.5f'%(lam*cc.mean()/src.mean()),flush=True)
    np.savez(D+'/proj%d_%d.npz'%(n,nx),w=w)
