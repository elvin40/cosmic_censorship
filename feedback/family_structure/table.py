"""Tables from out/*.json"""
import json,sys,numpy as np; g=lambda n:json.load(open('out/%s.json'%n)); lL=np.log(2+3**.5)
N=['s2B','s3B','s4C','s5B','p6','t6c','y7','d21B','d31B','d41B','d51B','d61B','d61A','d32B']
print('name P kappa P(1-k) drift | zeros theta_C, center | minima a<.5 | time a>.8, >.99 | swing C, center | rho_min | kmax kmean')
for n in N:
    r=g(n); print('%-5s %.5f %.5f %.5f %.3f | %d %d | %d | %.3f %.3f | %.3f %.3f | %.5f | %.3f %.3f'%(n,r['P'],r['kappa'],r['P']*(1-r['kappa']),r['drift'],r['zeros_theta_C'],r['zeros_center'],r['minima_a_below_half'],r['time_a_above_08'],r['time_a_above_099'],r['swing_C'],r['swing_center'],r['rho_min'],r['k_max'],r['k_mean']))
print('\nrates (angle/pi)'); 
for n in N: r=g(n); print('%-5s'%n,' '.join('%.3f'%a+('' if abs(b)<1e-6 else '-' if abs(abs(b)-1)<1e-6 else '(%.2f)'%b) for a,b in r['rates']))
print('\ncore curve: Z/H, spread; Z/H, k, T/H, rho/H at 11 equal times')
for n in N[:7]:
    r=g(n); f=lambda k:' '.join('%6.2f'%v for v in r[k][::16]); print('%-4s H %.4f Z %.3f Z/H %.4f spread %.3f front meets core %.2f after front at C'%(n,r['H'],r['Z'],r['Z_over_H'],r['Z_spread'],r['core_meets_front'])); print('  Z/H  ',f('curve_Z_over_H')); print('  k    ',f('curve_k')); print('  T/H  ',f('curve_T_over_H')); print('  rho/H',f('curve_rho_over_H')); print('  Bessel',np.round(r['bessel'],3))
print('\nlocal growth of m on C for the leading mode against 1+2nu/U, nu=(lam-1)H/log L, U=2s+2H/(L-1), s=time since the front')
for n in N[1:7]:
    r=g(n); H=r['H']; lam=r['rates'][0][0]; t,l=map(np.array,r['mode_C']); T=np.r_[t,t+H]; Y=np.r_[l,l+lam*H]; T,i=np.unique(T,return_index=True); Y=Y[i]; nu=(lam-1)*H/lL; o=[]
    for x in np.linspace(.1,.9,9):
        s=x*H; w=.05*H; d=(np.interp(r['tF']+s+w,T,Y)-np.interp(r['tF']+s-w,T,Y)) if r['tF']+s+w<2*H else (np.interp(r['tF']+s+w-H,T,Y)-np.interp(r['tF']+s-w-H,T,Y)); o.append((d/(2*w),1+2*nu/(2*s+2*H/(1+3**.5))))
    print('%-4s nu %.2f meas '%(n,nu),' '.join('%5.2f'%a for a,b in o),'\n              pred ',' '.join('%5.2f'%b for a,b in o))
