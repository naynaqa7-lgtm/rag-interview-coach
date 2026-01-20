"""
Retrieval module for intelligent information retrieval from the knowledge base.
"""

from typing import List, Dict, Any, Optional
from ..vector_store import VectorStore


class Retriever:
    """Handles retrieval of relevant information for interview questions."""

    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store

    def retrieve(self, query: str, context_window: int = 3) -> Dict[str, Any]:
        """
        Retrieve relevant information for a given query.

        Args:
            query: The interview question or topic
            context_window: Number of related documents to retrieve

        Returns:
            Dictionary containing retrieved documents and metadata
        """
        # Search vector store
        similar_docs = self.vector_store.search(query, top_k=context_window)

        # TODO: Implement advanced retrieval strategies
        # - Re-ranking
        # - Query expansion
        # - Multi-hop retrieval

        return {
            "query": query,
            "retrieved_documents": similar_docs,
            "context": self._build_context(similar_docs)
        }

    def _build_context(self, documents: List[Dict[str, Any]]) -> str:
        """
        Build context string from retrieved documents.

        Args:
            documents: Retrieved documents

        Returns:
            Concatenated context string
        """
        context_parts = []
        for doc in documents:
            if "content" in doc:
                # Limit each document to 800 characters to prevent overly long prompts
                content = doc["content"][:800]
                if len(content) == 800:
                    content += "..."
                context_parts.append(content)

        combined_context = "\n\n".join(context_parts)

        # Limit total context to 2000 characters
        if len(combined_context) > 2000:
            combined_context = combined_context[:2000] + "..."

        return combined_context