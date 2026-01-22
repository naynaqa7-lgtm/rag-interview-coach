# 🎯 RAG Interview Coach

**Your AI-Powered Interview Preparation Assistant**

An intelligent interview assistant powered by Retrieval-Augmented Generation (RAG) technology. Practice interviews, get personalized feedback, and master the art of interview responses with AI coaching. Features a professional, modern web interface designed for career advancement.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.53+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![UI](https://img.shields.io/badge/UI-Professional-orange.svg)](https://streamlit.io)

## ✨ What Makes This Special

- 🤖 **AI-Powered Responses**: Generate professional interview answers using advanced RAG technology
- 📚 **Comprehensive Knowledge Base**: 100+ interview questions with STAR method examples
- 🎨 **Professional Web Interface**: Modern, sleek Streamlit UI with gradient designs, smooth animations, and corporate styling
- 📊 **Response Analysis**: Detailed feedback on your interview answers
- 🎯 **Personalized Coaching**: Tailored advice based on your experience level and industry
- 📄 **Resume Analysis**: AI-powered resume parsing and interview optimization
- 💬 **Interactive Practice**: Command-line and web interfaces for different preferences
- ✨ **Enhanced UX**: Hover effects, professional typography (Google Fonts), and responsive design

## 🚀 Quick Start (5 Minutes)

### Step 1: Prerequisites
- Python 3.8 or higher
- OpenRouter API key ([Get one here](https://openrouter.ai/))

### Step 2: Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd rag_interview_coach

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Setup API Key
Create a `.env` file in the project root:
```bash
# Create .env file
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### Step 4: Launch the Application
```bash
# Web Interface (Recommended)
streamlit run app.py

# OR Command Line Interface
python main.py
```

### Step 5: Start Practicing!
- Open `http://localhost:8501` in your browser
- Set your profile in the sidebar
- Ask interview questions and get AI responses!

## 📋 Detailed Installation Guide

### System Requirements
- **Python**: 3.8, 3.9, 3.10, or 3.11
- **RAM**: Minimum 4GB (8GB recommended)
- **Storage**: 500MB free space
- **Internet**: Required for API calls

### Step-by-Step Installation

#### 1. Clone Repository
```bash
git clone https://github.com/yourusername/rag_interview_coach.git
cd rag_interview_coach
```

#### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv interview_env
interview_env\Scripts\activate

# macOS/Linux
python -m venv interview_env
source interview_env/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Get OpenRouter API Key
1. Visit [OpenRouter.ai](https://openrouter.ai/)
2. Sign up for an account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key

#### 5. Configure Environment
```bash
# Create .env file
touch .env

# Edit .env file with your API key
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxxxxx
```

#### 6. Verify Installation
```bash
# Test the installation
python -c "from src.interview_assistant.assistant import InterviewAssistant; print('✅ Installation successful!')"
```

## 🎯 How to Use

### Web Interface (Recommended)

#### Launch
```bash
streamlit run app.py
```
Then open `http://localhost:8501`

#### Set Up Your Profile
1. **Experience Level**: Entry, Mid, Senior, Executive
2. **Industry**: Technology, Finance, Healthcare, etc.
3. **Target Role**: Software Engineer, Product Manager, etc.
4. **Target Company**: Google, Amazon, etc.

#### Practice Interview Tab
- **Ask Questions**: Type any interview question
- **Get AI Responses**: Receive personalized, context-aware answers
- **Analyze Your Answers**: Get detailed feedback on your responses
- **Random Questions**: Generate surprise practice questions

#### Resume Analysis Tab
- **Resume Upload**: Support for PDF, DOCX, and TXT formats
- **AI-Powered Analysis**: Comprehensive resume parsing and evaluation
- **Skills Extraction**: Automatic identification of technical and soft skills
- **Personalized Questions**: Generate interview questions based on your resume
- **Detailed Feedback**: Resume scoring and improvement recommendations
- **Interview Readiness**: Assessment of your interview preparation level

### 🎨 Professional UI Features

The web interface features a modern, professional design built for career advancement:

#### Design Highlights
- **Modern Typography**: Google Fonts (Inter) for clean, professional text
- **Gradient Backgrounds**: Subtle gradients on cards and buttons for visual depth
- **Smooth Animations**: Hover effects and transitions throughout the interface
- **Corporate Color Scheme**: Professional blue-purple gradient theme
- **Enhanced Cards**: Styled containers with shadows and rounded corners
- **Responsive Layout**: Optimized for both desktop and mobile devices

#### User Experience
- **Intuitive Navigation**: Clean tab-based interface with clear sections
- **Interactive Elements**: Hover animations on buttons and form inputs
- **Professional Branding**: Corporate-style footer and consistent styling
- **Accessibility**: High contrast ratios and readable typography
- **Performance**: Optimized loading with smooth transitions

### Command Line Interface

#### Launch
```bash
python main.py
```

#### Interactive Session
```
❓ Your interview question: Tell me about a time you led a team through a challenge

🔍 Retrieving relevant context...
   📄 Retrieved 3 relevant chunks

🤖 Generating response...

🎯 QUESTION:
   Tell me about a time you led a team through a challenge

🤖 AI RESPONSE:
   [AI-generated response using STAR method]

📊 METADATA:
   Confidence: 0.85
   Context chunks used: 3
```

## 📚 Knowledge Base Content

The system includes comprehensive interview preparation materials:

### 📋 General Interview Questions
- Tell me about yourself
- What are your strengths/weaknesses?
- Why do you want to work here?
- Where do you see yourself in 5 years?

### 🧠 Behavioral Questions (STAR Method)
- Leadership and team management scenarios
- Problem-solving and critical thinking examples
- Communication and influence situations
- Adaptability and growth experiences

### 💻 Technical Questions
- System design and architecture
- Data structures and algorithms
- Database optimization
- Programming concepts

### 🏢 Company-Specific Guides
- FAANG interview preparation
- Startup vs. Enterprise differences
- Industry-specific insights
- Negotiation strategies

## 🔧 Advanced Configuration

### Adding Custom Interview Content
```bash
# Place new .txt files in the data/ directory
# The system automatically loads all .txt files
echo "Your custom interview content" > data/custom_questions.txt
```

### Customizing Response Generation
```python
from src.interview_assistant.assistant import InterviewAssistant

assistant = InterviewAssistant(api_key)

# Customize response parameters
result = assistant.ask_question(
    "Your question here",
    user_profile={
        "experience": "Senior Level",
        "industry": "Technology",
        "role": "Software Engineer"
    }
)
```

### Environment Variables
```bash
# .env file configuration
OPENROUTER_API_KEY=your_api_key_here
DEBUG_MODE=false  # Optional: Enable debug logging
MAX_TOKENS=300    # Optional: Adjust response length
```

## 🛠️ Troubleshooting

### Common Issues

#### "Module not found" errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

#### API Key Issues
```bash
# Verify your .env file
cat .env

# Test API connection
python -c "
import requests
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')
response = requests.post('https://openrouter.ai/api/v1/chat/completions',
    headers={'Authorization': f'Bearer {api_key}'},
    json={'model': 'openai/gpt-3.5-turbo', 'messages': [{'role': 'user', 'content': 'test'}]})
print('API Status:', response.status_code)
"
```

#### Web Interface Won't Load
```bash
# Clear Streamlit cache
streamlit cache clear

# Try different port
streamlit run app.py --server.port 8502
```

#### Slow Responses
- Check your internet connection
- Try a different model in the code
- Reduce context length in retriever.py

### Performance Optimization
```python
# In src/retrieval/retriever.py, reduce context length
combined_context = "\n\n".join(context_parts[:1500])  # Limit to 1500 chars
```

## 📊 API Usage & Costs

- **Provider**: OpenRouter.ai
- **Model**: GPT-3.5-turbo (free tier available)
- **Cost**: ~$0.002 per 1K tokens
- **Rate Limits**: Depends on your OpenRouter plan

### Monitoring Usage
```python
# Check response metadata
result = assistant.ask_question("Your question")
print(f"Tokens used: {result.get('usage', 'N/A')}")
print(f"Cost estimate: ${result.get('cost', 0):.4f}")
```

## 🤝 Contributing

### Development Setup
```bash
# Fork and clone
git clone https://github.com/yourusername/rag_interview_coach.git
cd rag_interview_coach

# Create feature branch
git checkout -b feature/your-feature-name

# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/
```

### Adding New Features
1. **Data Sources**: Add new interview content to `data/` directory
2. **Question Categories**: Update question bank in `app.py`
3. **Models**: Modify `src/generation/generator.py`
4. **UI Components**: Update `app.py` for new web features

### Code Standards
- Follow PEP 8 style guidelines
- Add docstrings to all functions
- Write unit tests for new features
- Update README for new functionality

## 📈 Roadmap

### Phase 1 (Current)
- ✅ Web interface with Streamlit
- ✅ Comprehensive knowledge base
- ✅ Response analysis and feedback
- ✅ Multiple interface options
- ✅ Resume parsing and analysis

### Phase 2 (Upcoming)
- 🔄 Voice-based interview practice
- 🔄 Multi-language support
- 🔄 Interview performance analytics

### Phase 3 (Future)
- 📅 Integration with job boards
- 📅 Collaborative practice sessions
- 📅 Company-specific question banks
- 📅 Advanced AI coaching features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Streamlit** for the beautiful web interface framework
- **OpenRouter** for AI model access
- **FAISS** for efficient vector search
- **SentenceTransformers** for text embeddings
- **LangChain** for RAG pipeline framework
- **Google Fonts** for professional typography
- **CSS Animations** for enhanced user experience

## 🎉 Recent Updates

### v1.1.0 - Professional UI Enhancement
- ✨ **Modern Design Overhaul**: Complete UI redesign with professional styling
- 🎨 **Enhanced Visual Appeal**: Gradient backgrounds, smooth animations, and corporate theme
- 📱 **Improved User Experience**: Better typography, hover effects, and responsive design
- 🏢 **Corporate Branding**: Professional footer and consistent visual identity
- ⚡ **Performance Optimizations**: Optimized CSS and improved loading experience

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/rag_interview_coach/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/rag_interview_coach/discussions)
- **Documentation**: [Wiki](https://github.com/yourusername/rag_interview_coach/wiki)

---

**Ready to ace your next interview? 🚀**

Experience our professional web interface with `streamlit run app.py` and become interview-ready with style!