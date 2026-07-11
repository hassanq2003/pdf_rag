import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"


def ask_llm(context, question):

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    }

    prompt = f"""
Answer ONLY using the context below.

If the answer is not found, say:
"I couldn't find that information in the uploaded PDF."

Context:
{context}

Question:
{question}
"""

    data = {
        "model": "openai/gpt-4o",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 300
    }

    response = requests.post(URL, headers=headers, json=data)

    print("Status:", response.status_code)
    print("Response:", response.text)

    if response.status_code != 200:
        return f"OpenRouter Error:\n{response.text}"

    result = response.json()

    if "choices" not in result:
        return f"Unexpected response:\n{result}"

    return result["choices"][0]["message"]["content"]
    prompt = f"""
You are answering questions ONLY from the given context.

If the answer is not present, reply:

"I couldn't find that information in the uploaded PDF."

Context:

{context}

Question:

{question}
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "openai/gpt-4o",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(URL, headers=headers, json=data)

    return response.json()["choices"][0]["message"]["content"]