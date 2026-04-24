import streamlit as st
from chatbot import ChatManager
from utils import validate_email, validate_phone, validate_experience
import time

# Page configuration
st.set_page_config(page_title="TalentScout Hiring Assistant", page_icon="🤖", layout="wide")

# Custom CSS for premium look
st.markdown("""
    <style>
    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    .main {
        background-color: #ffffff;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar for configuration and info
with st.sidebar:
    st.title("TalentScout Settings")
    st.success("API Connection Active (via Environment)")
    
    st.divider()
    st.subheader("Candidate Profile")
    if "candidate_data" not in st.session_state:
        st.session_state.candidate_data = {}
    
    if not st.session_state.candidate_data:
        st.write("*No data collected yet.*")
    for key, value in st.session_state.candidate_data.items():
        st.write(f"**{key}:** {value}")

    st.divider()
    if st.button("Generate & Download Report"):
        if len(st.session_state.messages) > 2:
            with st.spinner("Compiling report..."):
                summary = chat_manager.extract_candidate_info(st.session_state.messages)
                report_text = f"TALENT SCOUT - CANDIDATE SCREENING REPORT\n"
                report_text += f"{'='*40}\n\n"
                report_text += summary
                report_text += f"\n\n{'='*40}\n"
                report_text += f"Generated on: {time.strftime('%Y-%m-%d %H:%M:%S')}\n"
                
                st.download_button(
                    label="📥 Click here to Download",
                    data=report_text,
                    file_name=f"candidate_report_{int(time.time())}.txt",
                    mime="text/plain"
                )
        else:
            st.warning("Not enough conversation data to generate a report.")

    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.session_state.candidate_data = {}
        st.rerun()

# Initialize Chat Manager
chat_manager = ChatManager()

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.title("TalentScout Hiring Assistant 🚀")
st.subheader("Automated Tech Screening Powered by Groq")
st.markdown("---")

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("Type your response here..."):
    # Exit keywords
    if prompt.lower() in ["bye", "exit", "quit"]:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        exit_msg = "Thank you for your time! Our recruitment team will review your responses and get back to you soon. Have a great day! 😊"
        st.session_state.messages.append({"role": "assistant", "content": exit_msg})
        with st.chat_message("assistant"):
            st.markdown(exit_msg)
        st.stop()

    # User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant Response
    with st.chat_message("assistant"):
        with st.spinner("TalentScout is thinking..."):
            response = chat_manager.get_response(st.session_state.messages)
            st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})

# Initial Greeting
if not st.session_state.messages:
    initial_greet = "Hello! 👋 I’m your AI Hiring Assistant from TalentScout. I’ll guide you through a quick screening process. To get started, could you please provide your **full name**?"
    st.session_state.messages.append({"role": "assistant", "content": initial_greet})
    with st.chat_message("assistant"):
        st.markdown(initial_greet)
    st.rerun()
