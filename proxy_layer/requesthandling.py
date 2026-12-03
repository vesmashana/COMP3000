import flask

def parse_request(body):
    #skeleton - validate input
    url = body.get("url")
    allowed = check_allowlist(url)
    return allowed

def check_allowlist(url):
    allowed = True
    return allowed