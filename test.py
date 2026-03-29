import requests
import json

url = "http://127.0.0.1:5000/"

dataset = [
    {"age": 22, "income": 25000, "gender": "male"},
    {"age": 25, "income": 30000, "gender": "female"}
]

payload = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tasks/send",
    "params": {
        "message": {
            "role": "user",
            "parts": [
                {
                    "type": "text",
                    "text": f"Analyze this dataset:\n\n{json.dumps(dataset)}"
                }
            ]
        }
    }
}

response = requests.post(url, json=payload)
print(response.json())