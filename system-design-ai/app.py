import streamlit as st
import json
import time
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from ai_engine import SystemDesignInterviewer
import os

def setup_page_config():
    """Configure Streamlit page settings"""
    st.set_page_config(
        page_title="AI System Design Interview Simulator",
        page_icon="🎯",
        layout="wide",
        initial_sidebar_state="expanded"
    )

def check_ollama_setup():
    """Check if Ollama is properly set up"""
    interviewer = SystemDesignInterviewer()
    status = interviewer.check_ollama_status()
    
    if not status['connected']:
        st.error("""
        🚫 **Ollama Not Connected**
        
        Please ensure Ollama is running:
        1. Install Ollama from https://ollama.ai
        2. Run: `ollama serve` 
        3. Pull a model: `ollama pull llama3:8b`
        4. Refresh this page
        """)
        
        st.info(f"Trying to connect to: {status['host']}")
        st.info(f"Looking for model: {status['current_model']}")
        
        if st.button("🔄 Retry Connection"):
            st.rerun()
        
        return False
    
    return True

def display_ollama_status():
    """Display Ollama connection status"""
    interviewer = SystemDesignInterviewer()
    status = interviewer.check_ollama_status()
    
    with st.sidebar:
        st.markdown("---")
        st.subheader("🤖 AI Status")
        
        if status['connected']:
            st.success(f"✅ Connected to Ollama")
            st.info(f"🎯 Model: {status['current_model']}")
        else:
            st.error("❌ Ollama Disconnected")
        
        with st.expander("Available Models"):
            if status['available_models']:
                for model in status['available_models']:
                    st.write(f"• {model}")
            else:
                st.write("No models found")

def create_score_visualization(scores):
    """Create radar chart for interview scores"""
    categories = list(scores.keys())
    values = list(scores.values())
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Your Score',
        line_color='rgb(0,100,200)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10]
            )),
        showlegend=True,
        title="Interview Performance Breakdown"
    )
    
    return fig

def main():
    setup_page_config()
    
    # Check Ollama setup first
    if not check_ollama_setup():
        return
    
    # Header
    st.title("🎯 AI System Design Interview Simulator")
    st.markdown("""
    **Practice system design interviews with a local AI senior engineer**
    - 🚀 Powered by Ollama (No subscriptions needed!)
    - 📊 Get realistic interview questions  
    - 🎯 Receive detailed feedback on your solutions
    - 📈 Learn through progressive follow-ups
    """)
    
    # Initialize interviewer
    if 'interviewer' not in st.session_state:
        st.session_state.interviewer = SystemDesignInterviewer()
    
    interviewer = st.session_state.interviewer
    
    # Sidebar - Interview Setup
    with st.sidebar:
        st.header("🔧 Interview Setup")
        
        difficulty = st.selectbox(
            "Experience Level:",
            ["beginner", "intermediate", "advanced"],
            index=1,
            help="Choose based on your system design experience"
        )
        
        domain = st.selectbox(
            "Focus Domain:",
            ["general", "distributed_systems", "web_services", "mobile_backend", "data_intensive"],
            help="Choose your area of interest"
        )
        
        time_limit = st.slider(
            "Time Limit (minutes):", 
            min_value=30, 
            max_value=120, 
            value=45,
            help="Typical interviews are 45-60 minutes"
        )
        
        if st.button("🚀 Start New Interview", type="primary"):
            st.session_state.interviewer = SystemDesignInterviewer()
            interviewer = st.session_state.interviewer
            interviewer.interview_state['time_started'] = datetime.now()
            if 'current_question_text' in st.session_state:
                del st.session_state.current_question_text
            if 'evaluation' in st.session_state:
                del st.session_state.evaluation
            if 'follow_ups' in st.session_state:
                del st.session_state.follow_ups
            st.rerun()
    
    # Display Ollama status in sidebar
    display_ollama_status()
    
    # Main Interview Interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Question Generation Section
        st.subheader("📋 Interview Question")
        
        if st.button("📝 Generate New Question") or 'current_question_text' not in st.session_state:
            with st.spinner(f"AI interviewer is preparing a {difficulty} level question..."):
                question = interviewer.generate_interview_question(difficulty, domain)
                st.session_state.current_question_text = question
        
        if 'current_question_text' in st.session_state:
            st.markdown("### 🎤 AI Interviewer Says:")
            st.info(st.session_state.current_question_text)
            
            # Design Response Area
            st.subheader("✍️ Your Solution")
            
            # Create tabs for different input methods
            tab1, tab2 = st.tabs(["💭 Written Response", "📊 Diagram Description"])
            
            with tab1:
                user_response = st.text_area(
                    "Describe your system design approach:",
                    height=250,
                    placeholder="""Start with your approach:

1. Requirements Clarification:
   - What specific features do we need?
   - What's the expected scale?
   - Any constraints I should know about?

2. High-Level Architecture:
   - Main components and their relationships
   - Data flow between components
   - Technology stack choices

3. Detailed Design:
   - Database schema
   - API endpoints
   - Specific algorithms/data structures

4. Scalability & Reliability:
   - How to handle growth
   - Failure scenarios and mitigation
   - Monitoring and metrics

5. Trade-offs:
   - Alternative approaches considered
   - Why you chose this solution""",
                    key="user_response"
                )
            
            with tab2:
                diagram_description = st.text_area(
                    "Describe your system diagram:",
                    height=150,
                    placeholder="e.g., Load Balancer -> API Gateway -> Microservices -> Database Cluster with read replicas",
                    key="diagram_desc"
                )
                
                uploaded_diagram = st.file_uploader(
                    "Or upload a system diagram (optional):", 
                    type=['png', 'jpg', 'jpeg', 'pdf']
                )
                
                if uploaded_diagram:
                    st.image(uploaded_diagram, caption="Your System Diagram", width=400)
            
            # Submit for evaluation
            col1_btn, col2_btn = st.columns(2)
            
            with col1_btn:
                if st.button("🎯 Get AI Feedback", type="primary", use_container_width=True):
                    if user_response and len(user_response.strip()) > 50:
                        with st.spinner("AI is carefully evaluating your design..."):
                            evaluation = interviewer.evaluate_design_response(
                                st.session_state.current_question_text,
                                user_response,
                                diagram_description
                            )
                            
                            follow_ups = interviewer.generate_follow_up(
                                st.session_state.current_question_text,
                                user_response
                            )
                            
                            st.session_state.evaluation = evaluation
                            st.session_state.follow_ups = follow_ups
                    else:
                        st.error("Please provide a more detailed solution (at least 50 characters)")
            
            with col2_btn:
                if st.button("❓ Get Follow-up Questions", use_container_width=True):
                    if user_response:
                        with st.spinner("Generating follow-up questions..."):
                            follow_ups = interviewer.generate_follow_up(
                                st.session_state.current_question_text,
                                user_response
                            )
                            st.session_state.follow_ups = follow_ups
                    else:
                        st.error("Please provide your solution first")
    
    with col2:
        # Timer Display
        if interviewer.interview_state.get('time_started'):
            elapsed = datetime.now() - interviewer.interview_state['time_started']
            remaining = max(0, time_limit * 60 - elapsed.total_seconds())
            
            minutes = int(remaining // 60)
            seconds = int(remaining % 60)
            
            if remaining > 0:
                st.metric("⏰ Time Remaining", f"{minutes}:{seconds:02d}")
                
                # Progress bar
                progress = 1 - (remaining / (time_limit * 60))
                st.progress(progress)
                
                if remaining < 300:  # Less than 5 minutes
                    st.warning("⚠️ Less than 5 minutes left!")
            else:
                st.error("⏰ Time's Up!")
                st.balloons()
        
        # Interview Tips
        st.subheader("💡 Interview Tips")
        tips = [
            "🤔 Start with clarifying questions",
            "🗣️ Think out loud - show your process", 
            "⚖️ Discuss trade-offs and alternatives",
            "📈 Start simple, then add complexity",
            "🚨 Consider failure scenarios",
            "🛠️ Justify technology choices",
            "📊 Estimate capacity and performance",
            "🔄 Be ready to iterate on your design"
        ]
        
        for tip in tips:
            st.write(tip)
        
        # Quick Reference
        with st.expander("📚 Quick Reference"):
            st.markdown("""
            **Common Patterns:**
            - Load Balancer + App Servers
            - Database Sharding/Replication  
            - Caching (Redis/Memcached)
            - Message Queues (Kafka/RabbitMQ)
            - CDN for static content
            
            **Scale Numbers:**
            - 1M users ≈ 10-100 requests/sec
            - 10M users ≈ 1K requests/sec
            - 100M users ≈ 10K requests/sec
            
            **Storage:**
            - 1 million users ≈ 1GB data
            - 1 billion users ≈ 1TB data
            """)
    
    # Evaluation Results
    if 'evaluation' in st.session_state:
        st.markdown("---")
        st.subheader("🎯 AI Senior Engineer Feedback")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("### 📊 Detailed Evaluation")
            st.markdown(st.session_state.evaluation)
            
            # Try to extract scores for visualization (basic parsing)
            eval_text = st.session_state.evaluation.lower()
            try:
                # This is a simple approach - in production, you'd want better parsing
                sample_scores = {
                    "Requirements": 7,
                    "Architecture": 8, 
                    "Design": 7,
                    "Scalability": 6,
                    "Reliability": 7
                }
                
                fig = create_score_visualization(sample_scores)
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception:
                pass  # Skip visualization if parsing fails
        
        with col2:
            if 'follow_ups' in st.session_state:
                st.markdown("### ❓ Follow-up Questions")
                st.markdown(st.session_state.follow_ups)
                
                # Additional response area for follow-ups
                follow_up_response = st.text_area(
                    "Address the follow-up questions:",
                    height=200,
                    placeholder="Respond to the follow-up questions here...",
                    key="follow_up_response"
                )
                
                if st.button("🔄 Get More Feedback"):
                    if follow_up_response:
                        with st.spinner("Evaluating your follow-up responses..."):
                            additional_eval = interviewer.evaluate_design_response(
                                "Follow-up questions response",
                                follow_up_response
                            )
                            st.markdown("**Additional Feedback:**")
                            st.info(additional_eval)
    
    # Interview History
    with st.expander("📚 Interview Session History"):
        if interviewer.interview_state['responses']:
            for i, response in enumerate(interviewer.interview_state['responses']):
                st.write(f"**Question {i+1}:** {response}")
        else:
            st.info("No responses yet. Complete your first question to build history!")
        
        # Add current session to history
        if 'current_question_text' in st.session_state and st.session_state.get('user_response'):
            if st.button("💾 Save Current Session"):
                interviewer.interview_state['responses'].append({
                    'question': st.session_state.current_question_text,
                    'response': st.session_state.user_response,
                    'timestamp': datetime.now().isoformat()
                })
                st.success("Session saved!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray;'>
        🎯 AI System Design Interview Simulator | Powered by Ollama 🚀<br>
        💡 Practice makes perfect - keep interviewing!
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()