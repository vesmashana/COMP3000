import requests

def send_request(body):
    #send request to url
    response = requests.request(
        method= body.get("method"),
        url= body.get("url"),
        headers=body.get("headers", {}),
        data = body.get("body", None),
        timeout=10
    )
    return response

def send_response(response):
    pass
