"""Makes the cached matrices for new N land in this folder instead of the parent folder."""
import os,sys,shutil
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(H); sys.path.insert(0,F)
import evo
os.makedirs(H+'/ops',exist_ok=True)
for n in (64,96,128,160,200):
    if not os.path.exists(f'{H}/ops/ops_{n}.npz'): shutil.copy(f'{F}/ops_{n}.npz',f'{H}/ops/ops_{n}.npz')
evo.__file__=H+'/ops/evo.py'
