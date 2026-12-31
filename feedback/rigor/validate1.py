"""solution 1 in RT's norm against numbers printed in RT (Section 5.2): column (e_4)_{1,7}=i : |f|/|e| = 1156600*2^-13 ; exterior column 1_0_212_750 : 550*2^-10 (weight operator A of RT included)"""
from cols import *
s=Cols(json.load(open('cfg1.json'))); s.setcore('data/core1.npy'); print('tail',s.tails)
for tol in (.45,1e-3,1e-6): r=s.column(3,1,7,1,tol=tol,itmax=30); print(r,'RT |f|/|e| = %.3f'%(1156600/2**13))
assert abs(r['B']-1156600/2**13)<.2
x=np.zeros((4,751,107,2)); x[1,750,106,0]=1; t,E=s.TA(x,0.,750,60,120,107+31,751+120,True); W=s.W(138,871,212,750,1); m=2*np.arange(138)[None]+SM[:,None]; n=np.arange(871)
A=np.where((m<250)[:,None]&(n<750)[None,:,None],1.5625,1.); A=np.where((m<200)[:,None]&(n<600)[None,:,None],2.,A); A=np.where((m<150)[:,None]&(n<450)[None,:,None],4.,A)
print('exterior column: %.4f, RT upper bound %.4f, error bound %.1e'%((abs(t).sum(3)*W*A).sum(),550/1024,(E*W).sum()))
for q in ((0,0,3),(1,16,61),(3,17,61),(2,26,47),(0,40,81),(1,0,0),(3,1,0)): print(s.column(*q,0))
