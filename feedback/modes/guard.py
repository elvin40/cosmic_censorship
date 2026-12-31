"""Memory watchdog: aborts the process above LIMIT GB of physical footprint (counts compressed and swapped pages, which the resident size does not) or below 2 GB of free disk."""
import ctypes,os,threading,time,shutil,resource
LIMIT=4.
_l=ctypes.CDLL('/usr/lib/libproc.dylib')
def footprint():
    b=(ctypes.c_uint64*64)(); r=_l.proc_pid_rusage(os.getpid(),0,b)          # rusage_info_v0: uuid(2 words), user, sys, pkg_wk, int_wk, pageins, wired, resident, phys_footprint
    return (b[9] if r==0 else resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)/1e9
def _w():
    while True:
        f=footprint(); d=shutil.disk_usage('/System/Volumes/Data').free/1e9
        if f>LIMIT or d<2: print('ABORT: footprint %.2f GB, free disk %.2f GB'%(f,d),flush=True); os._exit(3)
        time.sleep(.05)
threading.Thread(target=_w,daemon=True).start()
if __name__=='__main__':
    print('start %.3f GB'%footprint()); LIMIT=.5; x=bytearray(700_000_000)
    for i in range(0,len(x),4096): x[i]=1
    time.sleep(2); print('guard did not fire')
