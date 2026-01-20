#!/usr/bin/env python3
"""
Test script for resume parsing functionality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

def test_resume_parser():
    """Test the resume parser with sample data"""
    try:
        from src.resume_parser.parser import ResumeParser
        print("✅ Resume parser imported successfully!")

        # Initialize parser
        parser = ResumeParser()
        print("✅ Resume parser initialized!")

        # Test with sample resume
        sample_path = "data/sample_resume.txt"
        if os.path.exists(sample_path):
            print(f"📄 Parsing resume: {sample_path}")
            result = parser.parse_resume(sample_path)

            print("✅ Resume parsed successfully!")
            print(f"📊 Skills found: {len(result.get('skills', []))}")
            print(f"🏢 Experience entries: {len(result.get('experience', []))}")
            print(f"🎓 Education entries: {len(result.get('education', []))}")

            # Show some skills
            skills = result.get('skills', [])[:5]
            if skills:
                print(f"🛠️ Sample skills: {', '.join(skills)}")

            # Test interview analysis
            analysis = parser.analyze_resume_for_interview(result)
            print(f"📈 Experience level: {analysis.get('experience_level', 'Unknown')}")
            print(f"💪 Strengths identified: {len(analysis.get('strengths', []))}")

            return True
        else:
            print(f"❌ Sample resume not found: {sample_path}")
            return False

    except Exception as e:
        print(f"❌ Error testing resume parser: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing Resume Parser Functionality")
    print("=" * 50)

    success = test_resume_parser()

    print("=" * 50)
    if success:
        print("🎉 Resume parser test completed successfully!")
    else:
        print("❌ Resume parser test failed!")