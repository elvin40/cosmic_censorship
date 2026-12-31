from special import *
with get_context('fork').Pool(2) as p:
    for r in p.imap_unordered(job,[(('late',k),.9999,N) for N in (1280,2000) for k in (9,)]): print(r,flush=True)
