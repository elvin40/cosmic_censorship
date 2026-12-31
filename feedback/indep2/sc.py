import json; print(json.dumps([['s4base.npz',c,-abs(c)*1.5-1e-2,abs(c)*1.5+1e-2,'LO',0,1e-2,1e-10,1,1e-6,26] for c in (0,.003,-.003,.01,-.01,.03,-.03,-.06)]))
