#!/usr/bin/env python3
"""
Step-by-step testing of RAG pipeline
"""

from src.interview_assistant.assistant import InterviewAssistant
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')
assistant = InterviewAssistant(api_key)
assistant.initialize_knowledge_base(['data/sample_interview_guide.txt'])

question = 'Tell me about yourself'
print('Testing vector store search directly...')
try:
    results = assistant.vector_store.search(question, top_k=3)
    print(f'Vector search successful: {len(results)} results')
    if results:
        print(f'Top score: {results[0]["score"]:.3f}')
except Exception as e:
    print(f'Vector search failed: {e}')
    import traceback
    traceback.print_exc()

print('Testing retrieval...')
try:
    retrieval_result = assistant.retriever.retrieve(question)
    print(f'Retrieval successful: {len(retrieval_result["retrieved_documents"])} docs')
except Exception as e:
    print(f'Retrieval failed: {e}')
    import traceback
    traceback.print_exc()

print('Testing prompt building...')
try:
    prompt = assistant.generator._build_prompt(question, retrieval_result['context'], None)
    print(f'Prompt built: {len(prompt)} chars')
except Exception as e:
    print(f'Prompt building failed: {e}')
    import traceback
    traceback.print_exc()

print('Testing API call...')
try:
    # Try with a simple prompt using the assistant's generator
    simple_prompt = f"Question: {question}\nContext: {retrieval_result['context'][:500]}\nAnswer:"
    print(f'Testing with simple prompt: {len(simple_prompt)} chars')
    response = assistant.generator._call_openai_api(simple_prompt)
    print(f'Simple API call successful: {len(response)} chars')
    print(f'Response preview: {response[:100]}...')
    
except Exception as e:
    print(f'API call failed: {e}')
    import traceback
    traceback.print_exc()