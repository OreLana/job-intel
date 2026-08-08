import requests

with open("data/ptw_posting.txt") as f:
    text = f.read()

r = requests.post("http://127.0.0.1:8000/job/analyze", json={"text": text})
print(r.status_code)
print(r.json())