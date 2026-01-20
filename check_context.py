#!/usr/bin/env python3
"""
Check context length
"""

from src.interview_assistant.assistant import InterviewAssistant
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')
assistant = InterviewAssistant(api_key)
assistant.initialize_knowledge_base(['data/sample_interview_guide.txt'])

question = 'Tell me about yourself'
retrieval_result = assistant.retriever.retrieve(question)
print(f'Context length: {len(retrieval_result["context"])} characters')
print(f'Context preview: {retrieval_result["context"][:500]}...')

# Test the prompt building
prompt = assistant.generator._build_prompt(question, retrieval_result['context'], None)
print(f'Prompt length: {len(prompt)} characters')
print(f'Prompt preview: {prompt[:300]}...')