#!/usr/bin/env python3
"""
Streamlit Web Interface for RAG Interview Coach
"""

import streamlit as st
import os
from dotenv import load_dotenv
from src.interview_assistant.assistant import InterviewAssistant
import json
from datetime import datetime

# Load environment variables
load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')

# Page configuration
st.set_page_config(
    page_title="RAG Interview Coach",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .question-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .response-card {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 5px solid #1f77b4;
    }
    .feedback-card {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 5px solid #ffc107;
    }
    .metric-card {
        background-color: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'assistant' not in st.session_state:
    st.session_state.assistant = None
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {}
if 'current_question' not in st.session_state:
    st.session_state.current_question = ""

def initialize_assistant():
    """Initialize the interview assistant"""
    if st.session_state.assistant is None:
        with st.spinner("Initializing Interview Coach..."):
            st.session_state.assistant = InterviewAssistant(api_key)
            success = st.session_state.assistant.initialize_knowledge_base(['data/sample_interview_guide.txt'])
            if success:
                st.success("✅ Interview Coach initialized successfully!")
                return True
            else:
                st.error("❌ Failed to initialize knowledge base")
                return False
    return True

def save_conversation():
    """Save conversation history to file"""
    if st.session_state.conversation_history:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"conversation_{timestamp}.json"
        with open(filename, 'w') as f:
            json.dump(st.session_state.conversation_history, f, indent=2)
        return filename
    return None

def load_conversation(file):
    """Load conversation history from file"""
    try:
        with open(file, 'r') as f:
            st.session_state.conversation_history = json.load(f)
        st.success("Conversation loaded successfully!")
    except Exception as e:
        st.error(f"Failed to load conversation: {e}")

# Main interface
def main():
    st.markdown('<h1 class="main-header">🎯 RAG Interview Coach</h1>', unsafe_allow_html=True)
    st.markdown("### Your AI-Powered Interview Preparation Assistant")

    # Sidebar for user profile and settings
    with st.sidebar:
        st.header("👤 User Profile")

        # User background information
        st.subheader("Background Information")
        col1, col2 = st.columns(2)
        with col1:
            experience = st.selectbox("Experience Level", ["Entry Level", "Mid Level", "Senior Level", "Executive"])
            industry = st.text_input("Industry", placeholder="e.g., Technology, Finance")
        with col2:
            role = st.text_input("Target Role", placeholder="e.g., Software Engineer")
            company = st.text_input("Target Company", placeholder="e.g., Google, Amazon")

        if st.button("Update Profile"):
            st.session_state.user_profile = {
                "experience": experience,
                "industry": industry,
                "role": role,
                "company": company
            }
            st.success("Profile updated!")

        st.divider()

        # Conversation management
        st.header("💬 Conversation")
        if st.button("Save Conversation"):
            filename = save_conversation()
            if filename:
                st.success(f"Saved as {filename}")

        uploaded_file = st.file_uploader("Load Conversation", type=['json'])
        if uploaded_file is not None:
            load_conversation(uploaded_file)

        if st.button("Clear History"):
            st.session_state.conversation_history = []
            st.success("Conversation cleared!")

        st.divider()

        # Statistics
        st.header("📊 Statistics")
        total_questions = len([item for item in st.session_state.conversation_history if item['type'] == 'question'])
        total_responses = len([item for item in st.session_state.conversation_history if item['type'] == 'response'])

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Questions Asked", total_questions)
        with col2:
            st.metric("Responses Generated", total_responses)

    # Main content area
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["💬 Practice Interview", "📝 Response Analysis", "🎯 Question Bank", "📄 Resume Analysis", "📚 Resources"])

    # Initialize assistant
    if not initialize_assistant():
        st.error("Failed to initialize the assistant. Please check your API key.")
        return

    # Tab 1: Practice Interview
    with tab1:
        st.header("Practice Interview Session")

        # Question input
        question = st.text_area(
            "Enter your interview question:",
            placeholder="e.g., Tell me about yourself, or What are your strengths?",
            height=100,
            key="question_input"
        )

        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            generate_response = st.button("🎯 Generate Response", type="primary", use_container_width=True)
        with col2:
            analyze_response = st.button("🔍 Analyze My Response", use_container_width=True)
        with col3:
            new_question = st.button("🎲 Random Question", use_container_width=True)

        # Generate AI response
        if generate_response and question:
            with st.spinner("Generating response..."):
                user_profile = st.session_state.user_profile if st.session_state.user_profile else None
                result = st.session_state.assistant.ask_question(question, user_profile)

                # Add to conversation history
                st.session_state.conversation_history.append({
                    "timestamp": datetime.now().isoformat(),
                    "type": "question",
                    "content": question
                })
                st.session_state.conversation_history.append({
                    "timestamp": datetime.now().isoformat(),
                    "type": "response",
                    "content": result.get('response', 'No response generated'),
                    "confidence": result.get('confidence_score', 0),
                    "context_used": len(result.get('context_used', []))
                })

                # Display response
                st.markdown('<div class="response-card">', unsafe_allow_html=True)
                st.subheader("🤖 AI-Generated Response:")
                st.write(result.get('response', 'No response generated'))
                st.caption(f"Confidence: {result.get('confidence_score', 0):.2f} | Context chunks used: {len(result.get('context_used', []))}")
                st.markdown('</div>', unsafe_allow_html=True)

        # Analyze user response
        elif analyze_response:
            user_response = st.text_area(
                "Paste your response to analyze:",
                height=150,
                key="user_response_analysis"
            )

            if user_response and question:
                with st.spinner("Analyzing your response..."):
                    # This would use a feedback generation method
                    feedback_prompt = f"""
                    Analyze this interview response and provide constructive feedback:

                    Question: {question}
                    User's Response: {user_response}

                    Provide feedback on:
                    1. Content quality and relevance
                    2. Structure and clarity
                    3. Areas for improvement
                    4. Specific suggestions
                    """

                    # For now, generate basic feedback
                    feedback_result = st.session_state.assistant.ask_question(f"Provide feedback on this response: {user_response[:200]}...")

                    st.markdown('<div class="feedback-card">', unsafe_allow_html=True)
                    st.subheader("📊 Response Analysis:")
                    st.write(feedback_result.get('response', 'Analysis not available'))
                    st.markdown('</div>', unsafe_allow_html=True)

        # Random question
        elif new_question:
            random_questions = [
                "Tell me about yourself",
                "What are your strengths?",
                "What are your weaknesses?",
                "Why do you want to work here?",
                "Where do you see yourself in 5 years?",
                "Tell me about a challenging project you worked on",
                "How do you handle pressure or stressful situations?",
                "What are your salary expectations?"
            ]
            import random
            selected_question = random.choice(random_questions)
            st.session_state.current_question = selected_question
            st.text_area("Random Question:", value=selected_question, height=80, disabled=True)

    # Tab 2: Response Analysis
    with tab2:
        st.header("Response Analysis & Feedback")

        if st.session_state.conversation_history:
            st.subheader("Recent Conversation")

            for i, item in enumerate(st.session_state.conversation_history[-10:]):  # Show last 10 items
                if item['type'] == 'question':
                    st.markdown('<div class="question-card">', unsafe_allow_html=True)
                    st.markdown(f"**Q{i//2 + 1}:** {item['content']}")
                    st.caption(f"Time: {item['timestamp'][:19]}")
                    st.markdown('</div>', unsafe_allow_html=True)
                elif item['type'] == 'response':
                    st.markdown('<div class="response-card">', unsafe_allow_html=True)
                    st.markdown(f"**A{i//2 + 1}:** {item['content'][:300]}{'...' if len(item['content']) > 300 else ''}")
                    st.caption(f"Confidence: {item.get('confidence', 0):.2f}")
                    st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.info("No conversation history yet. Start practicing to see your progress!")

    # Tab 3: Question Bank
    with tab3:
        st.header("Interview Question Bank")

        question_categories = {
            "Behavioral": [
                "Tell me about a time you faced a challenge at work",
                "Describe a situation where you had to work with a difficult team member",
                "Tell me about a project you led",
                "How do you handle failure?"
            ],
            "Technical": [
                "Explain your approach to debugging",
                "How do you stay updated with technology?",
                "Describe your problem-solving process",
                "What tools do you use for testing?"
            ],
            "Situational": [
                "How would you handle a disagreement with your manager?",
                "What would you do if you missed a deadline?",
                "How do you prioritize multiple tasks?",
                "How would you handle a high-pressure situation?"
            ],
            "Company-Specific": [
                "Why do you want to work here?",
                "What do you know about our company?",
                "How does your experience align with our mission?",
                "What interests you about this role?"
            ]
        }

        category = st.selectbox("Select Question Category", list(question_categories.keys()))

        if category:
            st.subheader(f"{category} Questions")
            for i, q in enumerate(question_categories[category], 1):
                if st.button(f"Q{i}: {q}", key=f"q_{category}_{i}"):
                    st.session_state.current_question = q
                    st.success(f"Selected: {q}")

    # Tab 4: Resume Analysis
    with tab4:
        st.header("📄 Resume Analysis & Optimization")

        st.markdown("""
        Upload your resume to get personalized analysis and interview preparation recommendations.
        Our AI will analyze your skills, experience, and provide tailored advice for your interviews.
        """)

        # File upload
        uploaded_file = st.file_uploader(
            "Upload your resume (PDF, DOCX, or TXT)",
            type=['pdf', 'docx', 'txt'],
            help="Supported formats: PDF, Word (.docx), or plain text (.txt)"
        )

        if uploaded_file is not None:
            # Save uploaded file temporarily
            temp_path = f"temp_resume_{uploaded_file.name}"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            # Analyze resume button
            if st.button("🔍 Analyze Resume", type="primary"):
                with st.spinner("Analyzing your resume..."):
                    # Parse and analyze resume
                    resume_result = st.session_state.assistant.parse_resume(temp_path)

                    if resume_result.get("success", False):
                        parsed_resume = resume_result["parsed_resume"]
                        interview_analysis = resume_result["interview_analysis"]

                        # Display results in organized sections
                        col1, col2 = st.columns([2, 1])

                        with col1:
                            st.subheader("📊 Resume Overview")

                            # Key metrics
                            metrics = parsed_resume.get("metrics", {})
                            m1, m2, m3, m4 = st.columns(4)
                            with m1:
                                st.metric("Skills Found", metrics.get("skill_count", 0))
                            with m2:
                                st.metric("Experience", metrics.get("experience_entries", 0))
                            with m3:
                                st.metric("Action Verbs", metrics.get("action_verb_count", 0))
                            with m4:
                                st.metric("Readability", f"{metrics.get('readability_score', 0):.1f}")

                        with col2:
                            st.subheader("🎯 Experience Level")
                            exp_level = interview_analysis.get("experience_level", "Unknown")
                            st.info(f"**{exp_level}**")

                            # Resume score
                            resume_score = st.session_state.assistant._calculate_resume_score(
                                metrics, interview_analysis
                            )
                            st.metric("Resume Score", f"{resume_score}/100")

                        # Skills section
                        st.subheader("🛠️ Skills Identified")
                        skills = parsed_resume.get("skills", [])
                        if skills:
                            # Group skills
                            tech_skills = [s for s in skills if any(term in s.lower() for term in
                                ['python', 'java', 'sql', 'aws', 'docker', 'react', 'node'])]
                            soft_skills = [s for s in skills if s not in tech_skills]

                            col1, col2 = st.columns(2)
                            with col1:
                                st.markdown("**Technical Skills:**")
                                for skill in tech_skills[:8]:
                                    st.write(f"• {skill}")
                            with col2:
                                st.markdown("**Soft Skills:**")
                                for skill in soft_skills[:8]:
                                    st.write(f"• {skill}")
                        else:
                            st.warning("No skills detected. Consider adding a skills section to your resume.")

                        # Strengths and weaknesses
                        col1, col2 = st.columns(2)
                        with col1:
                            st.subheader("✅ Strengths")
                            strengths = interview_analysis.get("strengths", [])
                            for strength in strengths:
                                st.success(f"✓ {strength}")

                        with col2:
                            st.subheader("⚠️ Areas for Improvement")
                            weaknesses = interview_analysis.get("weaknesses", [])
                            for weakness in weaknesses:
                                st.warning(f"⚠️ {weakness}")

                        # Personalized questions
                        st.subheader("🎯 Recommended Practice Questions")
                        resume_questions = st.session_state.assistant.generate_resume_based_questions(
                            parsed_resume, 5
                        )

                        for i, question in enumerate(resume_questions, 1):
                            if st.button(f"Practice: {question}", key=f"resume_q_{i}"):
                                st.session_state.current_question = question
                                st.success(f"Selected question: {question}")
                                st.balloons()

                        # Resume feedback
                        st.subheader("📋 Detailed Resume Feedback")
                        feedback_result = st.session_state.assistant.provide_resume_feedback(parsed_resume)

                        if feedback_result.get("feedback"):
                            st.markdown(feedback_result["feedback"])

                            # Interview readiness
                            readiness = feedback_result.get("interview_readiness", "Unknown")
                            if "Excellent" in readiness:
                                st.success(f"🎉 {readiness}")
                            elif "Good" in readiness:
                                st.info(f"👍 {readiness}")
                            else:
                                st.warning(f"⚠️ {readiness}")

                        # Action items
                        st.subheader("🚀 Next Steps")
                        priority_improvements = feedback_result.get("priority_improvements", [])
                        if priority_improvements:
                            st.markdown("**Priority Improvements:**")
                            for improvement in priority_improvements:
                                st.write(f"• {improvement}")

                        # Interview tips
                        tips = interview_analysis.get("interview_tips", [])
                        if tips:
                            st.markdown("**Interview Preparation Tips:**")
                            for tip in tips:
                                st.info(f"💡 {tip}")

                    else:
                        st.error(f"❌ Resume analysis failed: {resume_result.get('error', 'Unknown error')}")

            # Clean up temp file
            if os.path.exists(temp_path):
                os.remove(temp_path)

        else:
            st.info("👆 Upload your resume to get started with personalized analysis!")

            # Sample resume tips
            st.subheader("💡 Resume Optimization Tips")
            st.markdown("""
            **Before uploading, ensure your resume:**
            - Includes quantifiable achievements (numbers, percentages)
            - Uses action verbs (Led, Developed, Improved, Created)
            - Has a clear skills section
            - Is well-formatted and easy to read
            - Tailored to the job you're applying for
            """)

    # Tab 5: Resources
    with tab5:
        st.header("Interview Resources & Tips")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📚 Interview Tips")
            st.markdown("""
            - **STAR Method**: Situation, Task, Action, Result
            - **Research the company** before your interview
            - **Prepare questions** to ask the interviewer
            - **Practice common questions** regularly
            - **Follow up** with a thank-you email
            """)

            st.subheader("🎯 Common Mistakes")
            st.markdown("""
            - Not researching the company
            - Speaking negatively about past employers
            - Not preparing questions for the interviewer
            - Being too modest about achievements
            - Not practicing responses aloud
            """)

        with col2:
            st.subheader("📊 Interview Statistics")
            st.metric("Average Interview Duration", "45-60 minutes")
            st.metric("Most Common Question", "Tell me about yourself")
            st.metric("Follow-up Rate", "75%")
            st.metric("Preparation Time", "10-20 hours")

            st.subheader("🔗 Helpful Links")
            st.markdown("""
            - [Interviewing.io](https://interviewing.io) - Practice interviews
            - [LeetCode](https://leetcode.com) - Technical practice
            - [Glassdoor](https://glassdoor.com) - Company reviews
            - [LinkedIn](https://linkedin.com) - Professional networking
            """)

if __name__ == "__main__":
    main()