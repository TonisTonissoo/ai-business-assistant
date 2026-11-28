import requests

url = "http://localhost:11434/api/generate"

payload = {"model": "gemma3:1b", "prompt": "Describe the weather today."}
payload["stream"] = False

resp = requests.post(url, json=payload)

print(resp.json()["response"])
