import os

def _split(name):
    #read os.environ.get(name)
    #splits on comma
    #drops whitesapce
    #drops empty pieces 
    #returns the list
    raw = os.environ.get(name, "")
    return [item.strip() for item in raw.split(",") if item.strip()]

SCOPE_HOSTS = [h.lower() for h in _split("SCOPE_HOSTS")]
SCOPE_PORTS = [int(p) for p in _split("SCOPE_PORTS")]
SCOPE_DENY_PATHS = _split("SCOPE_DENY_PATHS")

print("SCOPE_HOSTS:", SCOPE_HOSTS, flush=True)
print("SCOPE_PORTS:", SCOPE_PORTS, flush=True)
print("SCOPE_DENY_PATHS:", SCOPE_DENY_PATHS, flush=True)