"""
Main entry point for the RAG Interview Coach application.
"""

import os
from dotenv import load_dotenv
from src.interview_assistant.assistant import InterviewAssistant

# Load environment variables
load_dotenv()

def main():
    """Main function to run the interview assistant."""
    # Get API key from environment
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        print("❌ Please set OPENROUTER_API_KEY environment variable")
        return

    # Initialize the assistant
    print("🤖 RAG Interview Coach")
    print("=" * 50)

    assistant = InterviewAssistant(api_key)

    # Initialize knowledge base with all data files
    print("📚 Initializing knowledge base...")
    success = assistant.initialize_knowledge_base()  # Will auto-load all .txt files
    if success:
        print("✅ Knowledge base loaded successfully!")
        print(f"   📊 Total chunks: {len(assistant.vector_store.documents)}")
    else:
        print("❌ Failed to load knowledge base.")
        return

    print("\n🎯 Ready for interview practice!")
    print("💡 Type 'quit' or 'exit' to end the session")
    print("-" * 50)

    # Interactive session
    while True:
        try:
            # Get user input
            question = input("\n❓ Your interview question: ").strip()

            if question.lower() in ['quit', 'exit', 'q']:
                print("👋 Thanks for practicing! Good luck with your interviews!")
                break

            if not question:
                print("⚠️  Please enter a question.")
                continue

            # Process the question
            print("🔍 Retrieving relevant context...")
            retrieval_result = assistant.retriever.retrieve(question)
            print(f"   📄 Retrieved {len(retrieval_result['retrieved_documents'])} relevant chunks")

            print("🤖 Generating response...")
            response = assistant.ask_question(question)

            # Display results
            print("\n" + "="*60)
            print("🎯 QUESTION:")
            print(f"   {question}")
            print("\n🤖 AI RESPONSE:")
            print(f"   {response['response']}")
            print("\n📊 METADATA:")
            print(f"   Confidence: {response['confidence_score']:.2f}")
            print(f"   Context chunks used: {len(response['context_used'])}")
            print("="*60)

        except KeyboardInterrupt:
            print("\n👋 Session interrupted. Good luck with your interviews!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Try again or check your API key.")

if __name__ == "__main__":
    main()

    print("\nInterview assistant ready!")

if __name__ == "__main__":
    main()