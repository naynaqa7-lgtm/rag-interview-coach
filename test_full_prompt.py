#!/usr/bin/env python3
"""
Test API call with the actual prompt
"""

from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENROUTER_API_KEY')

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

# Build the same prompt
context = """# Sample Interview Questions and Answers

## Common Interview Questions

### Tell Me About Yourself
A strong response should include:
- Brief professional summary (2-3 sentences)
- Key achievements and skills
- Why you're interested in the role/company
- Keep it to 1-2 minutes when speaking

### What Are Your Strengths?
Focus on 2-3 key strengths with specific examples:
- Problem-solving: "I excel at breaking down complex issues..."
- Leadership: "I enjoy mentoring team members..."
- Communication: "I pride myself on clear, concise explanations..."

### What Are Your Weaknesses?
Choose a real weakness but show how you're improving:
- "I used to struggle with public speaking, but I've been taking courses..."
- "I tend to be too detail-oriented, but I've learned to prioritize..."
- Always end on a positive note about growth

### Why Do You Want to Work Here?
Research the company and connect your goals:
- Company culture and values alignment
- Specific projects or opportunities that excite you
- How your skills match their needs
- Long-term career growth potential

### Where Do You See Yourself in 5 Years?
Show ambition but realism:
- Career progression within the company
- Skill development and leadership roles
- Continued contribution to the field
- Avoid sounding like you'll leave immediately

### Why Did You Leave Your Last Job?
Be honest but positive:
- Seeking new challenges/growth opportunities
- Company restructuring/layoffs (if applicable)
- Better alignment with career goals
- Never speak negatively about previous employers

## Behavioral Questions (STAR Method)

### STAR Method Structure:
- Situation: Set the context
- Task: Explain your responsibility
- Action: Describe what you did
- Result: Share the outcome

### Example STAR Response:
"Situation: In my previous role, our team was facing a tight deadline on a critical project.
Task: I was responsible for coordinating the final testing phase.
Action: I organized daily stand-up meetings, delegated tasks based on team strengths, and implemented a tracking system to monitor progress.
Result: We completed the project 2 days early, with zero defects, and received positive feedback from stakeholders."

## Technical Questions

### Problem-Solving Questions:
- Walk through your thought process
- Ask clarifying questions
- Explain your approach step-by-step
- Discuss trade-offs and alternatives

### System Design Questions:
- Start with requirements clarification
- Consider scale, performance, reliability
- Discuss technology choices and rationale
- Address potential bottlenecks

## Questions to Ask the Interviewer

### Good Questions:
- "Can you tell me more about the team I'd be working with?"
- "What are the biggest challenges facing this role right now?"
- "How does success look like in this position after 6 months?"
- "Can you describe the company culture?"
- "What opportunities are there for professional development?"

### Avoid These:
- Questions about salary/benefits (wait for offer)
- Questions easily answered by company website
- Overly personal questions about the interviewer"""

question = "Tell me about yourself"
prompt = f"""
You are an expert interview coach. Use the following context to provide a comprehensive answer to the interview question.

Context:
{context}

Question: {question}

Provide a detailed, professional response:
"""

print(f"Prompt length: {len(prompt)} characters")

try:
    response = client.chat.completions.create(
        model="anthropic/claude-3-haiku:beta",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500,
        temperature=0.7,
        timeout=30
    )
    print("Success!")
    print("Response:", response.choices[0].message.content.strip()[:200] + "...")
except Exception as e:
    print(f"Error: {e}")