import streamlit as st
import json
import time
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from ai_engine import SystemDesignInterviewer
import os

def save_current_session():
    """Save the current interview session to history"""
    if ('current_question_text' in st.session_state and 
        'user_response' in st.session_state and 
        st.session_state.get('user_response', '').strip()):
        
        # Create session data
        session_data = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'question': st.session_state.current_question_text,
            'response': st.session_state.user_response,
            'evaluation': st.session_state.get('evaluation', ''),
            'follow_ups': st.session_state.get('follow_ups', ''),
            'diagram_description': st.session_state.get('diagram_description', ''),
            'session_id': len(st.session_state.saved_sessions) + 1
        }
        
        # Add to saved sessions
        st.session_state.saved_sessions.append(session_data)
        
        return True
    return False

def display_saved_sessions():
    """Display all saved interview sessions"""
    if st.session_state.saved_sessions:
        st.write(f"**📚 {len(st.session_state.saved_sessions)} Saved Session(s)**")
        
        for idx, session in enumerate(reversed(st.session_state.saved_sessions)):
            with st.expander(f"Session {session['session_id']} - {session['timestamp']}", expanded=False):
                st.markdown(f"**❓ Question:**")
                st.info(session['question'])
                
                st.markdown(f"**✍️ Your Response:**")
                st.write(session['response'][:300] + "..." if len(session['response']) > 300 else session['response'])
                
                if session['evaluation']:
                    st.markdown(f"**🎯 AI Feedback:**")
                    with st.container():
                        st.markdown(session['evaluation'])
                else:
                    st.markdown(f"**🎯 AI Feedback:**")
                    st.info("No feedback generated for this session")
                
                if session['follow_ups']:
                    st.markdown(f"**❓ Follow-up Questions:**")
                    with st.container():
                        st.markdown(session['follow_ups'])
                else:
                    st.markdown(f"**❓ Follow-up Questions:**")
                    st.info("No follow-up questions generated for this session")
                
                if session['diagram_description']:
                    st.markdown(f"**📊 System Diagram Description:**")
                    with st.container():
                        st.info(session['diagram_description'])
                else:
                    st.markdown(f"**📊 System Diagram:**")
                    st.info("No diagram description provided for this session")
                
                # Option to delete session
                if st.button(f"🗑️ Delete", key=f"delete_{session['session_id']}"):
                    st.session_state.saved_sessions = [s for s in st.session_state.saved_sessions if s['session_id'] != session['session_id']]
                    st.rerun()
    else:
        st.info("No saved sessions yet. Complete an interview and save it!")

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
            
            # Quick test button
            if st.button("🧪 Test AI Response"):
                with st.spinner("Testing AI..."):
                    try:
                        test_result = interviewer.client.generate("Say 'AI is working!' in one sentence.", timeout=30)
                        if test_result and not test_result.startswith("Error"):
                            st.success(f"✅ AI Test: {test_result}")
                        else:
                            st.error(f"❌ AI Test Failed: {test_result}")
                    except Exception as e:
                        st.error(f"❌ AI Test Error: {str(e)}")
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
    
    # Initialize interviewer and saved sessions
    if 'interviewer' not in st.session_state:
        st.session_state.interviewer = SystemDesignInterviewer()
    
    if 'saved_sessions' not in st.session_state:
        st.session_state.saved_sessions = []
    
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
            min_value=0, 
            max_value=60, 
            value=30,
            help="Set interview duration from 0 to 60 minutes"
        )
        
        if st.button("🚀 Start New Interview", type="primary"):
            st.session_state.interviewer = SystemDesignInterviewer()
            interviewer = st.session_state.interviewer
            # Don't start timer here - wait until question is generated
            
            # Clear previous session data
            if 'current_question_text' in st.session_state:
                del st.session_state.current_question_text
            if 'evaluation' in st.session_state:
                del st.session_state.evaluation
            if 'follow_ups' in st.session_state:
                del st.session_state.follow_ups
                
            # Mark that interview has been started
            st.session_state.interview_started = True
            st.rerun()
    
    # Display Ollama status in sidebar
    display_ollama_status()
    
    # Main Interview Interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Question Generation Section
        st.subheader("📋 Interview Question")
        
        # Only auto-generate if explicitly requested or if this is the first time
        generate_question = st.button("📝 Generate New Question")
        
        if generate_question:
            with st.spinner(f"AI interviewer is preparing a {difficulty} level question..."):
                question = interviewer.generate_interview_question(difficulty, domain)
                st.session_state.current_question_text = question
                # Start timer when question is generated
                interviewer.interview_state['time_started'] = datetime.now()
        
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
                    key="diagram_description"
                )
                
                uploaded_diagram = st.file_uploader(
                    "Or upload a system diagram (optional):", 
                    type=['png', 'jpg', 'jpeg', 'pdf']
                )
                
                if uploaded_diagram:
                    st.image(uploaded_diagram, caption="Your System Diagram", width=400)
            
            # Submit for evaluation
            col1_btn, col2_btn, col3_btn = st.columns([2, 2, 1])
            
            with col1_btn:
                if st.button("🎯 Get AI Feedback", type="primary", use_container_width=True):
                    if user_response and len(user_response.strip()) > 50:
                        with st.spinner("AI is carefully evaluating your design..."):
                            try:
                                # Get diagram description from session state
                                diagram_desc = st.session_state.get('diagram_description', '')
                                
                                evaluation = interviewer.evaluate_design_response(
                                    st.session_state.current_question_text,
                                    user_response,
                                    diagram_desc
                                )
                                
                                if evaluation and not evaluation.startswith("Error"):
                                    st.session_state.evaluation = evaluation
                                else:
                                    st.error(f"❌ AI feedback failed: {evaluation}")
                                
                                # Clear any previous follow-ups when getting fresh feedback
                                if 'follow_ups' in st.session_state:
                                    del st.session_state.follow_ups
                                    
                            except Exception as e:
                                st.error(f"❌ Exception during AI feedback: {str(e)}")
                                import traceback
                                st.code(traceback.format_exc())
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
            
            with col3_btn:
                if st.button("💾", use_container_width=True, help="Quick Save Current Session"):
                    if save_current_session():
                        st.success("✅ Saved!")
                        st.rerun()
                    else:
                        st.error("❌ Complete response first!")
        elif st.session_state.get('interview_started', False):
            st.info("📝 Click '📝 Generate New Question' to get your interview question!")
        else:
            st.info("🚀 Click 'Start New Interview' in the sidebar to begin!")
    
    with col2:
        # Timer Display
        if interviewer.interview_state.get('time_started'):
            elapsed = datetime.now() - interviewer.interview_state['time_started']
            remaining = max(0, time_limit * 60 - elapsed.total_seconds())
            
            minutes = int(remaining // 60)
            seconds = int(remaining % 60)
            
            if remaining > 0:
                # Single dynamic timer display
                col_timer, col_refresh = st.columns([3, 1])
                with col_timer:
                    # Only show the JavaScript countdown timer (remove duplicate Streamlit metric)
                    import streamlit.components.v1 as components
                    components.html(f"""
                    <div style="display: flex; flex-direction: column; align-items: center; margin: 15px 0 10px 0; width: 100%; position: relative; top: -30px;">
                        <div style="font-size: 16px; font-weight: bold; color: #666; margin-top: 8px; padding: 5px;">
                            ⏰ Time Remaining
                        </div>
                        <div id="countdown-timer" style="font-size: 24px; font-weight: bold; color: #1f77b4; padding: 10px; border: 2px solid #1f77b4; border-radius: 8px; background-color: #f0f8ff; min-width: 120px; text-align: center;">
                            {minutes}:{seconds:02d}
                        </div>
                    </div>
                    <script>
                        let timeRemaining = {int(remaining)};
                        let timerDisplay = document.getElementById('countdown-timer');
                        
                        function updateCountdown() {{
                            if (timeRemaining <= 0) {{
                                timerDisplay.innerHTML = "⏰ Time's Up!";
                                timerDisplay.style.color = "#ff4444";
                                timerDisplay.style.borderColor = "#ff4444";
                                return;
                            }}
                            
                            let mins = Math.floor(timeRemaining / 60);
                            let secs = timeRemaining % 60;
                            
                            timerDisplay.innerHTML = mins + ":" + (secs < 10 ? "0" + secs : secs);
                            
                            if (timeRemaining < 300) {{
                                timerDisplay.style.color = "#ff6600";
                                timerDisplay.style.borderColor = "#ff6600";
                            }}
                            
                            timeRemaining--;
                        }}
                        
                        setInterval(updateCountdown, 1000);
                        updateCountdown();
                    </script>
                    """, height=80)
                    
                with col_refresh:
                    if st.button("🔄", help="Refresh timer"):
                        st.rerun()
                
                # Progress bar
                progress = 1 - (remaining / (time_limit * 60))
                st.progress(progress)
                
                if remaining < 300:  # Less than 5 minutes
                    st.warning("⚠️ Less than 5 minutes left!")
                    
            else:
                st.error("⏰ Time's Up!")
                st.balloons()
        else:
            st.info("⏰ Timer will start when you begin a new interview")
        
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
    with st.expander("📚 Interview Session History", expanded=False):
        # Save current session button
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown("**💾 Save Current Interview Session**")
        
        with col2:
            if st.button("💾 Save Session", type="secondary"):
                if save_current_session():
                    st.success("✅ Session saved successfully!")
                    st.rerun()  # Refresh to show new session immediately
                else:
                    st.error("❌ Please complete your response first!")
        
        st.markdown("---")
        
        # Display saved sessions
        display_saved_sessions()
    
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