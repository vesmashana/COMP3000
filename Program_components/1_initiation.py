#Initialise target - provide URL and scope token
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from send_request import send_scope


def initiation():
    response = None
    while response is None or response.status_code != 200:
        url = input("Enter the target URL: ")
        response = send_scope(url)
        print(f"Scope set response: {response.status_code}, {response.text}")
    return url