import sys,numpy as np; from scipy.interpolate import CubicSpline
z=np.load(sys.argv[1]); x=z['x']; I=x<=1.0001; S={k:CubicSpline(z['T'+k],z['Y'+k][:,I]) for k in '123'}; tt={k:CubicSpline(z['T'+k],z['t'+k]) for k in '123'}; rg={k:(z['T'+k][0],z['T'+k][-1]) for k in '123'}
ins=lambda k,T:rg[k][0]<=T<=rg[k][1]
print('overlap of stages: rms difference', [(a,b,T,round(float(np.sqrt(np.mean((S[a](T)-S[b](T))**2))),4)) for a,b,T in (('1','2',6.6),('1','2',8.),('1','2',9.),('2','3',10.4),('2','3',11.5),('2','3',12.5))])
pick=lambda T:next((k for k in '123' if ins(k,T)),None)
pick2=lambda T:next((k for k in '321' if ins(k,T)),None)
for H in (3.838,):
    print('T0  stage pair  rms(h(T0+H)+h(T0)-const) const  rms(h(T0)) dt')
    for T in np.arange(1.8,15.6,.4):
        for a,b in {(pick(T),pick(T+H)),(pick2(T),pick2(T+H)),(pick(T),pick2(T+H))}:
            if a and b: D=S[a](T)+S[b](T+H); print('%.1f %s-%s %.4f  %.3f  %.3f  dt %.3f'%(T,a,b,D.std(),D.mean(),S[a](T).std(),tt[b](T+H)-tt[a](T)))
def win(k,k2,Ta,Tb,Hs=np.arange(3.6,4.1,.002)):
    s=np.arange(Ta,Tb,.02); r=[]
    for H in Hs:
        D=S[k](s)+S[k2](s+H); c=D.mean(); r.append((np.sqrt(np.mean((D-c)**2)),H,c))
    return min(r)
for a in (('1','1',2.,5.7),('1','2',4.,7.8),('1','2',5.,8.8),('2','2',6.6,9.1),('2','3',7.2,11.),('2','3',9.,12.8),('3','3',10.4,14.2),('3','3',11.2,15.),('3','3',12.,15.2)):
    try: print('window',a,'rms %.4f H %.3f const %.3f'%win(*a), 'rms h %.3f'%np.sqrt(np.mean((S[a[0]](np.arange(a[2],a[3],.02))-S[a[0]](np.arange(a[2],a[3],.02)).mean())**2)))
    except Exception as e: print(a,e)
