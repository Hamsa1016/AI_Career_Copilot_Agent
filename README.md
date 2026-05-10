# 🤖 AI Career Copilot Agent

An AI-powered Resume Analysis and Career Guidance application built using Python, Streamlit, and Groq LLM.

This application helps students, freshers, and job seekers analyze their resumes, calculate ATS scores, identify missing skills, generate interview questions, create professional AI cover letters, and get personalized learning roadmaps for their dream job roles.

---

# 🚀 Features

## 📄 Resume Analysis
- Resume Summary
- Skills Identification
- Missing Skills Detection
- ATS Score Calculation
- Resume Match Percentage
- Job Readiness Level
- Career Improvement Suggestions
- Better Career Role Recommendations

---

## 🎯 AI Interview Questions
Automatically generates:
- HR Interview Questions
- Technical Questions
- Project-Based Questions

based on the selected job role.

---

## ✉️ AI Cover Letter Generator
Creates a professional AI-generated cover letter using:
- Resume content
- Target job role

---

## 🛣️ Learning Roadmap
Generates a personalized:
- 3-Month Learning Plan
- Skills to Learn
- Projects to Build
- Interview Preparation Tips

---

# 🧠 Technologies Used

- Python
- Streamlit
- Groq LLM API
- pdfplumber
- Regex (`re`)
- dotenv

---

# 🖥️ UI Features

- Modern Streamlit Interface
- Wide Layout
- Tabs Navigation
- Sidebar Information Panel
- Progress Bar Animation
- Toast Notifications
- Expandable Sections
- Download Buttons
- Responsive Layout

---

# 📂 Project Structure

```bash
AI_Career_Copilot_Agent/
│
├── app.py
├── README.md
├── requirements.txt
├── .env
└── sample_resume.pdf
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/AI_Career_Copilot_Agent.git
```

---

## 2️⃣ Navigate to Project Folder

```bash
cd AI_Career_Copilot_Agent
```

---

## 3️⃣ Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
```

---

## 4️⃣ Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## 5️⃣ Install Required Libraries

```bash
pip install streamlit groq python-dotenv pdfplumber
```

---

# 🔑 Setup Groq API Key

Create a `.env` file inside the project folder.

Add your API key:

```env
GROQ_API_KEY=your_api_key_here
```

Get your API Key from:

https://console.groq.com/

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 📊 Functionalities Explained

## 📄 Resume Analysis
The AI analyzes the uploaded resume and provides:

- Resume Summary
- Skills Found
- Missing Skills
- ATS Score
- Resume Match Percentage
- Job Readiness Level
- Career Suggestions

---

## 🎯 Interview Questions
The AI generates role-specific:
- HR Questions
- Technical Questions
- Project-Based Questions

Example:
- Java Developer
- Python Developer
- Data Analyst
- Full Stack Developer

---

## ✉️ AI Cover Letter
Automatically generates professional cover letters tailored to:
- Resume skills
- Selected job role

Includes:
- Introduction
- Skills alignment
- Project highlights
- Career goals

---

## 🛣️ Learning Roadmap
Provides a complete roadmap including:
- Skills to learn
- Weekly learning targets
- Recommended projects
- Interview preparation tips

---

# 📸 Example Workflow

1. Upload Resume PDF
2. Enter Target Job Role
3. Click “Analyze Resume”
4. Explore:
   - Resume Analysis
   - Interview Questions
   - Cover Letter
   - Learning Roadmap

---

# 🔥 Key Highlights

✅ AI-Powered Career Guidance  
✅ ATS Score Analysis  
✅ Resume Skill Matching  
✅ Professional UI Design  
✅ Beginner Friendly  
✅ Real-World AI Project  
✅ Portfolio Ready Project  

---

# 📌 Future Enhancements

- Resume PDF Export
- AI Mock Interview System
- Voice-Based Interview Practice
- Job Recommendation Engine
- LinkedIn Profile Analyzer
- Resume Ranking Dashboard
- Multiple Resume Comparison
- AI Chat Assistant

---

# 🛡️ Security Note

⚠️ Never upload your `.env` file to GitHub.

Always keep your API keys private.

Add `.env` inside `.gitignore`

Example:

```bash
.env
```

---

# 📦 requirements.txt

```txt
streamlit
groq
python-dotenv
pdfplumber
```

---

# 👩‍💻 Developed By

## Hamsavarthiny

Final Year BE CSE Student  
AI & Full Stack Development Enthusiast 🚀

---

# ⭐ Support

If you found this project useful:

⭐ Star this repository on GitHub  
🍴 Fork the project  
📢 Share with others  

---

# 📜 License

This project is developed for educational and portfolio purposes.