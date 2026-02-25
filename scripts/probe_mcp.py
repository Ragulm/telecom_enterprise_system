import requests

hosts = [
    'http://127.0.0.1:9401',
    'http://127.0.0.1:9402',
    'http://127.0.0.1:9403',
]
paths = ['/', '/mcp', '/openai-mcp', '/stream', '/manifest', '/tools', '/.well-known/mcp']

for h in hosts:
    print('---', h)
    for p in paths:
        url = h + p
        try:
            r = requests.get(url, timeout=2)
            print(p, r.status_code)
            text = r.text.replace('\n',' ')[:400]
            if text:
                print('  ', text[:200])
        except Exception as e:
            print(p, 'ERR', e)
