#!/usr/bin/env python3
"""
Test the complete RAG system without API calls
"""

from src.interview_assistant.assistant import InterviewAssistant
import os
from dotenv import load_dotenv

def test_rag_system():
    print("Testing complete RAG Interview Coach system...")

    # Load environment
    load_dotenv()
    api_key = os.getenv('OPENROUTER_API_KEY')

    # Create assistant
    assistant = InterviewAssistant(api_key)

    # Load knowledge base
    print("Loading knowledge base...")
    success = assistant.initialize_knowledge_base(['data/sample_interview_guide.txt'])
    print(f"Knowledge base loaded: {success}")

    # Test retrieval directly
    print("\nTesting retrieval...")
    question = "What are your strengths?"
    retrieval_result = assistant.retriever.retrieve(question)
    print(f"Retrieved {len(retrieval_result['retrieved_documents'])} documents")
    if retrieval_result['retrieved_documents']:
        print(f"Top document score: {retrieval_result['retrieved_documents'][0]['score']:.3f}")
        print(f"Context preview: {retrieval_result['context'][:200]}...")

    # Test generation with mock response (to avoid API call)
    print("\nTesting generation prompt building...")
    prompt = assistant.generator._build_prompt(question, retrieval_result['context'], None)
    print(f"Generated prompt length: {len(prompt)} characters")
    print(f"Prompt preview: {prompt[:300]}...")

    print("\nRAG system test completed successfully!")

if __name__ == "__main__":
    test_rag_system()