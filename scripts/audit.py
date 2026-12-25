"""Contrôler les synthèses à partir des JTL comprimés, sans serveur ni dépendance."""
import csv, gzip, json, math, sys
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parents[1]/(sys.argv[1] if len(sys.argv)>1 else 'evidence')
files=sorted(base.glob('*/*/summary.csv'))
for f in files:
    with f.open() as s:
        row=next(csv.DictReader(s))
    folder=f.parent
    assert (folder.parent/'limits.txt').read_text().strip()=='500000000 536870912'
    products=json.loads((folder/'initial.json').read_text())
    assert sorted((p['id'],p['name'],p['price']) for p in products)==[(1,'Produit A',10.99),(2,'Produit B',15.49),(3,'Produit C',7.25)]
    buckets=Counter()
    errors=server=0
    with gzip.open(folder/'results.jtl.gz','rt',encoding='utf8') as stream:
        for sample in csv.DictReader(stream):
            buckets[int(sample['elapsed'])]+=1
            errors+=sample['success']!='true'
            server+=sample['responseCode'].startswith('5')
    n=sum(buckets.values())
    assert n==int(row['requests']) and errors==int(row['errors']) and server==int(row['http_5xx']),f
    assert abs(sum(ms*count for ms,count in buckets.items())/n-float(row['avg_ms']))<0.0051,f
    k=math.ceil(n*.95)
    for ms in sorted(buckets):
        k-=buckets[ms]
        if k<=0: break
    assert ms==int(row['p95_ms']),f
    print(folder.parent.name,folder.name,n,'OK')
if len(files)!=24: sys.exit(f'{len(files)}/24 scénarios disponibles')
print('24/24 mesures vérifiées')
