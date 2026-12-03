import flask 
app = flask.Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024


#host server
#startup and config

#endpoints - start with only POST

#decapsulate and parse for method, url, etc

#check if url in allow-list

#encapsulate

#send to target server and get response

#return response to client
