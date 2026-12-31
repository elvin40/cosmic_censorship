from diag import *
FULL=('U','b','l','p','m','s0','s1','n','k')
for th in (.5,.6,.75): print('F0 theta',th,[go2(0,[('a',d*p,d),('b',d*(p+th*U*U),-d)],s) for s in (S1,S4)],flush=True)
L=2*s1*(p+h*U*U)-U*b*p-(1/3)*U*U*U*b+p*p+p*U*U+(1/3)*U*U*U*U
print('F1 ideal',[go2(1,[('a',L,None)],s) for s in (S1,S4)],flush=True)
print('F1 max(L,old)',[go2(1,[('a',.5*L+.5*(p*(p+2*s1-.125*b*b-U*b)),None)],s) for s in (S1,S4)],flush=True)
