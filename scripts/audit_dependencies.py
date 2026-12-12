"""Query public advisories using only package names and pinned versions."""
from pathlib import Path
import json, urllib.request, sys
root=Path(__file__).resolve().parents[1]
queries=[]
for line in (root/'requirements.txt').read_text().splitlines():
    if '==' in line:
        name,version=line.split('==',1)
        queries.append({'package':{'name':name.lower(),'ecosystem':'PyPI'},'version':version})
request=urllib.request.Request('https://api.osv.dev/v1/querybatch',data=json.dumps({'queries':queries}).encode(),headers={'Content-Type':'application/json'})
with urllib.request.urlopen(request,timeout=30) as response: results=json.load(response)['results']
rows=[{'package':q['package']['name'],'version':q['version'],'advisories':[x['id'] for x in hit.get('vulns',[])]} for q,hit in zip(queries,results)]
(root/'.local').mkdir(exist_ok=True)
(root/'.local/dependency-audit.json').write_text(json.dumps(rows,indent=2))
print(json.dumps(rows))
if any(row['advisories'] for row in rows):sys.exit(1)
