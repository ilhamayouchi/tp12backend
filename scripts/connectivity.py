from pathlib import Path
from html import escape
import re
root=Path(__file__).resolve().parents[1]
evidence=root/'evidence/postman'
out=root/'rapport'
out.mkdir(exist_ok=True)
raw=(evidence/'postman.txt').read_text(encoding='utf8')
data=re.findall(r'↳ (.+)\n  (GET|POST|PUT|DELETE) http://127.0.0.1:(\d+)(/\S+) \[(\d{3}) .+?, (\d+)ms\]',raw)
assert len(data)==18
assert re.search('assertions.*30.*0',raw)
html="""<!doctype html><html lang="fr"><meta charset="utf-8"><title>Lab 12 · Postman</title>
<style>body{font:18px system-ui;background:#f4f7fa;color:#173553;margin:60px auto;max-width:1180px}
h1{font-size:38px;letter-spacing:-1px}small{font-weight:bold;color:#216791;letter-spacing:2px}
table{width:100%;background:white;border-collapse:collapse}th,td{text-align:left;padding:19px;border-bottom:1px solid #d7e0ea}
th{background:#173553;color:white}b{color:#006b56}code{font-size:16px}pre{font:14px/1.6 Consolas,monospace;background:#112e46;color:white;padding:20px;overflow:auto}</style>
<small>LAB 12 &nbsp; / &nbsp; POSTMAN ET NEWMAN &nbsp; / &nbsp; GITHUB ACTIONS</small>
<h1>Le cycle de création et de suppression est validé</h1>
<p>18 requêtes · 30 assertions réussies · Les réponses 404 confirment que la suppression a pris effet.</p>
<table><tr><th>Étape</th><th>Requête</th><th>Spring Boot</th><th>Express.js</th><th>Laravel</th></tr>"""
for i in range(6):
    name,method,port,path,_,_=data[i]
    html+='<tr><td>'+escape(name)+'</td><td><code>'+method+' '+path.replace('/4','/{id}')+'</code></td>'
    for j in (i,i+6,i+12):
        _,_,_,_,status,ms=data[j]
        html+=f'<td><b>{status}</b> · {ms} ms</td>'
    html+='</tr>'
html+='</table><h2>Services Docker Compose</h2><pre>'+escape((evidence/'services.txt').read_text())+'</pre></html>'
(out/'connectivite.html').write_text(html,encoding='utf8')
