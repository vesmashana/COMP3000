from enum import Enum
class ProxyMessage(str, Enum):
    OK = "Ok"
    REFUSED_SCOPE = "refused_scope"
    REFUSED_METHOD = "refused_method"
    TIMEOUT = "timeout"
    NETWORK_ERROR = "network_error"
    INVALID_REQUEST = "invalid_request"
    UNAUTHORIZED = "unauthorized"
    PROXY_ERROR = "proxy_error"

HTTP_STATUS = {
    ProxyMessage.OK: 200,
    ProxyMessage.REFUSED_SCOPE: 403,
    ProxyMessage.REFUSED_METHOD: 405,
    ProxyMessage.TIMEOUT: 408,
    ProxyMessage.NETWORK_ERROR: 502,
    ProxyMessage.INVALID_REQUEST: 400,
    ProxyMessage.UNAUTHORIZED: 401,
    ProxyMessage.PROXY_ERROR: 500
}

class ProbeError(Exception):
    def __init__(self, ProxyMessage, reason):
        super().__init__(reason)
        self.proxy_message = ProxyMessage
        self.reason = reason