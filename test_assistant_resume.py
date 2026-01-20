#!/usr/bin/env python3
"""
Test script for InterviewAssistant resume functionality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

def test_assistant_resume():
    """Test the InterviewAssistant resume functionality"""
    try:
        from src.interview_assistant.assistant import InterviewAssistant
        print("✅ InterviewAssistant imported successfully!")

        # Initialize assistant (without API key for testing)
        assistant = InterviewAssistant(api_key="test_key")
        print("✅ InterviewAssistant initialized!")

        # Test resume parsing
        sample_path = "data/sample_resume.txt"
        if os.path.exists(sample_path):
            print(f"📄 Testing resume parsing: {sample_path}")
            result = assistant.parse_resume(sample_path)

            if result.get("success", False):
                print("✅ Resume parsed successfully!")
                parsed_resume = result["parsed_resume"]
                analysis = result["interview_analysis"]

                print(f"📊 Skills: {len(parsed_resume.get('skills', []))}")
                print(f"🏢 Experience: {len(parsed_resume.get('experience', []))}")
                print(f"📈 Level: {analysis.get('experience_level', 'Unknown')}")

                # Test resume-based questions
                questions = assistant.generate_resume_based_questions(parsed_resume, 3)
                print(f"❓ Generated questions: {len(questions)}")

                # Test resume feedback
                feedback = assistant.provide_resume_feedback(parsed_resume)
                print(f"📋 Feedback generated: {len(feedback.get('feedback', '')) > 0}")

                return True
            else:
                print(f"❌ Resume parsing failed: {result.get('error', 'Unknown error')}")
                return False
        else:
            print(f"❌ Sample resume not found: {sample_path}")
            return False

    except Exception as e:
        print(f"❌ Error testing assistant resume functionality: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing InterviewAssistant Resume Functionality")
    print("=" * 60)

    success = test_assistant_resume()

    print("=" * 60)
    if success:
        print("🎉 InterviewAssistant resume functionality test completed successfully!")
    else:
        print("❌ InterviewAssistant resume functionality test failed!")