"""Shared data: norm, reference in double precision with error bounds, multiplier fields. u=2^-53.
Norm on fields: |v| = sum_i g_i sum_{m,n in Z} k1^|m| k2^|n| (|Re|+|Im|); on R+fields add |lambda|."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(k,'1')
import numpy as np, json
u=2.**-53; SM=np.array([0,0,0,1])                       # parity of m in the fields
SHARP=bool(os.environ.get('SHARP'))                      # SHARP=1: the constraint system of RT (their sharp system), fields 0 and 1 only
PAIRS=[(0,0),(0,1),(1,0),(1,1)] if SHARP else [(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(2,0),(2,1),(2,3),(3,1),(3,3)]
def full(C):
    """(M,N), m,n>=0 -> (2M-1,2N-1) all m,n"""
    X=np.concatenate([C[...,:0:-1],C],-1); return np.concatenate([np.conj(X[...,:0:-1,:]),X],-2)
def multipliers(w,absolute=False):
    """R,R' (4,4,M,N): derivative of S Xi Gamma_2 at w: out_i = sum_j R_ij*x_j + R'_ij*(P x_j). absolute=True: majorants (|.| of every term)"""
    sg=1-2*(np.arange(w.shape[-1])%2); a,b,c,d=w; B,C,D=-b*sg,-c*sg,-d*sg; z=0*a; h=.5; m=1.
    if SHARP:                                             # Gamma_2^sharp(w,x) ; Pb=-B, Pc=-C
        if absolute: a,b,c,B,C=map(abs,(a,b,c,B,C)); R00,R01,P01,R10,R11=h*(b+B+C+c),h/2*(a+b+B+2*C),h/2*(a+b+B+2*c),h*(a+b+B),h*(a+b+3*B)
        else: R00,R01,P01,R10,R11=h*(b-B+C-c),h/2*(-a+b-B-2*C),h/2*(-a-b+B-2*c),h*(a-b-B),h*(-a+b-3*B)
        z=0*R00; return np.array([[R00,R01,z,z],[R10,R11,z,z],[z]*4,[z]*4]),np.array([[z,P01,z,z],[z]*4,[z]*4,[z]*4])
    if absolute: a,b,c,d,B,C,D=map(abs,(a,b,c,d,B,C,D)); z=0*a; m=-1.
    R=np.array([[h*(a-m*b-3*m*B+2*C) if m>0 else h*(a+b+3*B+2*C), h*(b+2*C+a+B) if m<0 else h*(-a+b-B-2*C), z, z],
      [h*(a+b+B) if m<0 else h*(a-b-B), h*(a+b+3*B) if m<0 else h*(-a+b-3*B), z, z],
      [h*(a+b+B) if m<0 else h*(-a+b+B), h*(a+b+B) if m<0 else h*(a-b+B), z, D if m<0 else -D],
      [z, D if m<0 else -D, z, B if m<0 else -B]])
    Rp=np.array([[z, h*(3*a+b+B+2*C) if m<0 else h*(3*a+b-B-2*C), (a+b+B) if m<0 else -(a-b+B), 2*D],
      [z, h*(a+3*b+B) if m<0 else h*(a+3*b-B), z, z],
      [z, h*(a+b+B) if m<0 else -h*(a+b-B), z, d],
      [z, d, z, b]]); return R,Rp
def nrm(C,k1,k2):                                          # upper bound of the norm of (M,N) coefficient arrays (rounding factor 1+1e-12)
    M,N=C.shape[-2:]; m,n=np.arange(M)[:,None],np.arange(N); W=np.where(m==0,1,2)*np.where(n==0,1,2)*k1**m*k2**n; return ((abs(C.real)+abs(C.imag))*W).sum((-1,-2))*(1+1e-12)
class Norm:
    def __init__(s,k1,k2,g): s.k1,s.k2,s.g=float(k1),float(k2),np.array(g,float)
    def K2(s,mu): q=1/s.k2; return 2/mu*(1+q)/(1-q)*(1+1e-12)          # RT: |O^-1| and |O^-1 DO|, diagonal in the fields
    def gam(s):
        """|S Gamma_1| in this norm; divxi has norm <= 2/k2/(1-k2^-2)"""
        c=2/s.k2/(1-s.k2**-2)*(1+1e-12); g=s.g
        if SHARP: return c*g[1]/g[0]
        return c*max((g[1]+g[2])/g[0],2*1.,2*1.)   # x1->(2),(3); x2-P x2 ->(2); x4-P x4->(4)
    def mult(s,w):
        """norm of x -> 2 S Xi Gamma_2(w,x) from the triangle inequality"""
        R,Rp=multipliers(abs(w.real)+abs(w.imag),True); T=nrm(R,s.k1,s.k2)+nrm(Rp,s.k1,s.k2); return max((s.g@T)/s.g)*(1+1e-12)
    def quad(s):
        """C with |S Xi Gamma_2(v,w)| <= C|v||w|"""
        r=0
        for k in range(4): w=np.zeros((4,1,1)); w[k]=1/s.g[k]; r=max(r,s.mult(w)/2)
        return r
def load(f,Mr,Nr,N):
    """truncated reference; tail = bound of the norm of the operator given by the omitted coefficients, tail_a = |omitted part of a|"""
    z=np.load(f); w,a,mu=z['w'],z['a'],float(z['mu']); t=w.copy(); t[:,:Mr,:Nr]=0; return dict(mu=mu,w=w[:,:Mr,:Nr].copy(),wfull=w,a=a,tail=N.mult(t),norm=N)
if __name__=='__main__':
    from rt import RT; rng=np.random.default_rng(0); s=RT(12,14); f=lambda:s.unpack(rng.standard_normal(s.size)); w,x=f(),f(); R,Rp=multipliers(w); par=1-2*(np.arange(14)%2)
    from scipy.signal import fftconvolve; W=RT(24,28); pd=lambda X:np.pad(X,((0,0),(0,12),(0,14))); Y=W.proj(W.coef(W.quad(W.grid(pd(w)),W.grid(pd(x))))); o=np.zeros((4,45,53),complex)
    for i in range(4):
        for j in range(4): o[i]+=fftconvolve(full(R[i,j]),full(x[j]))+fftconvolve(full(Rp[i,j]),full(x[j]*par))
    o=o[:,22:,26:]; o=o*W.mask[:,:23,:27]; print('multiplier table against rt.py',abs(o-Y[:,:23,:27]).max()); assert abs(o-Y[:,:23,:27]).max()<1e-10
    A,Ap=multipliers(w,True); assert (A>=abs(R)-1e-13).all() and (Ap>=abs(Rp)-1e-13).all()
