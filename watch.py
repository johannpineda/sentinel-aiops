import urllib.request, time
from sentinel import handle
import argparse
p=argparse.ArgumentParser(); p.add_argument('--execute',action='store_true'); p.add_argument('--ai',action='store_true'); a=p.parse_args()
while True:
    try:
        with urllib.request.urlopen('http://127.0.0.1:8000',timeout=3): pass
    except OSError:
        print(handle({'kind':'service_down','service':'sentinel-demo'},a.execute,a.ai),flush=True)
        time.sleep(60)
    time.sleep(10)
