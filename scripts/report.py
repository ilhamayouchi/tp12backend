"""Générer le tableau et le rapport autonome à partir des 24 synthèses JMeter."""
from pathlib import Path
from statistics import mean
import csv, html, math, json, sys

root = Path(__file__).resolve().parents[1]
source = root / (sys.argv[1] if len(sys.argv)>1 else 'evidence')
out = root / 'rapport'
out.mkdir(exist_ok=True)
apis = {'spring':'Spring Boot','express':'Express.js','laravel':'Laravel'}
modes = {'GET':'Lecture', 'WRITE':'Écritures'}
loads = (10,50,100,200)
rows = {}
for f in source.glob('*/*/summary.csv'):
    with f.open() as fd:
        row = next(csv.DictReader(fd))
    rows[row['mode'],int(row['users']),row['api']] = row
keys = [(mode,n,api) for mode in modes for n in loads for api in apis]
if set(rows)!=set(keys):
    sys.exit('Mesures absentes : '+str(set(keys)-set(rows)))
with (out/'comparaison.csv').open('w',newline='',encoding='utf8') as fd:
    w = csv.DictWriter(fd,fieldnames=rows[keys[0]].keys())
    w.writeheader()
    w.writerows(rows[k] for k in keys)

def decision(r):
    avg = float(r['avg_ms'])
    rate = int(r['errors'])*100/int(r['requests'])
    if r['mode']=='GET' and int(r['users'])==10:
        ok = avg<200 and int(r['http_5xx'])==0
    elif r['mode']=='WRITE' and int(r['users'])==50:
        ok = avg<300 and rate<1
    elif r['mode']=='WRITE' and int(r['users'])==200:
        ok = avg<500 and rate<2
    else:
        return '—'
    return 'Oui' if ok else 'Non'

def fr(v):
    return str(v).replace('.',',')
total = sum(int(r['requests']) for r in rows.values())
errors = sum(int(r['errors']) for r in rows.values())
parts = ['''<!doctype html><html lang="fr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lab 12 · Performances des API produit</title>
<style>
*{box-sizing:border-box}body{font:16px/1.45 system-ui;margin:0;color:#172c42;background:#f4f7fa}
main{margin:auto;max-width:1310px;padding:32px 38px}
h1{font-size:36px;letter-spacing:-1.1px;margin:5px 0}h2{font-size:23px;margin:24px 0 6px}
p{margin:6px 0 15px}small{font-weight:700;color:#265e85;letter-spacing:2px}
nav{display:flex;gap:10px;margin:18px 0}button{cursor:pointer;background:#fff;color:#123b56;border:1px solid #aac1d2;padding:10px 20px;border-radius:5px;font-weight:700}button[aria-pressed=true]{background:#123b56;color:white}
.wrap{overflow:auto}table{width:100%;border-collapse:collapse;background:white;font-variant-numeric:tabular-nums;font-size:15px;white-space:nowrap}
th,td{padding:9px 12px;text-align:right}th{background:#143553;color:white;font-size:14px}td{border-bottom:1px solid #e3eaf1}
th:nth-child(2),td:nth-child(2){text-align:left}tr.group td{border-top:2px solid #c2d1df}
td.rate{min-width:147px;background:linear-gradient(to right,#ccece4 var(--w),transparent var(--w))}
.best{color:#005440;font-weight:750}.bad{color:#a73612;font-weight:bold}
footer{font-size:14px;color:#47607a;max-width:1120px;margin-top:15px}
@media print{nav{display:none}section[hidden]{display:block}section{break-before:page}section:first-of-type{break-before:auto}main{padding:0}th,td{padding:5px;font-size:11px}*{print-color-adjust:exact}}
</style><main><small>LAB 12 &nbsp; / &nbsp; JMETER 5.6.3 &nbsp; / &nbsp; MYSQL 8</small>
<h1>Comment évoluent les trois API sous charge ?</h1>''',
f'<p>24 scénarios · {total:,} requêtes · {errors:,} échecs · 0,5 CPU et 512 Mio par API</p>'.replace(',',' ').replace('0 5 CPU','0,5 CPU'),
'<nav><button id="read" onclick="show(0)">GET</button><button id="write" onclick="show(1)">POST / PUT / DELETE</button></nav>']
md = []
for mode,title in modes.items():
    text = 'GET renvoie toujours les trois produits initiaux.' if mode=='GET' else 'Chaque utilisateur crée un produit, le modifie et le supprime. Le débit compte les requêtes HTTP individuelles.'
    parts.append(f'<section id="{mode}"><h2>{title}</h2><p>{text}</p><div class="wrap"><table><thead><tr>')
    fields=['Utilisateurs','API','Moy. (ms)','P95 (ms)','Req/s','Erreurs (%)','CPU (%)','RAM (Mio)','Objectif atteint']
    parts.append(''.join('<th>'+h+'</th>' for h in fields)+'</tr></thead><tbody>')
    md += ['### '+title,'',text,'','| '+' | '.join(fields)+' |','|---:|---|---:|---:|---:|---:|---:|---:|---:|']
    peak=max(float(rows[mode,n,a]['rps']) for n in loads for a in apis)
    for n in loads:
        best=max(float(rows[mode,n,a]['rps']) for a in apis)
        for api,name in apis.items():
            r=rows[mode,n,api]
            values=[n,name,r['avg_ms'],r['p95_ms'],r['rps'],r['error_pct'],r['cpu_pct'],r['memory_mib'],decision(r)]
            md.append('| '+' | '.join(fr(v) if i!=1 else str(v) for i,v in enumerate(values))+' |')
            parts.append('<tr class="group">' if api=='spring' else '<tr>')
            for i,v in enumerate(values):
                attr=''
                if i==4:
                    cls='rate best' if float(v)==best else 'rate'
                    attr=f' class="{cls}" style="--w:{100*float(v)/peak:.2f}%"'
                if i==8 and v=='Non': attr=' class="bad"'
                parts.append('<td'+attr+'>'+html.escape(str(v) if i==1 else fr(v))+'</td>')
            parts.append('</tr>')
    md.append('')
    parts.append('</tbody></table></div></section>')
parts.append('''<footer>Le P95 est le temps en dessous duquel se situent au moins 95 % des requêtes. Les barres indiquent le débit dans chaque scénario. CPU et RAM représentent les moyennes du conteneur de l’API. Un tiret indique que le sujet ne fixe aucun seuil. Objectifs sur la moyenne et les erreurs : GET à 10 &lt; 200 ms sans 5xx, écritures à 50 &lt; 300 ms et &lt; 1 %, à 200 &lt; 500 ms et &lt; 2 %. Une seule exécution par configuration.</footer>
<script>
function show(i){
 ['GET','WRITE'].forEach((id,k)=>document.getElementById(id).hidden=i!==k);
 ['read','write'].forEach((id,k)=>document.getElementById(id).setAttribute('aria-pressed',i===k));
 location.hash=i?'write':'read';
}
show(location.hash==='#write'?1:0);
</script></main></html>''')
(out/'index.html').write_text('\n'.join(parts),encoding='utf8')
(out/'tableaux.md').write_text('\n'.join(md),encoding='utf8')
print(total,'requêtes,',errors,'échecs')
