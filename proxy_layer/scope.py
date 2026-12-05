import posixpath
from urllib.parse import urlparse

if __package__:
    from .config import SCOPE_HOSTS, SCOPE_PORTS, SCOPE_DENY_PATHS
    from .proxycodes import ProxyMessage, ProbeError
else:
    from config import SCOPE_HOSTS, SCOPE_PORTS, SCOPE_DENY_PATHS
    from proxycodes import ProxyMessage, ProbeError

DEFAULT_PORTS = {"http": 80, "https": 443}
#temp url for testing
path = None
#init path locally so that it doesn't have to be redone each call
#bear in mind - across different imported fn calls this variable will persist

def create_path_setting(url):
    global path
    parsed = urlparse(url)
    scope_path = parsed.path or "/"
    if not scope_path.endswith("/"):
        scope_path = posixpath.dirname(scope_path) or "/"
    path = scope_path.rstrip("/") + "/" if scope_path != "/" else "/"
    print(f"Setting path to {path}", flush=True)
    return path


def refuse(reason):
    raise ProbeError(ProxyMessage.REFUSED_SCOPE, reason)


def host_in_scope(host):
    print(f"host: {host}, scope_hosts: {SCOPE_HOSTS}")
    if host in SCOPE_HOSTS:
        return True
    for scope_host in SCOPE_HOSTS:
        if host.endswith("." + scope_host):
            return True
    return False


def check_scope(url, enforce_path=True):
    try:
        #1. Parse - break into scheme, hostname,port,path,etc
        parsed = urlparse(url)

        #2. CHeck scheme is http/https
        if parsed.scheme not in ("http", "https"):
            refuse(f"scheme '{parsed.scheme}' is not allowed")

        #3. Have to check hostname is not empty
        host = parsed.hostname
        if not host:
            refuse("hostname is empty")

        #4. Check hostname is in scope hosts
        #prevent the website from touching anything that isnt in the 
        #test websites list so wavsep, juice shop, etc
        if not host_in_scope(host.lower()):
            refuse(f"host '{host}' is not in the allow-list")
        #5. Allowlist prefix - check request is stayign within the subtree
        #prevent crawler from navigating backward by scoping to
        #the specific 'exercise'
        #path is the urlparse deriv which will scope us into
        #the specific exercise
        if enforce_path:
            if path is None:
                refuse("path scope has not been initialized")
            if not parsed.path.startswith(path):
                refuse(f"path '{parsed.path}' is not in the allow-list")

        #6. Check if port is in scope ports or default
        port = parsed.port or DEFAULT_PORTS[parsed.scheme]
        if port not in SCOPE_PORTS:
            refuse(f"port '{port}' is not in the allow-list")

        #7. Check path is not in the deny list (e.g. login to webgoat)
        if parsed.path in SCOPE_DENY_PATHS:
            refuse(f"path '{parsed.path}' is in the deny-list")

        return

    except ProbeError:
        raise 
    except Exception:
        refuse("could not verify the URL against scope")