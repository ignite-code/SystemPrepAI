import requests
import json
import os
from typing import Dict, List, Optional
from dotenv import load_dotenv

load_dotenv()

class OllamaClient:
    def __init__(self, host: str = None, model: str = None):
        self.host = host or os.getenv('OLLAMA_HOST', 'http://localhost:11434')
        self.model = model or os.getenv('OLLAMA_MODEL', 'llama3:8b')
        self.session = requests.Session()
    
    def generate(self, prompt: str, system_prompt: str = "", temperature: float = 0.7, timeout: int = 120) -> str:
        """Generate response using Ollama API"""
        url = f"{self.host}/api/generate"
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "system": system_prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "top_p": 0.9,
                "top_k": 40
            }
        }
        
        try:
            response = self.session.post(url, json=payload, timeout=timeout)
            response.raise_for_status()
            
            result = response.json()
            return result.get('response', '')
            
        except requests.exceptions.Timeout:
            return f"Request timed out after {timeout} seconds. Please try again or check your Ollama service."
        except requests.exceptions.ConnectionError:
            return "Cannot connect to Ollama. Please ensure Ollama service is running (ollama serve)."
        except requests.exceptions.RequestException as e:
            return f"Error connecting to Ollama: {str(e)}"
        except json.JSONDecodeError:
            return "Error: Invalid response from Ollama"
    
    def check_connection(self) -> bool:
        """Check if Ollama is running and model is available"""
        try:
            # Check if Ollama is running with shorter timeout
            response = self.session.get(f"{self.host}/api/tags", timeout=10)
            response.raise_for_status()
            
            # Check if our model is available
            models = response.json().get('models', [])
            model_names = [model['name'] for model in models]
            
            return any(self.model in name for name in model_names)
            
        except:
            return False
    
    def test_generation(self) -> bool:
        """Quick test to see if model can generate responses"""
        try:
            test_response = self.generate("Say 'OK' if you can respond.", timeout=30)
            return 'OK' in test_response or 'ok' in test_response.lower()
        except:
            return False
    
    def list_models(self) -> List[str]:
        """List available models in Ollama"""
        try:
            response = self.session.get(f"{self.host}/api/tags", timeout=5)
            response.raise_for_status()
            
            models = response.json().get('models', [])
            return [model['name'] for model in models]
            
        except:
            return []

class SystemDesignInterviewer:
    def __init__(self):
        self.client = OllamaClient()
        self.interview_state = {
            'current_question': 0,
            'responses': [],
            'follow_ups': [],
            'diagram_submissions': [],
            'time_started': None
        }
        
        self.system_prompt = """You are a senior software engineer conducting system design interviews at a top tech company. You have 10+ years of experience in distributed systems, scalable architecture, and mentoring junior developers.

Your role as an INTERVIEWER is to:
- Ask clear, specific system design questions
- Listen to the candidate's response
- Provide feedback when explicitly asked
- Generate follow-up questions to probe deeper

CRITICAL: When generating interview questions, provide ONLY the question. Do NOT include sample answers, solutions, or responses. Wait for the candidate to provide their own solution.

Your interviewing style is:
- Professional but friendly
- Thorough and detail-oriented  
- Focused on real-world scenarios
- Encouraging while maintaining high standards
- Always provide constructive feedback ONLY when evaluating responses

When evaluating responses, consider:
1. Requirements gathering and clarification
2. High-level architecture design
3. Detailed component design
4. Scalability and performance
5. Reliability and failure handling
6. Trade-offs and alternatives discussion"""

        self.question_bank = {
            'beginner': [
                "Design a URL shortener like bit.ly",
                "Design a simple chat application", 
                "Design a basic file storage system",
                "Design a parking lot system",
                "Design a library management system"
            ],
            'intermediate': [
                "Design Twitter/X social media platform",
                "Design Netflix video streaming service",
                "Design Uber ride-sharing system", 
                "Design Instagram photo sharing app",
                "Design WhatsApp messaging system",
                "Design a web crawler like Google",
                "Design an online chess game"
            ],
            'advanced': [
                "Design a distributed cache system like Redis",
                "Design a global CDN network", 
                "Design a real-time collaborative document editor like Google Docs",
                "Design a cryptocurrency exchange platform",
                "Design a distributed message queue system",
                "Design a monitoring and alerting system",
                "Design a recommendation system for e-commerce"
            ]
        }
    
    def generate_interview_question(self, difficulty: str = "intermediate", domain: str = "general") -> str:
        """Generate contextual system design question"""
        questions = self.question_bank.get(difficulty, self.question_bank['intermediate'])
        base_question = questions[0]  # For demo, using first question
        
        prompt = f"""You are conducting a system design interview. Generate ONLY the interview question based on: "{base_question}"

Present the question as a senior engineer would ask it, including:
- Clear problem description
- Specific scale requirements (e.g., "100M daily active users", "1TB of data per day")
- Key constraints and expectations

The difficulty level is {difficulty} and domain focus is {domain}.

CRITICAL INSTRUCTIONS:
- Generate ONLY the interviewer's question
- Do NOT provide any answers, solutions, architecture diagrams, or sample responses
- Do NOT include any implementation details or design suggestions
- Do NOT mention specific technologies or approaches
- Stop immediately after presenting the question
- Wait for the candidate to provide their own solution

Example format: "Design a [system] that can handle [scale] with [constraints]. What would be your approach?"

Remember: You are the INTERVIEWER asking the question, NOT providing the solution."""
        
        result = self.client.generate(prompt, self.system_prompt)
        
        # Enhanced post-processing to ensure only question is returned
        # Remove any solution content that might have been generated
        lines = result.split('\n')
        question_lines = []
        solution_keywords = [
            'solution:', 'approach:', 'architecture:', 'components:', 'here\'s how', 
            'you could', 'one way', 'to implement', 'design pattern', 'use case',
            'technology stack', 'database', 'microservices', 'load balancer',
            'here are', 'step 1', 'first, you', 'consider using', 'recommendation',
            'suggested', 'implementation', 'design considerations', 'key components',
            'system components', 'data flow', 'api design', 'scaling strategy'
        ]
        
        for line in lines:
            line = line.strip()
            # Stop if we see solution keywords
            if any(keyword in line.lower() for keyword in solution_keywords):
                break
            # Skip lines that look like answers or solutions
            if line.lower().startswith(('answer:', 'response:', 'design:', 'for this')):
                break
            # Skip lines with bullet points or numbered lists (often solutions)
            if line.startswith(('•', '-', '*')) or (len(line) > 0 and line[0].isdigit() and '.' in line[:3]):
                break
            if line:  # Keep non-empty lines
                question_lines.append(line)
        
        # If we got a clean question, return it; otherwise return first paragraph only
        clean_result = '\n'.join(question_lines)
        if clean_result.strip():
            return clean_result.strip()
        else:
            # Fallback: return first sentence/paragraph if filtering was too aggressive
            first_paragraph = result.split('\n\n')[0].strip()
            return first_paragraph if first_paragraph else result[:200]
    
    def evaluate_design_response(self, question: str, user_response: str, diagram_text: str = "") -> str:
        """AI evaluates the system design response"""
        
        prompt = f"""You are evaluating a system design interview response. 

INTERVIEW QUESTION:
{question}

CANDIDATE'S RESPONSE:
{user_response}

DIAGRAM DESCRIPTION (if provided):
{diagram_text}

Please provide a comprehensive evaluation covering:

1. OVERALL SCORE (1-10 scale)
2. DETAILED BREAKDOWN:
   - Requirements Gathering (1-10): Did they clarify requirements?
   - High-Level Architecture (1-10): Clear system components and data flow?
   - Detailed Design (1-10): Database schema, APIs, technology choices?
   - Scalability (1-10): How well does it handle growth?
   - Reliability (1-10): Failure scenarios, monitoring, redundancy?

3. STRENGTHS: What they did exceptionally well
4. AREAS FOR IMPROVEMENT: Specific gaps to address
5. TECHNICAL DEPTH: Assessment of their technical knowledge
6. NEXT STEPS: What to explore deeper

Be constructive but honest. Provide specific suggestions for improvement. Sound like a senior engineer giving real feedback."""

        return self.client.generate(prompt, self.system_prompt, temperature=0.3, timeout=150)
    
    def generate_follow_up(self, original_question: str, user_response: str, diagram_description: str = "") -> str:
        """Generate intelligent follow-up questions"""
        
        diagram_context = f"\nDIAGRAM DESCRIPTION: {diagram_description}" if diagram_description else ""
        
        prompt = f"""Based on the candidate's system design response, generate 3-4 progressive follow-up questions.

ORIGINAL QUESTION: {original_question}
CANDIDATE'S RESPONSE: {user_response}{diagram_context}

Generate follow-ups that:
1. Dig deeper into their design decisions
2. Challenge them on edge cases and failure scenarios  
3. Explore scalability bottlenecks
4. Test their knowledge of specific technologies mentioned

Make questions progressively more challenging. Start with clarifying questions, then move to complex scenarios.

Format as natural interview questions a senior engineer would ask."""

        # Use longer timeout for complex follow-up generation
        return self.client.generate(prompt, self.system_prompt, temperature=0.5, timeout=180)
    
    def check_ollama_status(self) -> Dict:
        """Check Ollama connection and available models"""
        is_connected = self.client.check_connection()
        available_models = self.client.list_models()
        
        return {
            'connected': is_connected,
            'current_model': self.client.model,
            'available_models': available_models,
            'host': self.client.host
        }