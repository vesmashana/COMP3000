#Crawler
#THIS IS THE ZAP crawler 
import os, time, uuid
import requests
import posixpath, re 
from urllib.parse import urlparse
import time
ZAP_URL = "http://127.0.0.1:8081"
ZAP_KEY = os.environ["ZAP_API_KEY"]
name = ""

def zap_get(path, **params):
    #helper that talks to zap
    #builds url, adds key to params, sends request,
    #returns response
    url = ZAP_URL + path
    query = {"apikey": ZAP_KEY, **params}
    response = requests.get(url, params=query, timeout=30)
    response.raise_for_status()

    data = response.json()
    if "code" in data:
        raise RuntimeError(f"ZAP error {data['code']}: {data.get('message')}")
    return data

def scoping(url):
    #processes the url to be able to do the rule for not nav-backwards
    parsed = urlparse(url)
    path = parsed.path or "/"

    if not path.endswith("/"):
        path = posixpath.dirname(path)

    folder = path.rstrip("/") + "/"
    prefix = f"{parsed.scheme}://{parsed.netloc}{folder}"

    return re.escape(prefix) + ".*"



def create_context(url):
    #scopes it to not nav-backwards into other exercises
    name = "crawl-" + str(int(time.time()))
    zap_get("/JSON/context/action/newContext/", contextName=name)
    zap_get(
        "/JSON/context/action/includeInContext/",
        contextName=name,
        regex=scoping(url),
    )
    return name

def run_spider(url, context_name):
    #starts crawl and waits for it to finish

    #use zap_get helper to make the request
    reply = zap_get(
        "/JSON/spider/action/scan/",
        url=url,
        contextName=context_name,
        maxChildren=200,
        subtreeOnly="true",
    )
    scan_id = reply["scan"]

    #every 2 seconds, check whether it's done
    for attempt in range(60):
        status = zap_get("/JSON/spider/view/status/", scanId=scan_id)
        if int(status["status"]) >= 100:
            return scan_id
        time.sleep(5)

    raise RuntimeError("spider did not finish before the timeout")

def get_results(scan_id):
    #returns full list of URL's
    reply = zap_get("/JSON/spider/view/results/", scanId=scan_id)
    return reply["results"]

def get_full_results(scan_id):
    #returns the whole results
    return zap_get("/JSON/spider/view/fullResults/", scanId=scan_id)

def initial_crawl(url):
    #'main'
    name = create_context(url)
    scan_id = run_spider(url, name)

    #results_urls_only = get_results(scan_id)
    full_results = get_full_results(scan_id)
    #print("Url-only results: \n")
    #print(results_urls_only)
    print("Full results: \n")
    print(full_results)

    return full_results

def success_crawl(url):
    scan_id = run_spider(url, "crawl")
    
    results_urls_only = get_results(scan_id)
    full_results = get_full_results(scan_id)

    return #add param when choose whether want full or url-only