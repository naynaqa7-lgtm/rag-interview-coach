"""
Main interview assistant module that orchestrates the RAG system.
"""

from typing import Dict, Any, Optional, List
import os
from pathlib import Path
from datetime import datetime
from ..data_ingestion.processor import DataIngestion
from ..vector_store.store import VectorStore
from ..retrieval.retriever import Retriever
from ..generation.generator import Generator
from ..resume_parser.parser import ResumeParser


class InterviewAssistant:
    """Main class for the intelligent interview assistant."""

    def __init__(self, api_key: str):
        self.data_ingestion = DataIngestion()
        self.vector_store = VectorStore()
        self.retriever = Retriever(self.vector_store)
        self.generator = Generator(api_key, self.retriever)
        self.resume_parser = ResumeParser()
        self.session_stats = {
            "questions_asked": 0,
            "responses_generated": 0,
            "feedback_provided": 0,
            "resumes_analyzed": 0,
            "average_confidence": 0.0
        }

    def initialize_knowledge_base(self, document_paths: Optional[List[str]] = None) -> bool:
        """
        Initialize the knowledge base with interview documents.

        Args:
            document_paths: List of paths to documents to ingest. If None, loads all data files.

        Returns:
            Success status
        """
        try:
            if document_paths is None:
                # Load all available data files
                data_dir = Path("data")
                document_paths = []
                if data_dir.exists():
                    for file_path in data_dir.glob("*.txt"):
                        document_paths.append(str(file_path))

            if not document_paths:
                print("No data files found in data directory")
                return False

            print(f"Loading {len(document_paths)} document(s)...")

            # Load and preprocess documents
            all_documents = []
            for doc_path in document_paths:
                if os.path.exists(doc_path):
                    documents = self.data_ingestion.load_documents([doc_path])
                    all_documents.extend(documents)
                    print(f"Loaded {len(documents)} chunks from {doc_path}")
                else:
                    print(f"Warning: Document not found: {doc_path}")

            processed_docs = self.data_ingestion.preprocess_documents(all_documents)

            # Add to vector store
            self.vector_store.add_documents(processed_docs)
            print(f"Knowledge base initialized with {len(processed_docs)} document chunks")

            return True
        except Exception as e:
            print(f"Error initializing knowledge base: {e}")
            return False

    def ask_question(self, question: str, user_profile: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Answer an interview question using RAG.

        Args:
            question: The interview question
            user_profile: Optional user profile information

        Returns:
            Generated response with context
        """
        result = self.generator.generate_response(question, user_profile)
        self.session_stats["questions_asked"] += 1
        self.session_stats["responses_generated"] += 1

        # Update average confidence
        current_avg = self.session_stats["average_confidence"]
        new_count = self.session_stats["responses_generated"]
        new_confidence = result.get("confidence_score", 0.8)
        self.session_stats["average_confidence"] = (current_avg * (new_count - 1) + new_confidence) / new_count

        return result

    def provide_feedback(self, user_response: str, question: str, user_profile: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Provide detailed feedback on user's interview response.

        Args:
            user_response: User's answer to the question
            question: The original interview question
            user_profile: Optional user profile information

        Returns:
            Comprehensive feedback and suggestions
        """
        feedback_prompt = f"""
        Analyze this interview response and provide detailed, constructive feedback:

        Question: {question}
        User's Response: {user_response}

        Please provide feedback covering:
        1. **Content Quality**: Is the response relevant and comprehensive?
        2. **Structure & Clarity**: Is it well-organized and easy to follow?
        3. **Specific Examples**: Does it include concrete examples and metrics?
        4. **STAR Method**: For behavioral questions, does it follow STAR structure?
        5. **Communication Skills**: Is it concise yet detailed?
        6. **Areas for Improvement**: What specific aspects could be enhanced?
        7. **Strengths**: What elements are particularly strong?

        Format your response as a structured feedback report with scores (1-10) for each category.
        """

        if user_profile:
            feedback_prompt += f"\n\nUser Profile Context: {user_profile}"

        result = self.generator.generate_response(feedback_prompt)
        self.session_stats["feedback_provided"] += 1

        return {
            "feedback": result.get("response", "Feedback generation failed"),
            "question": question,
            "user_response_length": len(user_response),
            "timestamp": "2024-01-01T00:00:00Z"  # Would use datetime in real implementation
        }

    def get_question_suggestions(self, category: str = "general", count: int = 5) -> List[str]:
        """
        Get suggested interview questions by category.

        Args:
            category: Question category (behavioral, technical, situational, etc.)
            count: Number of questions to return

        Returns:
            List of suggested questions
        """
        category_questions = {
            "behavioral": [
                "Tell me about a time you led a team through a challenge",
                "Describe a situation where you had to work with a difficult team member",
                "Tell me about a project you led from start to finish",
                "How do you handle failure and learn from it?",
                "Tell me about a time you had to persuade others"
            ],
            "technical": [
                "How would you design a URL shortening service?",
                "Explain the difference between ArrayList and LinkedList",
                "How does a HashMap work internally?",
                "How would you optimize a slow SQL query?",
                "Explain database normalization"
            ],
            "situational": [
                "How would you handle a disagreement with your manager?",
                "What would you do if you missed a deadline?",
                "How do you prioritize multiple tasks?",
                "How would you handle a high-pressure situation?",
                "What would you do if you found a critical bug right before release?"
            ],
            "general": [
                "Tell me about yourself",
                "What are your strengths?",
                "What are your weaknesses?",
                "Why do you want to work here?",
                "Where do you see yourself in 5 years?"
            ]
        }

        questions = category_questions.get(category.lower(), category_questions["general"])
        return questions[:count]

    def get_session_statistics(self) -> Dict[str, Any]:
        """
        Get statistics for the current session.

        Returns:
            Session statistics
        """
        return self.session_stats.copy()

    def start_mock_interview(self, job_role: str, difficulty: str = "medium") -> Dict[str, Any]:
        """
        Start a mock interview session.

        Args:
            job_role: The target job role
            difficulty: Difficulty level (easy, medium, hard)

        Returns:
            Interview session information
        """
        # Get relevant questions based on job role and difficulty
        base_questions = self.get_question_suggestions("general", 3)

        if "technical" in job_role.lower() or "engineer" in job_role.lower():
            base_questions.extend(self.get_question_suggestions("technical", 2))
        if "manager" in job_role.lower() or "lead" in job_role.lower():
            base_questions.extend(self.get_question_suggestions("behavioral", 2))

        return {
            "session_id": f"mock_session_{hash(job_role + difficulty)}",
            "job_role": job_role,
            "difficulty": difficulty,
            "questions": base_questions,
            "current_question_index": 0,
            "responses": [],
            "start_time": "2024-01-01T00:00:00Z"
        }

    def parse_resume(self, file_path: str) -> Dict[str, Any]:
        """
        Parse and analyze a resume file.

        Args:
            file_path: Path to the resume file

        Returns:
            Parsed resume data with analysis
        """
        try:
            # Parse the resume
            parsed_resume = self.resume_parser.parse_resume(file_path)

            # Analyze for interview preparation
            interview_analysis = self.resume_parser.analyze_resume_for_interview(parsed_resume)

            # Combine results
            result = {
                "parsed_resume": parsed_resume,
                "interview_analysis": interview_analysis,
                "success": True
            }

            self.session_stats["resumes_analyzed"] += 1

            return result

        except Exception as e:
            return {
                "error": str(e),
                "success": False,
                "parsed_resume": None,
                "interview_analysis": None
            }

    def generate_resume_based_questions(self, parsed_resume: Dict[str, Any], count: int = 5) -> List[str]:
        """
        Generate interview questions based on resume content.

        Args:
            parsed_resume: Parsed resume data
            count: Number of questions to generate

        Returns:
            List of personalized interview questions
        """
        skills = parsed_resume.get('skills', [])
        experience = parsed_resume.get('experience', [])
        analysis = parsed_resume.get('interview_analysis', {})

        recommended_questions = analysis.get('recommended_questions', [])

        # Generate additional questions using AI
        resume_context = f"""
        Resume Skills: {', '.join(skills)}
        Experience Level: {analysis.get('experience_level', 'Unknown')}
        Key Strengths: {', '.join(analysis.get('strengths', []))}
        """

        prompt = f"""
        Based on this resume context, generate {count} personalized interview questions that would help assess the candidate's fit for a technical role:

        {resume_context}

        Generate questions that focus on:
        1. Technical skills and experience
        2. Problem-solving abilities
        3. Leadership and collaboration
        4. Specific achievements mentioned in the resume

        Return only the questions, one per line.
        """

        try:
            result = self.generator.generate_response(prompt)
            ai_questions = result.get('response', '').strip().split('\n')
            ai_questions = [q.strip().lstrip('123456789. ') for q in ai_questions if q.strip()]

            # Combine recommended and AI-generated questions
            all_questions = recommended_questions + ai_questions
            return list(set(all_questions))[:count]  # Remove duplicates and limit

        except Exception as e:
            print(f"Error generating resume-based questions: {e}")
            return recommended_questions[:count]

    def provide_resume_feedback(self, parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
        """
        Provide comprehensive feedback on the resume for interview preparation.

        Args:
            parsed_resume: Parsed resume data

        Returns:
            Detailed resume feedback and improvement suggestions
        """
        analysis = parsed_resume.get('interview_analysis', {})
        metrics = parsed_resume.get('metrics', {})

        resume_feedback_prompt = f"""
        Analyze this resume for interview preparation and provide detailed feedback:

        Resume Metrics:
        - Skills Count: {metrics.get('skill_count', 0)}
        - Experience Entries: {metrics.get('experience_entries', 0)}
        - Action Verbs Used: {metrics.get('action_verb_count', 0)}
        - Readability Score: {metrics.get('readability_score', 0):.1f}

        Strengths Identified:
        {chr(10).join('- ' + strength for strength in analysis.get('strengths', []))}

        Areas for Improvement:
        {chr(10).join('- ' + weakness for weakness in analysis.get('weaknesses', []))}

        Provide comprehensive feedback covering:
        1. **Overall Assessment**: How interview-ready is this resume?
        2. **Strengths**: What makes this resume effective?
        3. **Improvement Areas**: Specific suggestions for enhancement
        4. **Interview Preparation**: How to leverage this resume in interviews
        5. **Missing Elements**: What important information might be missing?
        6. **Action Items**: Specific steps to improve the resume

        Format as a structured feedback report with clear sections and actionable advice.
        """

        try:
            result = self.generator.generate_response(resume_feedback_prompt)

            return {
                "feedback": result.get('response', 'Feedback generation failed'),
                "resume_score": self._calculate_resume_score(metrics, analysis),
                "priority_improvements": analysis.get('weaknesses', [])[:3],
                "interview_readiness": self._assess_interview_readiness(parsed_resume)
            }

        except Exception as e:
            return {
                "feedback": f"Error generating feedback: {str(e)}",
                "resume_score": 0,
                "priority_improvements": [],
                "interview_readiness": "Unable to assess"
            }

    def _calculate_resume_score(self, metrics: Dict[str, Any], analysis: Dict[str, Any]) -> int:
        """Calculate a resume score out of 100."""
        score = 50  # Base score

        # Skills score (up to 25 points)
        skill_count = metrics.get('skill_count', 0)
        if skill_count >= 10:
            score += 25
        elif skill_count >= 5:
            score += 15
        elif skill_count >= 3:
            score += 10

        # Experience score (up to 20 points)
        exp_count = metrics.get('experience_entries', 0)
        if exp_count >= 5:
            score += 20
        elif exp_count >= 3:
            score += 15
        elif exp_count >= 1:
            score += 10

        # Action verbs score (up to 15 points)
        action_verbs = metrics.get('action_verb_count', 0)
        if action_verbs >= 8:
            score += 15
        elif action_verbs >= 5:
            score += 10
        elif action_verbs >= 3:
            score += 5

        # Readability score (up to 10 points)
        readability = metrics.get('readability_score', 30)
        if readability <= 15:
            score += 10
        elif readability <= 20:
            score += 7
        elif readability <= 25:
            score += 5

        # Strengths bonus (up to 10 points)
        strengths = len(analysis.get('strengths', []))
        score += min(strengths * 2, 10)

        return min(score, 100)

    def _assess_interview_readiness(self, parsed_resume: Dict[str, Any]) -> str:
        """Assess overall interview readiness based on resume."""
        score = self._calculate_resume_score(
            parsed_resume.get('metrics', {}),
            parsed_resume.get('interview_analysis', {})
        )

        if score >= 80:
            return "Excellent - Well prepared for interviews"
        elif score >= 70:
            return "Good - Ready with some improvements needed"
        elif score >= 60:
            return "Fair - Needs significant improvements"
        else:
            return "Needs Work - Major improvements required"

    def get_resume_insights(self, parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate insights about the resume for interview preparation.

        Args:
            parsed_resume: Parsed resume data

        Returns:
            Resume insights and recommendations
        """
        skills = parsed_resume.get('skills', [])
        experience = parsed_resume.get('experience', [])
        analysis = parsed_resume.get('interview_analysis', {})

        insights = {
            "top_skills": skills[:5] if skills else [],
            "experience_summary": f"{len(experience)} positions, {analysis.get('experience_level', 'Unknown')} level",
            "key_strengths": analysis.get('strengths', [])[:3],
            "potential_concerns": analysis.get('weaknesses', [])[:3],
            "recommended_focus_areas": self._get_focus_areas(skills, experience),
            "interview_tips": analysis.get('interview_tips', [])[:5]
        }

        return insights

    def _get_focus_areas(self, skills: List[str], experience: List[Dict]) -> List[str]:
        """Determine focus areas for interview preparation."""
        focus_areas = []

        # Technical focus
        technical_skills = [s for s in skills if s.lower() in [
            'python', 'java', 'javascript', 'aws', 'docker', 'kubernetes',
            'machine learning', 'sql', 'react', 'node.js'
        ]]
        if technical_skills:
            focus_areas.append(f"Technical skills: {', '.join(technical_skills[:3])}")

        # Leadership focus
        if any('lead' in exp.get('title', '').lower() for exp in experience):
            focus_areas.append("Leadership and team management experience")

        # Problem-solving focus
        if len(experience) > 0:
            focus_areas.append("Problem-solving and project delivery")

        # Communication focus
        focus_areas.append("Communication and interpersonal skills")

        return focus_areas[:3]