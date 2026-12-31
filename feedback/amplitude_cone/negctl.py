"""Negative control of cert.py: below K=0.53452 no box may be certified as growing."""
from cert import *
for k in (3333333,4000000,5000000,5300000,5340000,5345000): print(k/1e7,one(((k,10**7),(k+1,10**7),'grow'))[1:])
print('0.5347',one(((53470000,10**8),(53470001,10**8),'grow'))[1:])
