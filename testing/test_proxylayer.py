import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from send_request import build_payload, send_probe
method = "GET"
body = None
url = "http://wavsep:8080/wavsep/"

payload = build_payload(method, url, body=body)
response = send_probe(payload)
print(response.text)