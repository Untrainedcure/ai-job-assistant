import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv(override=True)

# Page Configuration
st.set_page_config(page_title="AI Job Assistant", layout="wide", initial_sidebar_state="expanded")

# Custom Styling
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .result-card {
        background-color: #1e1f2e;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #ff4b4b;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header"><h1>🚀 AI Job Assistant for Freshers</h1><p>4 AI Tools to Help You Land Your First Tech Job</p></div>', unsafe_allow_html=True)

# Sidebar - Profile Input
with st.sidebar:
    st.header("👤 Your Profile")
    name = st.text_input("Full Name", "Soumyadip")
    location = st.text_input("City", "Kolkata")
    skills = st.text_area("Your Current Skills", "Basic Python", height=80)
    target_role = st.text_input("Target Job Role", "Python Backend Developer")
    
    generate_button = st.button("🚀 Generate Personalized Assistance", type="primary", use_container_width=True)

# Main Area
if generate_button:
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        st.error("❌ GEMINI_API_KEY not found in .env file. Please add your API key.")
    else:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-2.5-flash')
            
            with st.spinner("Generating assistance using AI..."):
                
                # Career Coach
                career_prompt = f"Give 3 practical, small actions this week for {name} from {location} with skills '{skills}' aiming to become a {target_role}."
                career_result = model.generate_content(career_prompt).text

                # Job Researcher
                job_prompt = f"Suggest 2 suitable entry-level job titles for {name} targeting {target_role} with skills {skills}."
                job_result = model.generate_content(job_prompt).text

                # Resume Expert
                resume_prompt = f"Create 4 strong ATS-friendly resume bullet points for a {target_role} role. Current skills: {skills}."
                resume_result = model.generate_content(resume_prompt).text

                # Message Writer
                message_prompt = f"Write a short, natural and professional LinkedIn connection request message for {name} to send to a recruiter for {target_role} role."
                message_result = model.generate_content(message_prompt).text

            st.success("✅ Your personalized assistance is ready!")

            # Display Results in Cards
            col1, col2 = st.columns(2)

            with col1:
                st.markdown('<div class="result-card"><h3>📅 Career Coach Recommendations</h3></div>', unsafe_allow_html=True)
                st.markdown(career_result)

                st.markdown('<div class="result-card"><h3>💼 Job Researcher Suggestions</h3></div>', unsafe_allow_html=True)
                st.markdown(job_result)

            with col2:
                st.markdown('<div class="result-card"><h3>📄 Resume Expert Suggestions</h3></div>', unsafe_allow_html=True)
                st.markdown(resume_result)
                st.download_button("📥 Download Resume Tips", resume_result, file_name="resume_tips.txt")

                st.markdown('<div class="result-card"><h3>✉️ LinkedIn Message</h3></div>', unsafe_allow_html=True)
                st.markdown(message_result)
                st.text_area("Copy this message", message_result, height=180)
                st.download_button("📥 Download LinkedIn Message", message_result, file_name="linkedin_message.txt")

        except Exception as e:
            st.error(f"Error: {str(e)}")
            st.info("Tip: Make sure your Gemini API key is correct in the .env file.")

else:
    st.info("👈 Fill your profile in the sidebar and click **Generate Personalized Assistance**")

st.caption("Built by Soumyadip • Simplified AI Job Assistant using Google Gemini")