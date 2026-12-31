"""Compare rerun certificates (argv[1]) with stored ones in ../proof/certs, all fields except 'seconds'."""
import json,glob,os,sys
n=0
for f in sorted(glob.glob('../proof/certs/*.json')):
    a=json.load(open(f));b=json.load(open(os.path.join(sys.argv[1],os.path.basename(f))))
    d=[k for k in a.keys()|b.keys() if k!='seconds' and a.get(k)!=b.get(k)]
    n+=not d;print(os.path.basename(f),'sign',b.get('sign'),'differences:',d)
print(n,'identical')
