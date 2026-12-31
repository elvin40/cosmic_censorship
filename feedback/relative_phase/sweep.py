"""l=1,2: curvature at which the slowest converged pair of solution 1 crosses rate 0 (FE operator, grid 64x8x12 and 96x10x14)"""
import sys; src=open('fe.py').read(); out={}
for g in (['64','8','12'],['96','10','14']):
    sys.argv=['fe.py']+g+['-1.2,-1.3,-1.4,-1.5,-1.6','1']; exec(src)
    sys.argv=['fe.py']+g+['-4,-4.2,-4.4,-4.6','2']; exec(src)
    sys.argv=['fe.py']+g+['-4','3']; exec(src)
