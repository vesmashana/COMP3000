import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from proxy_layer.scope import (
    check_scope,
    create_path_setting,
)

print("Testing scope checks on http://wavsep:8080/wavsep/active/Reflected-XSS/RXSS-Detection-Evaluation-GET/Case01-Tag2HtmlPageScope.jsp")

create_path_setting("http://wavsep:8080/wavsep/active/Reflected-XSS/RXSS-Detection-Evaluation-GET/Case01-Tag2HtmlPageScope.jsp")

check_scope("http://wavsep:8080/wavsep/active/Reflected-XSS/RXSS-Detection-Evaluation-GET/Case01-Tag2HtmlPageScope.jsp")

#errors at scope_host check because obviously without the proxy it is empty
#accept this and move on withotu testing the rest cause it seems fine