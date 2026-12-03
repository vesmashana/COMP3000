#create flask app
import flask 
from requesthandling import parse_request
from websitehandling import send_request
app = flask.Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

#POST endpoint
@app.post("/v1/probe")
def probe():
    #get the request data
    body = flask.request.get_json()

    #parse for fields & validate inputs
    allowed = parse_request(body)

    if not allowed:
        return flask.jsonify({"error": "URL not allowed"}), 403

    #send request
    response = send_request(body)

    #format response

    #encapsulate and send
    return flask.Response(response.content, status=response.status_code,
                      content_type=response.headers.get("Content-Type"))
