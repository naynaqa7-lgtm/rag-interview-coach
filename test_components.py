#!/usr/bin/env python3
"""
Test script for RAG Interview Coach components
"""

from src.vector_store.store import VectorStore
from src.data_ingestion.processor import DataIngestion

def test_components():
    print("Testing RAG Interview Coach components...")

    # Test data ingestion
    print("\n1. Testing data ingestion...")
    processor = DataIngestion()
    docs = processor.load_documents(['data/sample_interview_guide.txt'])
    print(f"Loaded {len(docs)} documents")
    if docs:
        print(f"First doc has {len(docs[0]['chunks'])} chunks")

    # Test vector store
    print("\n2. Testing vector store...")
    store = VectorStore()
    processed_docs = processor.preprocess_documents(docs)
    store.add_documents(processed_docs)
    print(f"Vector store has {len(store.documents)} documents")

    # Test search
    print("\n3. Testing search...")
    results = store.search('strengths')
    print(f"Search returned {len(results)} results")
    if results:
        print(f"Top result score: {results[0]['score']:.3f}")
        print(f"Content preview: {results[0]['content'][:100]}...")

    print("\nAll components working!")

if __name__ == "__main__":
    test_components()