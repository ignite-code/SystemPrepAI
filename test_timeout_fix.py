#!/usr/bin/env python3
"""
Quick test script to verify timeout fixes
"""
from ai_engine import SystemDesignInterviewer

def test_timeout_fixes():
    print("🧪 Testing Timeout Fixes")
    print("=" * 40)
    
    interviewer = SystemDesignInterviewer()
    
    # Test connection first
    status = interviewer.check_ollama_status()
    print(f"✅ Ollama Status: {'Connected' if status['connected'] else 'Disconnected'}")
    print(f"🤖 Model: {status['current_model']}")
    
    # Test generation capability
    print("\n🔧 Testing quick generation...")
    test_result = interviewer.client.test_generation()
    print(f"✅ Quick Test: {'PASSED' if test_result else 'FAILED'}")
    
    print("\n🎯 Testing follow-up generation (with longer timeout)...")
    sample_question = "Design a URL shortener like bit.ly"
    sample_response = """I would design a URL shortener with these components:
    1. Web servers for handling requests
    2. Database for storing URL mappings  
    3. Cache layer for performance
    4. Load balancer for distribution"""
    
    try:
        follow_up = interviewer.generate_follow_up(sample_question, sample_response)
        if "timed out" not in follow_up and "Error" not in follow_up:
            print("✅ Follow-up generation: SUCCESS")
            print(f"📝 Sample follow-up: {follow_up[:200]}...")
        else:
            print("❌ Follow-up generation: FAILED")
            print(f"Error: {follow_up}")
    except Exception as e:
        print(f"❌ Follow-up generation: EXCEPTION - {e}")
    
    print("\n🎉 Timeout fixes have been applied!")
    print("   - Increased base timeout: 60s → 120s")
    print("   - Follow-up timeout: 180s")  
    print("   - Evaluation timeout: 150s")
    print("   - Better error handling added")

if __name__ == "__main__":
    test_timeout_fixes()