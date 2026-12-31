"""Column test on Modal CPU. Results: one jsonl file per chunk on the volume, one line per column; finished columns are skipped on a rerun.
modal run modal_cols.py --lst LIST.json --out NAME [--first 0 --count N] [--chunk 50 --workers 6] [--sharp 1: constraint system]"""
import modal, json, os, time
app=modal.App("column-test"); vol=modal.Volume.from_name("column-test",create_if_missing=True); D='/root/w'
img=modal.Image.debian_slim(python_version="3.13").apt_install("gcc").pip_install("numpy==2.5.5","scipy==1.18.1","python-flint==0.9.0")
for f in ('kern.c','common.py','cols.py','rt.py','inv.py','spec.py','cfg2.json','cfg2s.json','data/ref3.npz'): img=img.add_local_file(f,f'{D}/{f}')
def setup(sharp):
    import subprocess,sys; sharp and os.environ.update(SHARP='1'); os.chdir(D); subprocess.run('gcc -O3 -march=native -shared -fPIC -o kern.so kern.c -lm',shell=True,check=True); sys.path.insert(0,D)
@app.function(image=img,volumes={'/v':vol},cpu=4,memory=8192,timeout=1500,max_containers=1)
def core(sharp):
    os.environ.update({k:'4' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS')}); t=time.time()
    n='core2s' if sharp else 'core2'
    if os.path.exists(f'/v/{n}.npy'): return 0.
    setup(sharp); from cols import Cols; Cols(json.load(open(n.replace('core','cfg')+'.json'))).core(f'/tmp/{n}.npy'); import shutil; shutil.copy(f'/tmp/{n}.npy',f'/v/{n}.npy'); vol.commit(); return time.time()-t
@app.cls(image=img,volumes={'/v':vol},cpu=1,memory=2560,timeout=1200,max_containers=100,scaledown_window=5)
class Work:
    sharp:int=modal.parameter(default=0)
    @modal.enter()
    def start(s):
        s.t0=time.time(); setup(s.sharp); n='core2s' if s.sharp else 'core2'; import shutil,cols; vol.reload(); shutil.copy(f'/v/{n}.npy','/tmp/c.npy'); s.S=cols.Cols(json.load(open(n.replace('core','cfg')+'.json'))); s.S.setcore('/tmp/c.npy'); s.up=time.time()-s.t0
    @modal.method()
    def run(s,name,k,cols_):
        t=time.time(); os.makedirs(f'/v/{name}',exist_ok=True); f=f'/v/{name}/{k:06d}.jsonl'; rows=[]
        if os.path.exists(f): rows=[json.loads(x) for x in open(f) if x.endswith('}\n')]
        done={(r['j'],r['m'],r['n'],r['ph']) for r in rows}; g=open(f,'w'); g.writelines(json.dumps(r)+'\n' for r in rows); c=0
        for j,m,n in cols_:
            for ph in ((0,) if m==0 else (0,1)):
                if (j,m,n,ph) not in done: r=s.S.column(j,m,n,ph); rows.append(r); g.write(json.dumps(r)+'\n'); g.flush(); c+=1; c%50==0 and vol.commit()
        g.close(); vol.commit(); return dict(k=k,new=c,sec=time.time()-t,start=s.up,rows=rows)
@app.local_entrypoint()
def main(lst:str,out:str,first:int=0,count:int=10**9,chunk:int=50,workers:int=6,sharp:int=0):
    L=[q[:3] for q in json.load(open(lst))['list']][first:first+count]; print('points',len(L),'core block seconds',core.remote(sharp),flush=True); W=Work.with_options(max_containers=workers)(sharp=sharp)
    ks=list(range(0,len(L),chunk)); os.makedirs(f'data/{out}',exist_ok=True); t=time.time(); n=s=u=0
    for r in W.run.starmap([(out,first+k,L[k:k+chunk]) for k in ks],order_outputs=False,return_exceptions=True):
        if isinstance(r,Exception): print('failed chunk',repr(r)[:200]); continue
        json.dump(r['rows'],open(f"data/{out}/{r['k']:06d}.json",'w')); n+=r['new']; s+=r['sec']; print(f"chunk {r['k']} new {r['new']} sec {r['sec']:.1f} startup {r['start']:.1f} Zmax {max(q['Z'] for q in r['rows']):.3f} Bmax {max(q['B'] for q in r['rows']):.3g}",flush=True)
    print('columns',n,'container seconds in columns %.1f'%s,'per column %.3f'%(s/max(n,1)),'elapsed %.0f'%(time.time()-t))
