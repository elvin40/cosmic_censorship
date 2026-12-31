import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'../amplitude_cone')
from cert import *
for k in (3333333,5345000): print(k/1e7,one(((k,10**7),(k+1,10**7),'grow'))[1:])
print('0.5347',one(((53470000,10**8),(53470001,10**8),'grow'))[1:])
