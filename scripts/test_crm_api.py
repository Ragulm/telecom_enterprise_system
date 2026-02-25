import requests
try:
    r = requests.post('http://127.0.0.1:9001/validate_customer', params={'mobile':'1234567890'}, timeout=5)
    print('status', r.status_code)
    print('headers', r.headers)
    print('text_len', len(r.text))
    print('text:', r.text)
except Exception as e:
    print('ERROR', type(e), e)
