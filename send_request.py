import requests
#helpers for POST'ing to the proxy
def build_payload(method,url,headers=None,body=None):
    payload = {
        "method": method,
        "url": url,
        "headers": headers,
        "body": body
    }
    return payload

def send_probe(payload):
    send_request = requests.request(
        method="POST",
        url="http://127.0.0.1:9000/v1/probe",
        json=payload
    )
    return send_request

def send_scope(url):
    response = requests.post(
        url="http://127.0.0.1:9000/v1/scope",
        json={"url": url},
        timeout=30,
    )
    return response