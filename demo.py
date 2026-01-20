#!/usr/bin/env python3
"""
Quick demo of the interview coach answering the user's question
"""

from src.interview_assistant.assistant import InterviewAssistant
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')

if not api_key:
    print('❌ API key not found')
    exit(1)

assistant = InterviewAssistant(api_key)
success = assistant.initialize_knowledge_base()
if not success:
    print('❌ Failed to initialize knowledge base')
    exit(1)

print('🤖 RAG Interview Coach is ready!')
print(f'Vector store has {len(assistant.vector_store.documents)} total chunks')
print('=' * 50)

question = 'Tell me about yourself'
print(f'Question: {question}')
print('Retrieving relevant context...')

# Test retrieval first
retrieval_result = assistant.retriever.retrieve(question)
print(f'Retrieved {len(retrieval_result["retrieved_documents"])} documents')
print(f'Context length: {len(retrieval_result["context"])} characters')
print('Context preview:')
print(retrieval_result["context"][:300] + "...")
print()

print('Generating response...')
result = assistant.ask_question(question)
print(f'\nResponse: {result["response"]}')
print(f'\nConfidence: {result["confidence_score"]:.2f}')
print(f'Context chunks used: {len(result["context_used"])}')