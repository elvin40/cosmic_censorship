"""New background with 160 nodes for family 1, own tuning run, written to bg160/ only."""
import os; os.environ['BGDIR']=os.path.dirname(os.path.abspath(__file__))+'/bg160'
from rcommon import *
if __name__=='__main__':
    if not os.path.exists(os.environ['BGDIR']+'/bg_200_0.35_3.0_160.npz'): lib.make('200_0.35_3.0',160)
    B,S=bgrun('200_0.35_3.0',160,Tend=6.); K=spectral(B,S,TX[0],96)
    for n in (16,32,48): m=spec_margin(K,n); print('bg 160 T %.3f M 96 n %d margin %+.4f t %.0f..%.0f'%(K['T'],n,m[0],*m[2]))
