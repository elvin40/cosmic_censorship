"""Core quantities at the phases t0+s: rho_c, central rate k_c=|d phi_c/dT| with T=-log|u|, and (states) usage: core.py states shifts"""
from cone import *
def kc(s,h,H):
    g,lz,v=clock(s,h,H); T=g*H-lz; n=len(g)-1; f=mis(g,v,k=5).derivative()(g)/mis(g,T,k=5).derivative()(g); return g,np.exp(lz)/2,f
if __name__=='__main__':
    sh=[float(v) for v in sys.argv[2].split(',')]; print('shift after min rho_c  ',' '.join('%7.2f'%v for v in sh))
    for nm in sys.argv[1].split(','):
        s,h,H=load(D0+'/st/'+nm); g,r,k=kc(s,h,H); i=r[:-1].argmin(); n=len(g)-1; ix=[int(round(i+v/H*n))%n for v in sh]
        print(nm,'H %.4f min rho_c %.6f | max |k_c| %.4f at shift %.3f'%(H,r.min(),abs(k).max(),((abs(k[:-1]).argmax()-i+n//2)%n-n//2)*H/n)); print('   |k_c|',' '.join('%7.3f'%abs(k[j]) for j in ix)); print('   rho_c/min',' '.join('%7.3f'%(r[j]/r.min()) for j in ix))
