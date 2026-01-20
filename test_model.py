#!/usr/bin/env python3
"""
Test the OpenAI GPT OSS 120B free model
"""

from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')

client = OpenAI(api_key=api_key, base_url='https://openrouter.ai/api/v1')

try:
    response = client.chat.completions.create(
        model='openai/gpt-oss-120b:free',
        messages=[{'role': 'user', 'content': 'What is 2+2? Answer in one word.'}],
        max_tokens=10,
        temperature=0.1,
        timeout=15
    )
    result = response.choices[0].message.content.strip()
    print(f'✅ Model working! Response: "{result}"')
    print(f'Response length: {len(result)} characters')
except Exception as e:
    print(f'❌ Error: {str(e)[:150]}')