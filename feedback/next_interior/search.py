import urllib.request,urllib.parse,json,re,sys,time
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'literature-search/1.0'}),timeout=40).read().decode('utf8','ignore')
    except Exception as e: return 'ERR '+str(e)
Q=['abs:"critical collapse" AND abs:"codimension"','abs:"threshold" AND abs:"black hole formation" AND abs:"codimension"','abs:"Choptuik" AND abs:"stability"','abs:"discretely self-similar" AND abs:"stability"','abs:"naked singularity" AND abs:"codimension"','abs:"without symmetry" AND abs:"trapped surface" AND abs:"threshold"','abs:"critical collapse" AND abs:"unstable manifold"','abs:"center-stable manifold" AND abs:"Einstein"','abs:"universality" AND abs:"critical collapse" AND abs:"proof"','abs:"quasinormal" AND abs:"Choptuik"','abs:"nonspherical" AND abs:"critical collapse"','abs:"threshold" AND abs:"blowup" AND abs:"self-similar" AND abs:"codimension one" AND abs:"wave"']
for q in Q:
    x=get('https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,sortBy='submittedDate',sortOrder='descending',max_results=12)))
    print('\n## arXiv',q, x[:80] if x.startswith('ERR') else '')
    for e in x.split('<entry>')[1:]:
        print(re.search('abs/([^<]+)',e)[1],re.search('<published>(.{10})',e)[1],' '.join(re.search('<title>(.*?)</title>',e,re.S)[1].split()))
    time.sleep(3)
for q in ['Choptuik','"critical collapse" stability','"weak cosmic censorship" threshold','Choptuik nonspherical perturbations','"critical collapse" "without symmetry"','Reiterer Trubowitz Choptuik']:
    x=get('https://zenodo.org/api/records?'+urllib.parse.urlencode(dict(q=q,sort='mostrecent',size=20))); print('\n## Zenodo',q,x[:80] if x.startswith('ERR') else '')
    try:
        for h in json.loads(x)['hits']['hits']: print(h['id'],h['metadata'].get('publication_date'),h['metadata']['title'][:130])
    except Exception as e: print(e)
