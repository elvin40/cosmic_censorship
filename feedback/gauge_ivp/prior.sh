ins(){ curl -s -G "https://inspirehep.net/api/literature" --data-urlencode "q=$1" --data-urlencode "size=60" --data-urlencode "fields=titles,arxiv_eprints" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)['hits']; print('total',d['total'])
for h in d['hits']:
  m=h['metadata']; print('  ',(m.get('arxiv_eprints') or [{'value':'-'}])[0]['value'],m['titles'][0]['title'][:130])"; }
for a in 2606.28253 2606.28008 2609.40068; do echo "== INSPIRE refersto $a"; ins "refersto:recid:$(curl -s "https://inspirehep.net/api/arxiv/$a?fields=control_number"|python3 -I -c 'import json,sys;print(json.load(sys.stdin)["metadata"]["control_number"])')"; done
for a in 2104.08222 2104.11857; do echo "== INSPIRE refersto $a, 2026, scalar/collapse/matter"; ins "refersto:recid:$(curl -s "https://inspirehep.net/api/arxiv/$a?fields=control_number"|python3 -I -c 'import json,sys;print(json.load(sys.stdin)["metadata"]["control_number"])') and (t scalar or t collapse or t matter or t formation or t censorship) and date > 2024"; done
echo "== INSPIRE full text"; ins 'fulltext "neighborhood" and fulltext "spherically symmetric collapse" and fulltext "nonlinear stability of Kerr" and date > 2025'
for q in "stability spherically symmetric collapse without symmetry Kerr scalar field" "weak cosmic censorship Einstein scalar field open set" "hyperboloidal initial value problem generalized harmonic gauge Einstein"; do echo "== Zenodo $q"; curl -s -G "https://zenodo.org/api/records" --data-urlencode "q=$q" --data-urlencode "size=8" --data-urlencode "sort=bestmatch" | python3 -I -c "
import json,sys
for h in json.load(sys.stdin)['hits']['hits']: print('  ',h['metadata']['publication_date'],h['metadata']['title'][:140])"; 
echo "== GitHub $q"; curl -s -G "https://api.github.com/search/repositories" --data-urlencode "q=$(echo $q|cut -d' ' -f1-4)" | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print('  total',d.get('total_count'))
for h in d.get('items',[])[:8]: print('  ',h['full_name'],h['description'])"; done
for q in 'all:"Einstein-scalar field" AND all:Kerr AND all:"without symmetry"' 'abs:"cosmic censorship" AND abs:"scalar field" AND abs:"outside of spherical symmetry"' 'abs:collapse AND abs:"nonspherical" AND abs:"nonlinear stability"' 'abs:hyperboloidal AND abs:Einstein AND abs:"well-posedness"'; do echo "== arXiv $q"; curl -sL -G "https://export.arxiv.org/api/query" --data-urlencode "search_query=$q" --data-urlencode "sortBy=submittedDate" --data-urlencode "max_results=12" | python3 -I -c "
import sys,re
t=sys.stdin.read()
for e in t.split('<entry>')[1:]: print('  ',re.search('<id>.*?abs/(.*?)</id>',e)[1],re.sub(r'\s+',' ',re.search('<title>(.*?)</title>',e,re.S)[1])[:130])"; sleep 3; done
