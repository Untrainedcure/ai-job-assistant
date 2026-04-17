# 🚀 AI Job Assistant for Freshers

A smart **Multi-Agent AI System** that helps freshers with job hunting using 4 specialized AI agents.

It provides personalized career advice, job suggestions, resume improvements, and LinkedIn messages.

## ✨ Key Features

- 4 Specialized AI Agents powered by Google Gemini 2.5 Flash
- Personalized Weekly Action Plan
- Suitable Entry-Level Job Suggestions
- ATS-friendly Resume Bullet Points
- Ready-to-send Professional LinkedIn Message
- Beautiful and Modern Streamlit Web Interface
- Download options for outputs

## 🛠️ Tech Stack

- **Language**: Python
- **AI Framework**: CrewAI (Multi-Agent System)
- **LLM**: Google Gemini 2.5 Flash
- **Frontend**: Streamlit
- **Environment Management**: dotenv

## 🚀 How to Run Locally

1. Open the project folder in VS Code
2. Activate virtual environment:
   ```bash
   venv\Scripts\activate
3.Install required packages: 
   pip install -r requirements.txt
4.Make sure your .env file contains your      Gemini API key:
  GEMINI_API_KEY=your_actual_api_key_here
5.Run the application:
  streamlit run src/app.py