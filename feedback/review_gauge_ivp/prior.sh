ins(){ curl -s -G "https://inspirehep.net/api/literature" --data-urlencode "q=$1" --data-urlencode "size=${2:-60}" --data-urlencode "sort=mostrecent" --data-urlencode "fields=titles,arxiv_eprints" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)['hits']; print('total',d['total'])
for h in d['hits']:
  m=h['metadata']; print('  ',(m.get('arxiv_eprints') or [{'value':'-'}])[0]['value'],m['titles'][0]['title'][:140])"; sleep 1; }
rec(){ curl -s "https://inspirehep.net/api/arxiv/$1?fields=control_number"|python3 -I -c 'import json,sys;print(json.load(sys.stdin).get("metadata",{}).get("control_number","NONE"))'; }
for a in 2606.28253 2606.28008 2606.27658; do echo "== refersto $a"; ins "refersto:recid:$(rec $a)" 80; done
for a in 2104.08222 2104.11857 gr-qc/0309115 1402.2984 2404.02220 2302.08916 2211.15742 2212.14093; do echo "== refersto $a, filtered"; ins "refersto:recid:$(rec $a) and (t scalar or t collapse or t spherical or t spherically or t censorship or t dispersive or t perturbations or t formation) and date > 2020" 60; done
for q in 'fulltext "outside spherical symmetry" and fulltext "stability of Kerr" and fulltext "scalar field" and fulltext "collapse" and date > 2024' 'fulltext "nonlinear stability of collapse" and date > 2020' 't "black hole formation" and t stability and date > 2023' 'a Hintz and date > 2025' 'a Luk, Jonathan and date > 2025' 'a Kehle and date > 2024' 'a Dafermos and date > 2024' 'a Szeftel and date > 2025' 'a Unger, Ryan and date > 2024' 'a Kilgore and date > 2021' 'a "An, Xinliang" and date > 2024'; do echo "== INSPIRE $q"; ins "$q" 25; done
for q in 'abs:"Einstein-scalar" AND abs:Kerr AND abs:stability' 'abs:"spherically symmetric" AND abs:"scalar field" AND abs:"without symmetry" AND abs:Einstein' 'abs:"nonlinear stability" AND abs:"scalar field" AND abs:Schwarzschild' 'abs:"gravitational collapse" AND abs:"nonlinear stability"' 'abs:"weak cosmic censorship" AND abs:"open set"' 'abs:"black hole formation" AND abs:"outside spherical symmetry"' 'abs:"large data" AND abs:"Einstein-scalar field" AND abs:stability'; do echo "== arXiv $q"; curl -sL -G "https://export.arxiv.org/api/query" --data-urlencode "search_query=$q" --data-urlencode "sortBy=submittedDate" --data-urlencode "max_results=15" | python3 -I -c "
import sys,re
t=sys.stdin.read()
for e in t.split('<entry>')[1:]: print('  ',re.search('<id>.*?abs/(.*?)</id>',e)[1],re.sub(r'\s+',' ',re.search('<title>(.*?)</title>',e,re.S)[1])[:140])"; sleep 4; done
for q in "nonlinear stability gravitational collapse scalar field Kerr" "weak cosmic censorship theorem proof scalar field nonspherical" "stability of black hole formation without symmetry"; do echo "== Zenodo $q"; curl -s -G "https://zenodo.org/api/records" --data-urlencode "q=$q" --data-urlencode "size=10" --data-urlencode "sort=bestmatch" | python3 -I -c "
import json,sys
for h in json.load(sys.stdin)['hits']['hits']: print('  ',h['metadata']['publication_date'],h['metadata']['title'][:140])"; done
for q in "cosmic censorship" "kerr stability" "scalar collapse stability proof"; do echo "== GitHub $q"; curl -s -G "https://api.github.com/search/repositories" --data-urlencode "q=$q" --data-urlencode "sort=updated" | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print('  total',d.get('total_count'))
for h in d.get('items',[])[:12]: print('  ',h['full_name'],(h['description'] or '')[:120])"; done
