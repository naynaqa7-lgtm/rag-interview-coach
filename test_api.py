#!/usr/bin/env python3
"""
Test OpenRouter API connection
"""

from openai import OpenAI
import os
from dotenv import load_dotenv

def test_api():
    load_dotenv()
    api_key = os.getenv('OPENROUTER_API_KEY')

    if not api_key:
        print("No API key found")
        return

    print("Testing OpenRouter API connection...")

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )

        response = client.chat.completions.create(
            model="anthropic/claude-3-haiku:beta",
            messages=[{"role": "user", "content": "Say 'Hello World' in exactly 2 words."}],
            max_tokens=10,
            temperature=0.1,
            timeout=10
        )

        print("API Response:", response.choices[0].message.content.strip())
        print("API test successful!")

    except Exception as e:
        print(f"API Error: {e}")

if __name__ == "__main__":
    test_api()