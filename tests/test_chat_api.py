import requests


payload = {
    "messages": [
        {
            "role": "user",
            "content": (
                "Which campaign channel has the "
                "highest conversion rate?"
            )
        }
    ]
}


response = requests.post(
    "http://127.0.0.1:8000/chat",
    json=payload,
    timeout=120
)

print("Status Code:", response.status_code)

response.raise_for_status()

result = response.json()

print("\nAI RESPONSE")

print(result["answer"])

print("\nTOOLS USED")

print(result["tools_used"])