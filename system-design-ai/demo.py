from ai_engine import SystemDesignInterviewer
import time

def test_ollama_connection():
    """Test Ollama connection and basic functionality"""
    print("🎯 AI System Design Interview Simulator - Demo")
    print("=" * 50)
    
    # Initialize interviewer
    interviewer = SystemDesignInterviewer()
    
    # Test connection
    print("🔌 Testing Ollama connection...")
    status = interviewer.check_ollama_status()
    
    if not status['connected']:
        print(f"❌ Cannot connect to Ollama at {status['host']}")
        print(f"Looking for model: {status['current_model']}")
        print("\n🛠️ Setup Steps:")
        print("1. Install Ollama: https://ollama.ai")
        print("2. Start Ollama: ollama serve")
        print("3. Pull model: ollama pull llama3:8b")
        return False
    
    print(f"✅ Connected to Ollama successfully!")
    print(f"📍 Host: {status['host']}")
    print(f"🤖 Model: {status['current_model']}")
    
    if status['available_models']:
        print(f"📚 Available models: {', '.join(status['available_models'])}")
    
    return True

def demo_interview_flow():
    """Demonstrate the complete interview flow"""
    
    if not test_ollama_connection():
        return
    
    print("\n" + "="*50)
    print("🎬 DEMO: Complete Interview Flow")
    print("="*50)
    
    interviewer = SystemDesignInterviewer()
    
    # 1. Generate Question
    print("\n📝 Step 1: AI Generates Interview Question")
    print("-" * 40)
    print("🤖 AI Interviewer is thinking...")
    
    question = interviewer.generate_interview_question("intermediate", "web_services")
    print("\n🎤 AI INTERVIEWER:")
    print(question)
    
    # 2. Simulate Candidate Response
    print("\n✍️ Step 2: Candidate Provides Solution")
    print("-" * 40)
    
    sample_response = """
    Let me start by clarifying the requirements:

    FUNCTIONAL REQUIREMENTS:
    - Shorten long URLs to 6-8 character codes
    - Redirect short URLs to original URLs  
    - Custom aliases support
    - Expiration time for URLs
    - Basic analytics (click counts)

    NON-FUNCTIONAL REQUIREMENTS:
    - 100M URLs shortened per day
    - 10:1 read/write ratio (1B redirects/day)
    - < 100ms latency for redirects
    - 99.9% availability

    HIGH-LEVEL ARCHITECTURE:
    1. Load Balancer (NGINX)
    2. API Gateway 
    3. URL Shortening Service (Node.js/Python)
    4. Cache Layer (Redis)
    5. Database (PostgreSQL with read replicas)
    6. Analytics Service
    7. CDN for static assets

    DATABASE DESIGN:
    - urls table: id, original_url, short_code, user_id, created_at, expires_at, click_count
    - Use Base62 encoding for short codes
    - Database sharding by short_code hash

    API DESIGN:
    - POST /shorten - create short URL
    - GET /{code} - redirect to original URL
    - GET /analytics/{code} - get URL statistics

    SCALABILITY:
    - Horizontal scaling of API servers
    - Database read replicas for redirects
    - Redis caching for popular URLs (80/20 rule)
    - CDN for global distribution

    RELIABILITY:
    - Database replication across regions
    - Circuit breakers for external calls
    - Rate limiting to prevent abuse
    - Monitoring and alerting
    """
    
    print("👤 CANDIDATE RESPONSE:")
    print(sample_response)
    
    # 3. AI Evaluation
    print("\n🎯 Step 3: AI Evaluates the Response")
    print("-" * 40)
    print("🤖 AI is carefully analyzing the solution...")
    
    evaluation = interviewer.evaluate_design_response(question, sample_response)
    print("\n📊 AI EVALUATION:")
    print(evaluation)
    
    # 4. Follow-up Questions
    print("\n❓ Step 4: AI Generates Follow-up Questions")
    print("-" * 40)
    print("🤖 Generating deeper questions...")
    
    follow_ups = interviewer.generate_follow_up(question, sample_response)
    print("\n🎯 FOLLOW-UP QUESTIONS:")
    print(follow_ups)
    
    print("\n" + "="*50)
    print("✅ DEMO COMPLETE!")
    print("🚀 Ready to run: streamlit run app.py")
    print("="*50)

def quick_test():
    """Quick functionality test"""
    print("🧪 Quick Test Mode")
    print("-" * 20)
    
    interviewer = SystemDesignInterviewer()
    
    # Test basic generation
    print("Testing basic AI generation...")
    test_prompt = "Design a simple chat application"
    response = interviewer.client.generate(
        f"Briefly explain how to {test_prompt.lower()}",
        "You are a helpful system design expert.",
        temperature=0.3
    )
    
    print(f"✅ AI Response Preview: {response[:200]}...")
    print("🎉 Basic functionality working!")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        quick_test()
    elif len(sys.argv) > 1 and sys.argv[1] == "test":
        test_ollama_connection()
    else:
        demo_interview_flow()