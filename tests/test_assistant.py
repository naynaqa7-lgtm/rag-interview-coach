"""
Unit tests for the RAG Interview Coach system.
"""

import unittest
from src.interview_assistant.assistant import InterviewAssistant


class TestInterviewAssistant(unittest.TestCase):
    """Test cases for the InterviewAssistant class."""

    def setUp(self):
        """Set up test fixtures."""
        # Use a mock API key for testing
        self.assistant = InterviewAssistant(api_key="test-key")

    def test_initialization(self):
        """Test that the assistant initializes correctly."""
        self.assertIsNotNone(self.assistant.data_ingestion)
        self.assertIsNotNone(self.assistant.vector_store)
        self.assertIsNotNone(self.assistant.retriever)
        self.assertIsNotNone(self.assistant.generator)

    def test_ask_question(self):
        """Test asking a question."""
        # This will test the structure, not the actual API call
        result = self.assistant.ask_question("What is Python?")
        self.assertIn("question", result)
        self.assertIn("response", result)

    # TODO: Add more comprehensive tests


if __name__ == "__main__":
    unittest.main()