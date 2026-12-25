"""Détecter les erreurs en cascade après un POST sans identifiant."""
import csv, gzip, sys
from pathlib import Path
from collections import Counter

root=Path(__file__).resolve().parents[1]
source=root/(sys.argv[1] if len(sys.argv)>1 else 'evidence')
out=root/'rapport'
out.mkdir(exist_ok=True)
with (out/'cycles.csv').open('w',newline='') as dest:
    writer=csv.writer(dest)
    writer.writerow(['service_load','posts','failed_posts','closed_cycles','successful_cycles',
                     'fallback_requests','fallback_404','other_404','network_errors'])
    for f in sorted(source.glob('*/WRITE/results.jtl.gz')):
        state={}
        c=Counter()
        with gzip.open(f,'rt',encoding='utf8') as stream:
            for row in csv.DictReader(stream):
                key=row['threadName']
                method=row['label']
                ok=row['success']=='true'
                code=row['responseCode']
                c['network']+=code.startswith('Non HTTP')
                if method=='POST':
                    state[key]=[ok]
                    c['posts']+=1
                    c['failed']+=not ok
                    continue
                steps=state[key]
                if row['URL'].endswith('/0') and not steps[0]:
                    c['fallback']+=1
                    c['fallback404']+=code=='404'
                elif code=='404':
                    c['other404']+=1
                steps.append(ok)
                if method=='DELETE':
                    assert len(steps)==3
                    c['closed']+=1
                    c['passed']+=all(steps)
                    del state[key]
        writer.writerow([f.parents[1].name]+[c[k] for k in ['posts','failed','closed','passed','fallback','fallback404','other404','network']])
