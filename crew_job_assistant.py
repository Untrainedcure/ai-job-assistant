from crewai import Agent, Task, Crew, LLM
import os

# ===================== CONFIG =====================
# Put your real Gemini API key here (never share it)
os.environ["GEMINI_API_KEY"] = "AIzaSyBI5AB1OMT9Ut_ycyQ5R7R8Dc6g6X9kejQ"   

# Create LLM connection
gemini_llm = LLM(
    model="gemini/gemini-2.5-flash", 
    temperature=0.7,
    api_key=os.getenv("GEMINI_API_KEY")
)

print("🚀 AI Job Assistant - 4 Agent Crew is starting...\n")

# ===================== AGENTS =====================

#Agent1 : Career Coach

career_coach = Agent(
    role="Career Coach for Freshers",
    goal="Give practical weekly actions to beginners from India",
    backstory="You are a helpful mentor who has guided many students from Kolkata to get their first tech job.",
    verbose=True,
    llm=gemini_llm
)

#Agent2 : Job Researcher 

job_researcher = Agent(
    role="Indian Job Market Researcher",
    goal="Suggest realistic entry-level Python jobs for freshers",
    backstory="You know the current Indian IT job market very well.",
    verbose=True,
    llm=gemini_llm
)

#Agent3 : Resume Taillor

resume_tailor= Agent(
    role = "Resume Tailoring Expert",
    goal="Improve resume to match job description and pass ATS",
    backstory="You are an expert at making fresher resumes ATS-friendly and highlighting relevant skills.",
    verbose=True,
    llm=gemini_llm

)

#Agent4 : Application Writer  

application_writer=Agent(
    role="Job Application Writer",
    goal="Write personalized cover letters and LinkedIn messages",
    backstory="You write professional, concise and impactful application messages for freshers.",
    verbose=True,
    llm=gemini_llm
)

# ===================== TASKS =====================
#career coach task

task1 = Task(
    description="The user is Soumyadip from Kolkata. He knows only basic Python and wants to become a Python backend developer. "
                "Give him 3 practical, small actions he can start this week.",
    expected_output="A friendly numbered list of 3 actionable steps with short explanation for each.",
    agent=career_coach
)

#Job Researcher task

task2 = Task(
    description="Suggest 2 suitable entry-level job titles for Soumyadip (Kolkata, basic Python, aiming backend).",
    expected_output="List 2 job titles with one short reason for each.",
    agent=job_researcher
)

#Resume Taillor Task

task3=Task(
    description="Assume a sample job description for Junior Python Developer role."
                "Tailor Soumyadip's resume for this role. Highlight basic Python,any small projects, and eagerness to learn.",
    expected_output="Improved resume bullet points or summary section that would look good for this job.",
    agent=resume_tailor
)

#Application Writer Task

task4 = Task(
    description="Write a short, professional LinkedIn connection request message or cold email for Soumyadip "
                "to send to a recruiter for Junior Python Developer role.",
    expected_output="A ready-to-use short message (max 4-5 sentences).",
    agent=application_writer
)

# ===================== CREW =====================

crew = Crew(
    agents=[career_coach, job_researcher, resume_tailor, application_writer],
    tasks=[task1, task2, task3, task4],
    verbose=True
)

# Start the crew
result = crew.kickoff()

print("\n" + "="*80)
print("✅ FINAL OUTPUT FROM AI JOB ASSISTANT:")
print(result)