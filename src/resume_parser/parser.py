"""
Resume parsing and analysis module for the RAG Interview Coach.
"""

import os
import re
from typing import Dict, List, Any, Optional, Tuple
from pathlib import Path
from datetime import datetime
from collections import Counter
import json

# Optional imports with fallbacks
try:
    import PyPDF2
    HAS_PYPDF2 = True
except ImportError:
    HAS_PYPDF2 = False

try:
    import docx
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False

try:
    import pdfplumber
    HAS_PDFPLUMBER = True
except ImportError:
    HAS_PDFPLUMBER = False

try:
    import docx2txt
    HAS_DOCX2TXT = True
except ImportError:
    HAS_DOCX2TXT = False

try:
    import spacy
    HAS_SPACY = True
except ImportError:
    HAS_SPACY = False

try:
    import nltk
    from nltk.corpus import stopwords
    from nltk.tokenize import word_tokenize, sent_tokenize
    HAS_NLTK = True
except ImportError:
    HAS_NLTK = False


class ResumeParser:
    """Class for parsing and analyzing resumes."""

class ResumeParser:
    """Class for parsing and analyzing resumes."""

    def __init__(self):
        # Download required NLTK data if available
        if HAS_NLTK:
            try:
                nltk.data.find('tokenizers/punkt')
            except LookupError:
                try:
                    nltk.download('punkt', quiet=True)
                except:
                    pass

            try:
                nltk.data.find('corpora/stopwords')
            except LookupError:
                try:
                    nltk.download('stopwords', quiet=True)
                except:
                    pass

        # Load spaCy model for NER if available
        if HAS_SPACY:
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except OSError:
                self.nlp = None
        else:
            self.nlp = None

        # Set up stopwords
        if HAS_NLTK:
            self.stop_words = set(stopwords.words('english'))
        else:
            self.stop_words = set(['the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'])

    def parse_resume(self, file_path: str) -> Dict[str, Any]:
        """
        Parse a resume file and extract structured information.

        Args:
            file_path: Path to the resume file (PDF, DOCX, or TXT)

        Returns:
            Dictionary containing parsed resume data
        """
        file_extension = Path(file_path).suffix.lower()

        # Extract text based on file type
        if file_extension == '.pdf':
            text = self._extract_text_from_pdf(file_path)
        elif file_extension in ['.docx', '.doc']:
            text = self._extract_text_from_docx(file_path)
        elif file_extension == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")

        # Parse the extracted text
        parsed_data = self._parse_resume_text(text)

        # Add metadata
        parsed_data['metadata'] = {
            'file_path': file_path,
            'file_type': file_extension,
            'text_length': len(text),
            'parsing_timestamp': str(datetime.now())
        }

        return parsed_data

    def _extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF files using multiple methods."""
        text = ""

        # Try pdfplumber first (better for structured documents)
        if HAS_PDFPLUMBER:
            try:
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
            except Exception as e:
                print(f"pdfplumber failed: {e}")

        # Fallback to PyPDF2 if pdfplumber didn't work well
        if not text.strip() and HAS_PYPDF2:
            try:
                with open(file_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    for page in pdf_reader.pages:
                        text += page.extract_text() + "\n"
            except Exception as e:
                print(f"PyPDF2 failed: {e}")

        if not text.strip():
            return "PDF parsing not available - please install pdfplumber or PyPDF2"

        return text

    def _extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX files."""
        text = ""

        if HAS_DOCX2TXT:
            try:
                # Try docx2txt first
                text = docx2txt.process(file_path)
                if text:
                    return text
            except Exception as e:
                print(f"docx2txt failed: {e}")

        # Fallback to python-docx
        if not text.strip() and HAS_DOCX:
            try:
                doc = docx.Document(file_path)
                text = ""
                for paragraph in doc.paragraphs:
                    text += paragraph.text + "\n"
                return text
            except Exception as e:
                print(f"python-docx failed: {e}")

        if not text.strip():
            return "DOCX parsing not available - please install python-docx or docx2txt"

        return text

    def _parse_resume_text(self, text: str) -> Dict[str, Any]:
        """Parse the resume text and extract structured information."""
        # Clean and preprocess text
        cleaned_text = self._clean_text(text)

        # Extract sections
        sections = self._extract_sections(cleaned_text)

        # Extract key information
        contact_info = self._extract_contact_info(cleaned_text)
        skills = self._extract_skills(cleaned_text)
        experience = self._extract_experience(cleaned_text)
        education = self._extract_education(cleaned_text)
        projects = self._extract_projects(cleaned_text)

        # Calculate resume metrics
        metrics = self._calculate_resume_metrics(cleaned_text, skills, experience)

        return {
            'contact_info': contact_info,
            'skills': skills,
            'experience': experience,
            'education': education,
            'projects': projects,
            'sections': sections,
            'metrics': metrics,
            'raw_text': cleaned_text
        }

    def _clean_text(self, text: str) -> str:
        """Clean and normalize resume text."""
        # Remove extra whitespace
        text = re.sub(r'\n+', '\n', text)
        text = re.sub(r' +', ' ', text)

        # Remove special characters but keep important punctuation
        text = re.sub(r'[^\w\s@.-]', ' ', text)

        return text.strip()

    def _extract_sections(self, text: str) -> Dict[str, str]:
        """Extract different sections from the resume."""
        sections = {}
        lines = text.split('\n')

        current_section = None
        section_content = []

        section_headers = [
            'experience', 'education', 'skills', 'projects', 'summary',
            'objective', 'certifications', 'awards', 'publications'
        ]

        for line in lines:
            line_lower = line.lower().strip()

            # Check if line is a section header
            if any(header in line_lower for header in section_headers):
                # Save previous section
                if current_section and section_content:
                    sections[current_section] = '\n'.join(section_content)

                # Start new section
                current_section = line.strip()
                section_content = []
            elif current_section:
                section_content.append(line)

        # Save last section
        if current_section and section_content:
            sections[current_section] = '\n'.join(section_content)

        return sections

    def _extract_contact_info(self, text: str) -> Dict[str, str]:
        """Extract contact information from resume."""
        contact_info = {}

        # Email pattern
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            contact_info['email'] = emails[0]

        # Phone pattern (various formats)
        phone_pattern = r'\b(?:\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})\b'
        phones = re.findall(phone_pattern, text)
        if phones:
            contact_info['phone'] = f"({phones[0][0]}) {phones[0][1]}-{phones[0][2]}"

        # LinkedIn pattern
        linkedin_pattern = r'linkedin\.com/in/([^\s]+)'
        linkedin_match = re.search(linkedin_pattern, text.lower())
        if linkedin_match:
            contact_info['linkedin'] = linkedin_match.group(1)

        # GitHub pattern
        github_pattern = r'github\.com/([^\s]+)'
        github_match = re.search(github_pattern, text.lower())
        if github_match:
            contact_info['github'] = github_match.group(1)

        return contact_info

    def _extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text."""
        # Common technical skills
        technical_skills = [
            'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'go', 'rust',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git',
            'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'spring',
            'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn',
            'pandas', 'numpy', 'matplotlib', 'seaborn', 'tableau', 'power bi'
        ]

        # Common soft skills
        soft_skills = [
            'leadership', 'communication', 'teamwork', 'problem solving',
            'analytical', 'creative', 'adaptable', 'organized', 'detail-oriented'
        ]

        found_skills = []
        text_lower = text.lower()

        # Find technical skills
        for skill in technical_skills:
            if skill in text_lower:
                found_skills.append(skill.title())

        # Find soft skills
        for skill in soft_skills:
            if skill in text_lower:
                found_skills.append(skill.title())

        # Extract skills from "Skills" section if available
        skills_section = re.search(r'skills?:?\s*(.*?)(?:\n\n|\n[A-Z]|$)',
                                 text, re.IGNORECASE | re.DOTALL)
        if skills_section:
            section_text = skills_section.group(1)
            # Split by commas, newlines, or other delimiters
            additional_skills = re.split(r'[,;\n•·]', section_text)
            for skill in additional_skills:
                skill = skill.strip()
                if skill and len(skill) > 1:
                    found_skills.append(skill.title())

        return list(set(found_skills))  # Remove duplicates

    def _extract_experience(self, text: str) -> List[Dict[str, str]]:
        """Extract work experience from resume."""
        experience = []

        # Look for experience section
        exp_pattern = r'(?:experience|work experience|employment)(?:.*?\n)(.*?)(?:\n\n|\n[A-Z]|$)'
        exp_match = re.search(exp_pattern, text, re.IGNORECASE | re.DOTALL)

        if exp_match:
            exp_text = exp_match.group(1)

            # Split into individual positions (look for company names, dates, etc.)
            positions = re.split(r'\n(?=[A-Z][^a-z]*\s*(?:\|.*?\||-.*?-|\d{1,2}/\d{1,2}|\d{4}))', exp_text)

            for pos in positions:
                if len(pos.strip()) > 20:  # Minimum length for a valid position
                    # Try to extract job title, company, and dates
                    lines = pos.strip().split('\n')

                    position_info = {
                        'title': lines[0].strip() if lines else 'Unknown',
                        'company': 'Unknown',
                        'duration': 'Unknown',
                        'description': pos.strip()
                    }

                    # Look for company and dates in subsequent lines
                    for line in lines[1:]:
                        line = line.strip()
                        if '|' in line or '–' in line or '-' in line:
                            parts = re.split(r'[|–-]', line)
                            if len(parts) >= 2:
                                position_info['company'] = parts[0].strip()
                                position_info['duration'] = parts[1].strip()

                    experience.append(position_info)

        return experience

    def _extract_education(self, text: str) -> List[Dict[str, str]]:
        """Extract education information from resume."""
        education = []

        # Look for education section
        edu_pattern = r'(?:education|academic)(?:.*?\n)(.*?)(?:\n\n|\n[A-Z]|$)'
        edu_match = re.search(edu_pattern, text, re.IGNORECASE | re.DOTALL)

        if edu_match:
            edu_text = edu_match.group(1)

            # Split into individual education entries
            entries = re.split(r'\n(?=[A-Z])', edu_text)

            for entry in entries:
                if len(entry.strip()) > 10:
                    lines = entry.strip().split('\n')

                    edu_info = {
                        'degree': lines[0].strip() if lines else 'Unknown',
                        'institution': 'Unknown',
                        'year': 'Unknown'
                    }

                    # Look for institution and year
                    for line in lines[1:]:
                        line = line.strip()
                        if any(word in line.lower() for word in ['university', 'college', 'institute', 'school']):
                            edu_info['institution'] = line
                        elif re.search(r'\b(19|20)\d{2}\b', line):
                            edu_info['year'] = re.search(r'\b(19|20)\d{2}\b', line).group()

                    education.append(edu_info)

        return education

    def _extract_projects(self, text: str) -> List[Dict[str, str]]:
        """Extract project information from resume."""
        projects = []

        # Look for projects section
        proj_pattern = r'(?:projects?|personal projects?)(?:.*?\n)(.*?)(?:\n\n|\n[A-Z]|$)'
        proj_match = re.search(proj_pattern, text, re.IGNORECASE | re.DOTALL)

        if proj_match:
            proj_text = proj_match.group(1)

            # Split into individual projects
            project_entries = re.split(r'\n(?=[A-Z][^a-z]*:?)', proj_text)

            for proj in project_entries:
                if len(proj.strip()) > 15:
                    lines = proj.strip().split('\n')

                    project_info = {
                        'name': lines[0].strip().rstrip(':'),
                        'description': '\n'.join(lines[1:]) if len(lines) > 1 else 'No description available'
                    }

                    projects.append(project_info)

        return projects

    def _calculate_resume_metrics(self, text: str, skills: List[str], experience: List[Dict]) -> Dict[str, Any]:
        """Calculate various metrics for resume analysis."""
        if HAS_NLTK:
            words = word_tokenize(text.lower())
            filtered_words = [word for word in words if word.isalnum() and word not in self.stop_words]
        else:
            # Simple tokenization
            words = re.findall(r'\b\w+\b', text.lower())
            filtered_words = [word for word in words if len(word) > 2 and word not in self.stop_words]

        word_freq = Counter(filtered_words)

        metrics = {
            'total_words': len(words),
            'unique_words': len(set(filtered_words)),
            'skill_count': len(skills),
            'experience_entries': len(experience),
            'avg_experience_length': sum(len(exp.get('description', '')) for exp in experience) / max(len(experience), 1),
            'readability_score': self._calculate_readability(text),
            'skill_diversity': len(set(skill.lower() for skill in skills)),
            'action_verb_count': self._count_action_verbs(text)
        }

        return metrics

    def _calculate_readability(self, text: str) -> float:
        """Calculate a simple readability score."""
        if HAS_NLTK:
            sentences = sent_tokenize(text)
        else:
            # Simple sentence splitting
            sentences = re.split(r'[.!?]+', text)
            sentences = [s.strip() for s in sentences if s.strip()]

        words = text.split()

        if not sentences:
            return 0.0

        avg_words_per_sentence = len(words) / len(sentences)
        # Simple readability score (lower is easier to read)
        return avg_words_per_sentence

    def _count_action_verbs(self, text: str) -> int:
        """Count action verbs in the resume."""
        action_verbs = [
            'achieved', 'improved', 'managed', 'created', 'developed', 'implemented',
            'designed', 'led', 'coordinated', 'organized', 'analyzed', 'optimized',
            'increased', 'reduced', 'enhanced', 'delivered', 'launched', 'built'
        ]

        text_lower = text.lower()
        count = sum(1 for verb in action_verbs if verb in text_lower)

        return count

    def analyze_resume_for_interview(self, parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze resume content specifically for interview preparation.

        Args:
            parsed_resume: Parsed resume data from parse_resume()

        Returns:
            Interview-focused analysis
        """
        skills = parsed_resume.get('skills', [])
        experience = parsed_resume.get('experience', [])
        education = parsed_resume.get('education', [])
        metrics = parsed_resume.get('metrics', {})

        analysis = {
            'strengths': self._identify_strengths(skills, experience, metrics),
            'weaknesses': self._identify_weaknesses(skills, experience, metrics),
            'recommended_questions': self._generate_recommended_questions(skills, experience),
            'skill_gaps': self._identify_skill_gaps(skills),
            'experience_level': self._assess_experience_level(experience),
            'interview_tips': self._generate_interview_tips(parsed_resume)
        }

        return analysis

    def _identify_strengths(self, skills: List[str], experience: List[Dict], metrics: Dict) -> List[str]:
        """Identify resume strengths for interview preparation."""
        strengths = []

        if metrics.get('skill_count', 0) > 10:
            strengths.append("Strong technical skill set with diverse competencies")

        if metrics.get('experience_entries', 0) >= 3:
            strengths.append("Solid work experience with multiple roles")

        if metrics.get('action_verb_count', 0) > 5:
            strengths.append("Effective use of action verbs demonstrating achievements")

        # Check for specific valuable skills
        valuable_skills = ['Python', 'Java', 'AWS', 'Machine Learning', 'Leadership']
        found_valuable = [skill for skill in skills if skill in valuable_skills]
        if found_valuable:
            strengths.append(f"Valuable skills: {', '.join(found_valuable)}")

        return strengths

    def _identify_weaknesses(self, skills: List[str], experience: List[Dict], metrics: Dict) -> List[str]:
        """Identify potential weaknesses in the resume."""
        weaknesses = []

        if metrics.get('skill_count', 0) < 5:
            weaknesses.append("Limited technical skills listed")

        if metrics.get('experience_entries', 0) < 2:
            weaknesses.append("Limited work experience")

        if metrics.get('readability_score', 0) > 25:
            weaknesses.append("Resume may be too complex or dense")

        if not any('leadership' in exp.get('description', '').lower() for exp in experience):
            weaknesses.append("Limited evidence of leadership experience")

        return weaknesses

    def _generate_recommended_questions(self, skills: List[str], experience: List[Dict]) -> List[str]:
        """Generate interview questions based on resume content."""
        questions = []

        # Technical questions based on skills
        if any(skill.lower() in ['python', 'java', 'javascript'] for skill in skills):
            questions.append("Tell me about a challenging coding problem you solved")

        if 'leadership' in [s.lower() for s in skills]:
            questions.append("Describe a time when you led a team through a difficult project")

        # Experience-based questions
        if experience:
            questions.append("Tell me about your most significant achievement in your current/most recent role")

        # General questions
        questions.extend([
            "What are your greatest strengths and how do they relate to this role?",
            "Tell me about a time you had to learn something new quickly",
            "How do you handle constructive criticism?"
        ])

        return questions[:5]  # Return top 5 questions

    def _identify_skill_gaps(self, skills: List[str]) -> List[str]:
        """Identify potential skill gaps based on common requirements."""
        common_skills = [
            'python', 'sql', 'aws', 'docker', 'git', 'agile', 'scrum',
            'machine learning', 'data analysis', 'communication'
        ]

        found_skills = set(skill.lower() for skill in skills)
        missing_skills = [skill for skill in common_skills if skill not in found_skills]

        return missing_skills[:5]  # Return top 5 gaps

    def _assess_experience_level(self, experience: List[Dict]) -> str:
        """Assess the candidate's experience level."""
        exp_count = len(experience)

        if exp_count == 0:
            return "Entry Level"
        elif exp_count <= 2:
            return "Early Career"
        elif exp_count <= 5:
            return "Mid Level"
        else:
            return "Senior Level"

    def _generate_interview_tips(self, parsed_resume: Dict[str, Any]) -> List[str]:
        """Generate personalized interview tips based on resume."""
        tips = []

        skills = parsed_resume.get('skills', [])
        experience = parsed_resume.get('experience', [])

        if skills:
            tips.append(f"Be prepared to discuss your experience with: {', '.join(skills[:3])}")

        if experience:
            tips.append("Prepare specific examples from your work experience using the STAR method")

        tips.extend([
            "Research the company and tailor your responses to their values",
            "Prepare thoughtful questions to ask the interviewer",
            "Practice your responses to common behavioral questions"
        ])

        return tips