import os
import httpx
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("DEMO_API_KEY")
if not api_key:
    raise SystemExit("DEMO_API_KEY .env mein nahi mili")

headers = {
    "Authorization": f"Bearer {api_key}",
    "User-Agent": "agentic-ai-60-days/0.1",
}

response = httpx.get(
    "https://jsonplaceholder.typicode.com/todos/1",
    headers=headers,
    timeout=10,
)
print("Status:", response.status_code)

print("Jo headers bheje gaye:")
for name, value in response.request.headers.items():
    if name.lower() == "authorization":
        value = value[:12] + "****"
    print(f"  {name}: {value}")