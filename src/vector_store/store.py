"""
Vector store module for managing document embeddings and similarity search.
"""

from typing import List, Dict, Any, Optional
import numpy as np


class VectorStore:
    """Manages vector embeddings for efficient similarity search."""

    def __init__(self, embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.embedding_model = embedding_model
        self.embeddings = {}
        self.documents = []

"""
Vector store module for managing document embeddings and similarity search.
"""

from typing import List, Dict, Any, Optional
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import pickle
import os


class VectorStore:
    """Manages vector embeddings for efficient similarity search."""

    def __init__(self, embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.embedding_model = embedding_model
        self.model = SentenceTransformer(embedding_model)
        self.embeddings = []
        self.documents = []
        self.index = None

    def add_documents(self, documents: List[Dict[str, Any]]) -> None:
        """
        Add documents to the vector store.

        Args:
            documents: List of document dictionaries
        """
        for doc in documents:
            if "chunks" in doc:
                for chunk in doc["chunks"]:
                    # Create embedding for each chunk
                    embedding = self.model.encode(chunk)
                    self.embeddings.append(embedding)
                    self.documents.append({
                        "content": chunk,
                        "source": doc.get("source", "unknown"),
                        "metadata": doc
                    })

        # Create FAISS index
        if self.embeddings:
            embeddings_array = np.array(self.embeddings)
            dimension = embeddings_array.shape[1]
            self.index = faiss.IndexFlatIP(dimension)  # Inner product (cosine similarity)
            # Normalize embeddings for cosine similarity
            faiss.normalize_L2(embeddings_array)
            self.index.add(embeddings_array)

    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar documents.

        Args:
            query: Search query
            top_k: Number of top results to return

        Returns:
            List of similar documents with scores
        """
        if not self.index or not self.embeddings:
            return []

        # Encode query
        query_embedding = self.model.encode(query)
        query_embedding = np.array([query_embedding])
        faiss.normalize_L2(query_embedding)

        # Search
        scores, indices = self.index.search(query_embedding, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.documents):
                result = self.documents[idx].copy()
                result["score"] = float(score)
                results.append(result)

        return results

    def save_index(self, path: str) -> None:
        """
        Save the vector index to disk.

        Args:
            path: Path to save the index
        """
        os.makedirs(path, exist_ok=True)
        if self.index:
            faiss.write_index(self.index, os.path.join(path, "index.faiss"))
        with open(os.path.join(path, "documents.pkl"), "wb") as f:
            pickle.dump(self.documents, f)
        with open(os.path.join(path, "embeddings.pkl"), "wb") as f:
            pickle.dump(self.embeddings, f)

    def load_index(self, path: str) -> None:
        """
        Load the vector index from disk.

        Args:
            path: Path to load the index from
        """
        index_path = os.path.join(path, "index.faiss")
        docs_path = os.path.join(path, "documents.pkl")
        emb_path = os.path.join(path, "embeddings.pkl")

        if os.path.exists(index_path):
            self.index = faiss.read_index(index_path)
        if os.path.exists(docs_path):
            with open(docs_path, "rb") as f:
                self.documents = pickle.load(f)
        if os.path.exists(emb_path):
            with open(emb_path, "rb") as f:
                self.embeddings = pickle.load(f)