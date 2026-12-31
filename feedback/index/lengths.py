"""L9: durations of the major and minor piece of phi_c over one period, units of the half period of solution 1"""
import sys; sys.argv=['x']; from importlib import import_module; nx=import_module('next')
H=None
for l in sorted(nx.F_): p,q,A,B=nx.pieces(l); H=H or A; print(l,'major %.3f minor %.3f'%(A,B),'units %.2f %.2f'%(A/H,B/H),'rounded',round(A/H),round(B/H),'N by L9',round(A/H)+round(B/H)-1,'N by rule',sum(l)-1)
