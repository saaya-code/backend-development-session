# client.py
import requests

servers = {
    "python": "http://127.0.0.1:8000",
    "js": "http://127.0.0.1:3000"
}

for name, base_url in servers.items():
    print(f"\n--- Talking to {name} server ---")

    # GET
    r = requests.get(f"{base_url}/data")
    print("GET response:", r.json())

    # POST
    payload = {"from": "python-client", "to": name}
    r = requests.post(f"{base_url}/data", json=payload)
    print("POST response:", r.json())
