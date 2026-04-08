import streamlit as st
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
import datetime

load_dotenv(override=True)

# ================== CUSTOM STYLING ==================
st.set_page_config(page_title="AI Job Assistant", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .agent-card {
        background-color: #1e1f2e;
        padding: 1.8rem;
        border-radius: 15px;
        border-left: 6px solid #ff4b4b;
        margin: 1.2rem 0;
        box-shadow: 0 4px 20px rgba(0,0,0,0.25);
    }
    .stButton>button {
        background: linear-gradient(135deg, #ff4b4b, #ff6b6b);
        color: white;
        font-weight: bold;
        border: none;
        border-radius: 10px;
        height: 3.2rem;
        font-size: 1.1rem;
    }
    .success-box {
        background-color: #1a2a1a;
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid #4ade80;
    }
    </style>
""", unsafe_allow_html=True)

# ================== HEADER ==================
st.markdown("""
    <div class="main-header">
        <h1>🚀 AI Job Assistant for Freshers</h1>
        <p style="font-size: 1.3rem; margin-top: 10px;">Your Personal 4-Agent AI Team to Land Your First Tech Job</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar - Profile
with st.sidebar:
    st.header("👤 Your Profile")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Load Demo Profile"):
            st.session_state.name = "Soumyadip"
            st.session_state.location = "Kolkata"
            st.session_state.skills = "Basic Python, HTML, CSS, Git"
            st.session_state.target_role = "Python Backend Developer"
            st.rerun()

    name = st.text_input("Full Name", value=st.session_state.get("name", "Soumyadip"))
    location = st.text_input("City", value=st.session_state.get("location", "Kolkata"))
    skills = st.text_area("Your Current Skills", value=st.session_state.get("skills", "Basic Python"), height=80)
    target_role = st.text_input("Target Job Role", value=st.session_state.get("target_role", "Python Backend Developer"))

    st.markdown("---")
    run_all = st.button("🚀 Run All 4 AI Agents", type="primary", use_container_width=True)

# Main Content
if "results" not in st.session_state:
    st.session_state.results = {}

if run_all:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("❌ GEMINI_API_KEY not found in .env file. Please add your real key.")
    else:
        progress_bar = st.progress(0)
        status_text = st.empty()

        try:
            # Using Gemini 2.5 Flash as requested
            llm = LLM(model="gemini/gemini-2.5-flash", api_key=api_key, temperature=0.7)

            agents_config = [
                ("career", "📅 Career Coach", "Practical weekly actions", "Encouraging mentor for freshers from Kolkata"),
                ("job", "💼 Job Researcher", "Suggest suitable entry-level jobs", "Expert in Indian fresher IT market"),
                ("resume", "📄 Resume Expert", "Create strong ATS-friendly bullet points", "Resume improvement specialist"),
                ("message", "✉️ Message Writer", "Write professional LinkedIn messages", "Outreach message expert")
            ]

            for i, (key, title, goal, backstory) in enumerate(agents_config):
                status_text.text(f"🤖 Running {title}...")
                progress_bar.progress((i + 1) * 25)

                agent = Agent(role=title, goal=goal, backstory=backstory, llm=llm)

                if key == "career":
                    task_desc = f"Give 3 practical small actions this week for {name} from {location} with skills '{skills}' aiming for {target_role}."
                elif key == "job":
                    task_desc = f"Suggest 2 realistic entry-level job titles for {name} targeting {target_role} with skills {skills}."
                elif key == "resume":
                    task_desc = f"Create 4 strong ATS-friendly resume bullet points for {target_role}. Current skills: {skills}. Make them action-oriented."
                else:
                    task_desc = f"Write a short, natural and professional LinkedIn connection request message for {name} applying for {target_role} role."

                task = Task(description=task_desc, expected_output="Clear, useful and well-formatted output.", agent=agent)

                crew = Crew(agents=[agent], tasks=[task], verbose=False)
                output = crew.kickoff()
                clean_text = output.raw if hasattr(output, 'raw') else str(output)
                
                st.session_state.results[key] = {"title": title, "content": clean_text}

            progress_bar.progress(100)
            status_text.success("✅ All 4 AI Agents completed successfully!")

        except Exception as e:
            st.error(f"Error: {str(e)}")
            st.info("Tip: If you see quota error, wait for tomorrow or try a different API key.")

# ================== DISPLAY RESULTS ==================
if st.session_state.results:
    st.success(f"🎉 Your AI Job Team finished at {datetime.datetime.now().strftime('%I:%M %p')}")

    col1, col2 = st.columns(2)

    for i, (key, data) in enumerate(st.session_state.results.items()):
        container = col1 if i % 2 == 0 else col2
        with container:
            st.markdown(f"""
                <div class="agent-card">
                    <h3>{data['title']}</h3>
                </div>
            """, unsafe_allow_html=True)
            st.markdown(data['content'])

            if key == "message":
                st.download_button("📥 Download LinkedIn Message", data['content'], 
                                 file_name="linkedin_message.txt", use_container_width=True)
            elif key == "resume":
                st.download_button("📥 Download Resume Tips", data['content'], 
                                 file_name="resume_tips.txt", use_container_width=True)

    # Download All Button
    if len(st.session_state.results) == 4:
        all_content = "\n\n".join([f"{'='*60}\n{data['title']}\n{'='*60}\n{data['content']}" for data in st.session_state.results.values()])
        st.download_button("📥 Download All Results", all_content, 
                          file_name=f"AI_Job_Assistant_{name}_{datetime.date.today()}.txt", 
                          type="primary")

else:
    st.info("👈 Fill your profile in the sidebar and click **Run All 4 AI Agents** to get personalized help.")

# Footer
st.markdown("---")
st.markdown("""
    <p style="text-align: center; color: #888; padding: 20px;">
        Built with ❤️ by Soumyadip • Multi-Agent AI Project using CrewAI + Gemini 2.5 Flash • April 2026
    </p>
""", unsafe_allow_html=True)