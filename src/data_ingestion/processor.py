"""
Data ingestion module for processing interview-related documents and knowledge bases.
"""

import os
from typing import List, Dict, Any
from pathlib import Path


class DataIngestion:
    """Handles ingestion and preprocessing of interview data."""

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)

    def load_documents(self, file_paths: List[str]) -> List[Dict[str, Any]]:
        """
        Load documents from various file formats.

        Args:
            file_paths: List of file paths to load

        Returns:
            List of document dictionaries with content and metadata
        """
        documents = []
        for file_path in file_paths:
            if os.path.exists(file_path):
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        documents.append({
                            "content": content,
                            "source": file_path,
                            "type": "text",
                            "chunks": self._chunk_text(content)
                        })
                except Exception as e:
                    print(f"Error loading {file_path}: {e}")
        return documents

    def preprocess_documents(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Preprocess documents for indexing.

        Args:
            documents: Raw documents

        Returns:
            Preprocessed documents
        """
        processed_docs = []
        for doc in documents:
            # For now, just return the documents as-is
            # TODO: Add text cleaning, normalization, etc.
            processed_docs.append(doc)
        return processed_docs

    def _chunk_text(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """
        Split text into overlapping chunks for better retrieval.

        Args:
            text: The text to chunk
            chunk_size: Maximum size of each chunk
            overlap: Number of characters to overlap between chunks

        Returns:
            List of text chunks
        """
        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
            if start >= len(text):
                break
        return chunks