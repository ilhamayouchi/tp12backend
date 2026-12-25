"""Réduire les JTL et les échantillons Docker à une ligne CSV par scénario."""
import csv
import math
import re
import statistics as st
import sys
from collections import Counter
from pathlib import Path

folder, api, users, mode, ramp, duration = sys.argv[1:]
root = Path(folder)
times, codes, labels = [], Counter(), Counter()
errors = 0
start, end = math.inf, 0
with (root/'results.jtl').open(encoding='utf8') as f:
    for row in csv.DictReader(f):
        t, ms = int(row['timeStamp']), int(row['elapsed'])
        times.append(ms)
        start, end = min(start,t), max(end,t+ms)
        codes[row['responseCode']] += 1
        labels[row['label']] += 1
        errors += row['success'] != 'true'
assert set(labels) == ({'GET'} if mode=='GET' else {'POST','PUT','DELETE'}), labels
times.sort()
n = len(times)
seconds = (end-start)/1000
assert seconds >= int(duration)*.9, seconds
with (root/'stats.csv').open() as f:
    stats = [r for r in csv.DictReader(f,delimiter=';') if r['container']==api+'_app' and start <= int(r['epoch'])*1000 <= end]
assert stats, 'Mesures Docker manquantes'
cpu = [float(r['cpu'].rstrip('%')) for r in stats]
def mib(value):
    number, unit = re.fullmatch(r'([\d.]+)(\w+)',value.split('/')[0].strip()).groups()
    return float(number)*{'B':1/1048576,'KiB':1/1024,'MiB':1,'GiB':1024}[unit]
mem = [mib(r['memory']) for r in stats]
result = dict(api=api,users=users,mode=mode,ramp_s=ramp,duration_s=duration,observed_s=round(seconds,2),
              requests=n,avg_ms=round(st.mean(times),2),p95_ms=times[math.ceil(.95*n)-1],
              rps=round(n/seconds,2),errors=errors,error_pct=round(100*errors/n,4),
              http_5xx=sum(v for k,v in codes.items() if k.startswith('5')),
              cpu_pct=round(st.mean(cpu),2),memory_mib=round(st.mean(mem),2),
              peak_mib=round(max(mem),2),samples=len(stats),codes=str(dict(codes)),methods=str(dict(labels)))
print(result)
with (root/'summary.csv').open('w',newline='') as f:
    writer = csv.DictWriter(f,fieldnames=result)
    writer.writeheader()
    writer.writerow(result)
