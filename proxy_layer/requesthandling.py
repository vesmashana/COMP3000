import flask
import posixpath
from urllib.parse import urlparse
from config import SCOPE_HOSTS, SCOPE_PORTS, SCOPE_DENY_PATHS
from proxycodes import ProxyMessage, HTTP_STATUS, ProbeError
from scope import check_scope, create_path_setting
DEFAULT_PORTS = {"http": 80, "https": 443}

def parse_request(body):
    url = body.get("url")
    return url

def check_allowlist(url):
    allowed = True
    return allowed