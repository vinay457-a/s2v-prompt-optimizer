import os
import requests
import json

# Get OpenRouter API key from environment
api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise ValueError("❌ OPENROUTER_API_KEY not found in environment.")

# OpenRouter endpoint
url = "https://openrouter.ai/api/v1/chat/completions"

def send_prompt(prompt, model="openai/gpt-3.5-turbo"):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
        "HTTP-Referer": "https://openrouter.ai",
        "X-Title": "S2V Prompt Optimizer"
    }

    data = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are an autonomous vehicle assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.5,
        "max_tokens": 100
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"❌ Error: {e}"

if __name__ == "__main__":
    prompt = "There are 2 pedestrians and a stop sign. What should the vehicle do?"
    print("Response from OpenRouter:")
    print(send_prompt(prompt))
