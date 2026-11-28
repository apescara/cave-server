#!/usr/bin/env python3
"""Create the dedicated LiveSync database/user; run inside LXC 104."""
import base64
import json
from pathlib import Path
import urllib.error
import urllib.request

HERE = Path(__file__).resolve().parent

def env_file(name):
    return dict(line.split('=', 1) for line in (HERE / name).read_text().splitlines()
                if line and not line.startswith('#'))

admin = env_file('.env')
client = env_file('.env.client')
auth = base64.b64encode(f"{admin['COUCHDB_USER']}:{admin['COUCHDB_PASSWORD']}".encode()).decode()

def request(method, path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request('http://192.168.100.92:5984/' + path, data=data,
                                 headers={'Authorization': 'Basic ' + auth,
                                          'Content-Type': 'application/json'}, method=method)
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.load(response)

for db in ('_users', '_replicator', '_global_changes', client['DATABASE']):
    try:
        request('PUT', db)
    except urllib.error.HTTPError as error:
        if error.code != 412:
            raise
user = client['USERNAME']
path = '_users/org.couchdb.user:' + user
body = {'_id': 'org.couchdb.user:' + user, 'name': user, 'password': client['PASSWORD'],
        'roles': [], 'type': 'user'}
try:
    body['_rev'] = request('GET', path)['_rev']
except urllib.error.HTTPError as error:
    if error.code != 404:
        raise
request('PUT', path, body)
request('PUT', client['DATABASE'] + '/_security',
        {'admins': {'names': [user], 'roles': []}, 'members': {'names': [user], 'roles': []}})
print('LiveSync database and dedicated vault user are ready.')
