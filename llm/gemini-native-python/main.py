"""Call Gemini natively through Lovely Router using the official google-genai SDK."""

import os
import sys
from google import genai
from google.genai import types

api_key = os.environ.get("LOVELY_API_KEY")
if not api_key:
    sys.exit("Set LOVELY_API_KEY first (create one at https://lovelyrouter.com/signup)")

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(base_url="https://lovelyrouter.com"),
)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain prompt caching in two concise sentences.",
)

print(response.text)
if response.usage_metadata:
    u = response.usage_metadata
    print(f"Tokens — input: {u.prompt_token_count}, output: {u.candidates_token_count}")
