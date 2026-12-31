"""self-check of the discrete operators of full.py"""
import numpy as np; from full import S
s=S(96,5,20); x=s.x; f=np.exp(x); g=np.cos(np.pi*s.sg)+np.sin(3*np.pi*s.sg)
assert abs(s.D@f-f).max()<1e-8 and abs(s.I@f-(f-1)).max()<1e-12 and abs(s.AC@f-(np.e-1))<1e-12 and abs(s.eC@f-np.e)<1e-12 and abs(s.Dt@g-(-np.pi*np.sin(np.pi*s.sg)+3*np.pi*np.cos(3*np.pi*s.sg))).max()<1e-8
h=np.outer(np.cos(np.pi*s.sg),1-x)+np.outer(np.sin(np.pi*s.sg),x**2)*.3; f,J=s.rhs(h,True); d=np.outer(s.sg,np.cos(x)); e=1e-6
assert abs((s.rhs(h+e*d)-s.rhs(h-e*d))/2/e-np.einsum('tij,tj->ti',J,d)).max()<1e-5; print('ok')
