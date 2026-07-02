import urllib.request
try:
    url = "http://localhost:8000/assets/images/svgs/primary-leaf.svg?v=3"
    req = urllib.request.urlopen(url)
    print("SUCCESS", req.getcode())
except Exception as e:
    print("FAILED", str(e))
