import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from send_request import build_payload, send_probe, send_scope
method = "GET"
body = None
url = "http://wavsep:8080/wavsep/active/Reflected-XSS/RXSS-Detection-Evaluation-GET/"

#set scope for proxy
response = send_scope(url)
print(f"Scope set response: {response.status_code}, {response.text}")

#send request to proxy with same url
payload = build_payload(method, url, body=body)
response = send_probe(payload)
print(f"Status: {response.status_code}")
print(f"Headers: {response.headers}")
#print("Response body:")
#print(response.text)

#send request to url out of allowed hosts
out_of_scope_url = "http://example.com"
payload = build_payload(method, out_of_scope_url, body=body)
response = send_probe(payload)
print(f"Status: {response.status_code}")
print(f"Headers: {response.headers}")
#print("Response body:")
print(response.text)

#send request to url out of path scope
out_of_scope_url = "http://wavsep:8080/wavsep/active/Reflected-XSS/"
payload = build_payload(method, out_of_scope_url, body=body)
response = send_probe(payload)
print(f"Status: {response.status_code}")
print(f"Headers: {response.headers}")
#print("Response body:")
print(response.text)