"""Vérifier la base et un cycle complet avant chaque mesure."""
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

url, initial = sys.argv[1:]
data = json.loads(Path(initial).read_text())
assert sorted((p['id'], p['name'], p['price']) for p in data) == [
    (1,'Produit A',10.99), (2,'Produit B',15.49), (3,'Produit C',7.25)]

def call(method, suffix, status, price=None):
    payload = json.dumps({'name':'test','price':price}).encode() if price is not None else None
    req = Request(url+suffix, data=payload, method=method, headers={'Content-Type':'application/json','Accept':'application/json'})
    try:
        response = urlopen(req, timeout=15)
    except HTTPError as error:
        response = error
    with response:
        assert response.status == status, (method, response.status, response.read()[:300])
        if status in (200,201):
            return json.load(response)

suffix = '/'+str(call('POST','',201,12.34)['id'])
assert call('PUT', suffix, 200, 20)['price'] == 20
assert call('GET', suffix, 200)['price'] == 20
call('DELETE', suffix, 204)
call('GET', suffix, 404)
print('Catalogue et cycle complet vérifiés')
