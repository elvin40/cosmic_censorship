"""One-cone functionals in gamma(d) on a grid, a=1. I (3.3) of ALLORDER.md normalized by g_inf, and I0 in the two forms (3.2) and int g P' KK."""
import jax,jax.numpy as jnp,numpy as np
jax.config.update('jax_enable_x64',True)
def cum(f,t): return jnp.concatenate([jnp.zeros(1),jnp.cumsum((f[1:]+f[:-1])/2*jnp.diff(t))])
def tr(f,t): return jnp.sum((f[1:]+f[:-1])/2*jnp.diff(t))
def tail(f,t): return jnp.concatenate([jnp.cumsum(((f[1:]+f[:-1])/2*jnp.diff(t))[::-1])[::-1],jnp.zeros(1)])   # from the right, no cancellation
def allq(t,ga):
    """t>0 grid; gamma constant on [0,t0]"""
    t0=t[0];g0=ga[0]
    c=lambda f,k,f0: cum(f,t)+f0*t0/(k+1)   # start value for integrand ~ d^k with value f0 at t0
    J=c(ga,0,g0);U=J/t;B=c(J,1,J[0]);N=c(J*J,2,J[0]**2);S1=c(t*ga**2,1,t0*g0**2);S2=c(t*t*ga**2,2,(t0*g0)**2)
    be=ga-U;Pp=be**2;P=cum(Pp,t);T=t[-1];Jl=J[-1]
    # beyond T: gamma=0, J const
    e=tail(ga**2,t);n=tail(t*ga**2,t)
    ad=(Pp[1:]*(1+1/t[1:])+Pp[:-1]*(1+1/t[:-1]))/2*jnp.diff(t);rem=jnp.concatenate([jnp.cumsum(ad[::-1])[::-1],jnp.zeros(1)])+Jl**2*(1/T+1/(2*T*T));Ainf=rem[0];g=jnp.exp(-rem)   # summed from the right: accurate at any A
    q=cum(g*Pp,t);Qinf=q[-1]+Jl**2/T*(g[-1]+1)/2
    E=P[-1]+Jl**2/T
    return dict(t=t,ga=ga,J=J,U=U,B=B,N=N,S1=S1,S2=S2,be=be,Pp=Pp,P=P,e=e,n=n,g=g,Q=q,Qinf=Qinf,E=E,A=Ainf,kap=n[0]+S1[0],E2=tr(e*e,t)+t0*e[0]**2+e[0]*(t0*g0)**2+t0**3*g0**4/3)
def KK(q):
    t=q['t'];L=q['e']+q['J']**2/t;b=q['B']/t**2;T=t[-1];Jl=q['J'][-1]
    R=tail(q['Pp']/t,t)+Jl**2/(2*T*T);w=tail(b*b,t)+Jl**2/T
    return 3*L+q['J']**2-q['N']/t+2*R+2*q['S1']/t+2*q['e']+2*q['n']+q['S2']/t-3*w+t*b*b
def I0a(q):
    t=q['t'];L=q['E']-q['P'];Pp,Q,g=q['Pp'],q['Q'],q['g']
    f=g*L*Pp+2*Q*Pp/t+2*Q*Pp+2*Q/t**2*(q['S1']-q['U']*q['B'])+Q*(t*q['ga']**2+q['S2']/t**2)+g*Pp*(q['J']**2-q['N']/t)
    return tr(f,t)
def I0b(q): return tr(q['g']*q['Pp']*KK(q),q['t'])
def Ifull(q):
    t=q['t'];e=q['e'];U,J=q['U'],q['J'];ga=q['ga'];E,E2,Qi=q['E'],q['E2'],q['Qinf'];z=q['Q']/t**2;t0=t[0]
    g0=ga[0];de=g0*g0*t0;c=lambda f,k: cum(f,t)+f[0]*t0/(k+1)+de*f[0]/e[0]*t0/((k+1)*(k+2))   # int_0^t0 tau^k (e0+de(1-tau/t0))
    ce=c(e,0);Qe=(1+t)**2*q['Pp']*ce+c(e*(1+t)**2*ga**2,0)-U**2*ce-2*U*c(e*J,1)-c(e*J*J,2)
    return I0a(q)-q['kap']*Qi-.5*E*E*(1-Qi)+.5*E2*(1-2*Qi)+tr(z*Qe,t)

def Mker(q):
    """M(s): I = (E2-E^2)/2*exp(-A) + int M(s) s/(1+s) dg(s), g normalized to g(inf)=1. Uses int_0^d e gamma^2 = (E^2-e^2)/2 exactly, so E^2/2 cancels."""
    t=q['t'];e=q['e'];U,J=q['U'],q['J'];ga=q['ga'];E2=q['E2'];t0=t[0];T=t[-1]
    g0=ga[0];de=g0*g0*t0;c=lambda f,k: cum(f,t)+f[0]*t0/(k+1)+de*f[0]/e[0]*t0/((k+1)*(k+2))
    ce=c(e,0);D=ga*(ga-2*U)*ce+(2*t+t*t)*q['Pp']*ce-.5*e*e+c(e*(2*t+t*t)*ga**2,1)-2*U*c(e*J,1)-c(e*J*J,2)
    f=D/t**2;return KK(q)-q['kap']+.5*E2*(1/t-1)+tail(f,t)+D[-1]/T
def dgint(q,M):
    """int M s/(1+s) dg with g exponential-linear in each cell; plus tail after T"""
    t=q['t'];g=q['g'];w=M*t/(1+t);D=jnp.diff(jnp.log(jnp.maximum(g,1e-300)));x=jnp.diff(cum(q['Pp']*(1+1/t),t))
    # cell: g = g1*exp(-x*(1-u)); int w dg = g1*[w1*(1-phi)+w0*(phi-exp(-x))], phi=(1-exp(-x))/x
    xs=jnp.where(x>1e-6,x,1.);ex=jnp.exp(-x);ph=jnp.where(x>1e-6,-jnp.expm1(-xs)/xs,1-x/2+x*x/6)
    return jnp.sum(g[1:]*(w[1:]*(1-ph)+w[:-1]*(ph-ex)))+(1-g[-1])*w[-1]
def Istable(q): return .5*(q['E2']-q['E']**2)*jnp.exp(-q['A'])+dgint(q,Mker(q))
def Qstable(q): return dgint(q,jnp.ones_like(q['t']))
def I0stable(q): return dgint(q,KK(q))
def summary(t,ga):
    q=allq(t,ga);G=q['kap']+q['E2']/2;return dict(I=Ifull(q),Is=Istable(q),I0s=I0stable(q),Qs=Qstable(q),I0a=I0a(q),I0b=I0b(q),Q=q['Qinf'],G=G,kap=q['kap'],E=q['E'],A=q['A'])
if __name__=='__main__':
    import sys;sys.path.insert(0,'../allorder');sys.dont_write_bytecode=True
    from zform import parts
    F=lambda e:e+e*e/2;dF=lambda e:1+e
    for n in (4000,16000):
        t=np.geomspace(1e-5,1e5,n);v=t/(1+t)
        for A,w in((.3,4),(1.5,4),(1.5,9),(4,3)):
            m=A*(np.sin(w)-np.sin(w*v))/w*(1+t);ga=(A*np.cos(w*v)-m)/(1+t)
            s={k:float(x) for k,x in summary(jnp.array(t),jnp.array(ga)).items()};p=parts(np.r_[0,t],np.r_[ga[0],ga],F,dF);gi=np.exp(p['L'])
            print(n,A,w,'Istable %.6g I0s %.6g Q %.6g %.6g'%(s['Is'],s['I0s'],s['Q'],s['Qs']),'I %.6g zform %.6g | I0 %.6g %.6g | G %.4f %.4f A %.3f'%(s['I'],p['I']/gi,s['I0a'],s['I0b'],s['G'],p['G'],s['A']))
