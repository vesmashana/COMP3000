#create flask app
import flask 
from proxycodes import HTTP_STATUS, ProbeError, ProxyMessage
from requesthandling import parse_request
from websitehandling import send_request
from scope import check_scope, create_path_setting
app = flask.Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

#Get scope
@app.post("/v1/scope")
def scope():
    print("Received scope request")
    #get URL from request
    body = flask.request.get_json()
    #parse
    url = parse_request(body)
    #check if in list of allowed hosts
    print(f"Checking scope for URL: {url}")
    check_scope(url, enforce_path=False)
    #save path name to prevent crawler/probes from navigating to other exercises
    create_path_setting(url)
    return flask.jsonify({"outcome": "OK"}), HTTP_STATUS[ProxyMessage.OK]

#Probe endpoint
@app.post("/v1/probe")
def probe():
    #get the request data
    body = flask.request.get_json()

    #parse for fields & validate inputs
    url = parse_request(body)

    check_scope(url)

    #send request
    response = send_request(body)


    #encapsulate and send
    return flask.Response(
        response.content,
        status=response.status_code,
        content_type=response.headers.get("Content-Type")
    )

@app.errorhandler(ProbeError)
def handle_probe_error(e):
    return flask.jsonify(
        {"outcome": e.proxy_message.value, "reason": e.reason}
    ), HTTP_STATUS[e.proxy_message]