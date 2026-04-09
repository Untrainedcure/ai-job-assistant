import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

st.set_page_config(page_title="AI Job Assistant", layout="wide")

st.markdown("""
    <style>
    .main-header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; color: white; text-align: center; }
    .result-card { background-color: #1e1f2e; padding: 1.5rem; border-radius: 12px; margin: 1rem 0; border-left: 5px solid #ff4b4b; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header"><h1>🚀 AI Job Assistant for Freshers</h1><p>Personalized help with Career, Jobs, Resume & Applications</p></div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("👤 Your Profile")
    name = st.text_input("Full Name", "Soumyadip")
    location = st.text_input("City", "Kolkata")
    skills = st.text_area("Your Skills", "Basic Python")
    target_role = st.text_input("Target Role", "Python Backend Developer")
    
    if st.button("🚀 Generate Assistance", type="primary"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            st.error("Please add GEMINI_API_KEY in .env file")
        else:
            client = genai.Client(api_key=api_key)
            
            with st.spinner("Generating personalized assistance..."):
                # Career Coach
                career_prompt = f"Give 3 practical weekly actions for {name} from {location} with skills '{skills}' aiming for {target_role}."
                career_response = client.models.generate_content(model="gemini-2.5-flash", contents=career_prompt)

                # Job Researcher
                job_prompt = f"Suggest 2 suitable entry-level job titles for {name} targeting {target_role} with skills {skills}."
                job_response = client.models.generate_content(model="gemini-2.5-flash", contents=job_prompt)

                # Resume Tips
                resume_prompt = f"Create 4 strong ATS-friendly resume bullet points for {target_role}. Skills: {skills}."
                resume_response = client.models.generate_content(model="gemini-2.5-flash", contents=resume_prompt)

                # LinkedIn Message
                message_prompt = f"Write a short professional LinkedIn message for {name} to a recruiter for {target_role} role."
                message_response = client.models.generate_content(model="gemini-2.5-flash", contents=message_prompt)

                st.success("✅ Generated successfully!")

                col1, col2 = st.columns(2)
                with col1:
                    st.subheader("📅 Career Coach")
                    st.markdown(career_response.text)
                    st.subheader("💼 Job Suggestions")
                    st.markdown(job_response.text)

                with col2:
                    st.subheader("📄 Resume Tips")
                    st.markdown(resume_response.text)
                    st.subheader("✉️ LinkedIn Message")
                    st.markdown(message_response.text)
                    st.text_area("Copy Message", message_response.text, height=150)

st.caption("Built by Soumyadip • Using Google Gemini 2.5 Flash")