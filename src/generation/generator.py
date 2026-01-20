"""
Generation module for AI-powered response generation.
"""

from typing import Dict, Any, Optional
import requests
from ..retrieval import Retriever


class Generator:
    """Generates interview responses and feedback using retrieved context."""

    def __init__(self, api_key: str, retriever: Retriever):
        self.api_key = api_key
        self.retriever = retriever

    def generate_response(self, question: str, user_background: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Generate a response to an interview question.

        Args:
            question: The interview question
            user_background: Optional user background information

        Returns:
            Dictionary containing the generated response and metadata
        """
        # Retrieve relevant context
        retrieval_result = self.retriever.retrieve(question)

        # Build prompt with context
        prompt = self._build_prompt(question, retrieval_result["context"], user_background)

        # Generate response using OpenAI
        response = self._call_openai_api(prompt)

        return {
            "question": question,
            "response": response,
            "context_used": retrieval_result["retrieved_documents"],
            "confidence_score": self._calculate_confidence(response)
        }

    def generate_feedback(self, user_response: str, question: str) -> Dict[str, Any]:
        """
        Generate feedback on user's interview response.

        Args:
            user_response: The user's answer
            question: The original question

        Returns:
            Dictionary containing feedback and suggestions
        """
        # TODO: Implement feedback generation
        return {
            "feedback": "Feedback generation not yet implemented",
            "score": 0,
            "suggestions": []
        }

    def _build_prompt(self, question: str, context: str, user_background: Optional[Dict[str, Any]]) -> str:
        """Build the prompt for the language model."""
        prompt = f"""
        You are an expert interview coach. Use the following context to provide a comprehensive answer to the interview question.

        Context:
        {context}

        Question: {question}
        """

        if user_background:
            prompt += f"\n\nUser Background: {user_background}"

        prompt += "\n\nProvide a detailed, professional response:"
        return prompt

    def _call_openai_api(self, prompt: str) -> str:
        """Call OpenRouter API to generate response."""
        try:
            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            data = {
                "model": "openai/gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 200,  # Reduced from 300
                "temperature": 0.7
            }

            response = requests.post(url, headers=headers, json=data, timeout=20)  # Increased timeout
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content'].strip()
            else:
                return f"API Error: {response.status_code} - {response.text}"
        except Exception as e:
            return f"Error generating response: {str(e)}"

    def _calculate_confidence(self, response: str) -> float:
        """Calculate confidence score for the generated response."""
        # TODO: Implement confidence calculation
        return 0.8