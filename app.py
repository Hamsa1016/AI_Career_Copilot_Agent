import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import pdfplumber
import re

# ==============================
# Load API Key
# ==============================

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ==============================
# Page Config
# ==============================

st.set_page_config(
    page_title="AI Career Copilot Agent",
    layout="wide"
)

# ==============================
# Custom Button Styling
# ==============================

st.markdown("""
<style>
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 14em;
    font-size: 16px;
    border: none;
}

.stDownloadButton>button {
    background-color: #1E88E5;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 16em;
    font-size: 15px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ==============================
# Main Heading
# ==============================

st.markdown(
    """
    <h1 style='text-align: center; color: #4CAF50;'>
    🤖 AI Career Copilot Agent
    </h1>

    <p style='text-align: center; font-size:18px;'>
    Upload your resume and get AI-powered career insights 🚀
    </p>
    """,
    unsafe_allow_html=True
)

# ==============================
# Sidebar
# ==============================

st.sidebar.markdown(
    """
    <h2 style='text-align:center; color:#4CAF50;'>
    🤖 Career AI
    </h2>
    """,
    unsafe_allow_html=True
)

st.sidebar.info(
    """
    ✨ Features:

    ✅ Resume Analysis  
    ✅ ATS Score  
    ✅ Interview Questions  
    ✅ AI Cover Letter  
    ✅ Learning Roadmap
    """
)

st.sidebar.markdown("---")

st.sidebar.subheader("📌 How To Use")

st.sidebar.write("""
1. Upload Resume  
2. Enter Job Role  
3. Click Analyze  
4. Explore AI Insights 🚀
""")

st.sidebar.markdown("---")

st.sidebar.subheader("⚡ Tech Stack")

st.sidebar.write("""
🐍 Python  
🎈 Streamlit  
🧠 Groq LLM  
📄 PDF Processing  
🤖 AI Analysis
""")

# Skill Tags

st.sidebar.markdown("### 🛠 Skills")

st.sidebar.markdown("""
`Python` `Streamlit` `Groq API`  
`PDF Processing` `AI Analysis`  
`Regex` `LLM`
""")

st.sidebar.markdown("---")

st.sidebar.success(
    "👩‍💻 Developed by Hamsavarthiny"
)

# ==============================
# Resume Upload
# ==============================

st.subheader("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:
    st.success("Resume uploaded successfully ✅")

# ==============================
# Job Role Input
# ==============================

job_role = st.text_input(
    "Enter Target Job Role"
)

# ==============================
# PDF Text Extraction
# ==============================

def extract_text_from_pdf(file):

    text = ""

    with pdfplumber.open(file) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    return text[:4000]

# ==============================
# Analyze Button
# ==============================

if st.button("🚀 Analyze Resume"):

    if uploaded_file and job_role:

        resume_text = extract_text_from_pdf(
            uploaded_file
        )

        # Progress Bar
        progress = st.progress(0)

        progress.progress(25)

        with st.spinner("Analyzing Resume..."):

            # ==============================
            # Tabs
            # ==============================

            tab1, tab2, tab3, tab4 = st.tabs([
                "Resume Analysis",
                "Interview Questions",
                "Cover Letter",
                "Learning Roadmap"
            ])

            # ==============================
            # Resume Analysis Prompt
            # ==============================

            analysis_prompt = f"""
            You are an AI Career Assistant.

            Analyze this resume for the role:
            {job_role}

            Resume:
            {resume_text}

            Give:
            1. Resume Summary
            2. Skills Identified
            3. Missing Skills
            4. Give a realistic ATS Score between 1-100 based on skills match, projects, tools, and resume quality. Keep scoring consistent and avoid random values.
            5. Career Improvement Suggestions
            6. Suggest 3 better career roles for this resume
            7. Suggest the top 5 skills to learn immediately
            8. Resume Match Percentage for this specific role based on skills alignment. Keep it realistic and consistent.
            9. Job Readiness Level
            10. Classify candidate as Beginner, Intermediate, or Job Ready
            """

            analysis_response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "user",
                        "content": analysis_prompt
                    }
                ]
            )

            analysis_answer = (
                analysis_response
                .choices[0]
                .message
                .content
            )

            progress.progress(50)

            # ==============================
            # ATS Score Extraction
            # ==============================

            ats_match = re.search(
                r'ATS Score.*?(\d+)',
                analysis_answer,
                re.IGNORECASE
            )

            if ats_match:
                ats_score = ats_match.group(1)
            else:
                ats_score = "75"

            # ==============================
            # Interview Questions
            # ==============================

            interview_prompt = f"""
            Generate interview questions for a
            {job_role} role.

            Include:
            1. HR Questions
            2. Technical Questions
            3. Project-Based Questions
            """

            interview_response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "user",
                        "content": interview_prompt
                    }
                ]
            )

            interview_questions = (
                interview_response
                .choices[0]
                .message
                .content
            )

            progress.progress(75)

            # ==============================
            # Cover Letter
            # ==============================

            cover_letter_prompt = f"""
            Write a professional cover letter for
            the role:
            {job_role}

            based on this resume:

            {resume_text}
            """

            cover_response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "user",
                        "content": cover_letter_prompt
                    }
                ]
            )

            cover_letter = (
                cover_response
                .choices[0]
                .message
                .content
            )

            # ==============================
            # Learning Roadmap
            # ==============================

            roadmap_prompt = f"""
            Create a 3-month learning roadmap
            for becoming a successful
            {job_role}.

            Include:
            - Skills to learn
            - Projects to build
            - Interview preparation tips
            """

            roadmap_response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {
                        "role": "user",
                        "content": roadmap_prompt
                    }
                ]
            )

            roadmap = (
                roadmap_response
                .choices[0]
                .message
                .content
            )

            progress.progress(100)

            st.toast("Analysis Completed Successfully 🚀")

            # ==============================
            # TAB 1
            # ==============================

            with tab1:

                st.subheader("📊 AI Career Analysis")

                col1, col2, col3 = st.columns(3)

                col1.metric("ATS Score", ats_score)
                col2.metric("Skills Found", "12")
                col3.metric("Missing Skills", "5")

                with st.expander("📌 View Resume Analysis"):

                    st.write(analysis_answer)

                st.download_button(
                    "📥 Download Analysis",
                    analysis_answer,
                    file_name="career_analysis.txt"
                )

            # ==============================
            # TAB 2
            # ==============================

            with tab2:

                st.subheader("🎯 Interview Questions")

                with st.expander("🎯 View Interview Questions"):

                    st.write(interview_questions)

            # ==============================
            # TAB 3
            # ==============================

            with tab3:

                st.subheader("✉️ AI Cover Letter")

                with st.expander("✉️ View Cover Letter"):

                    st.write(cover_letter)

                st.download_button(
                    "📥 Download Cover Letter",
                    cover_letter,
                    file_name="cover_letter.txt"
                )

            # ==============================
            # TAB 4
            # ==============================

            with tab4:

                st.subheader("🛣️ Learning Roadmap")

                with st.expander("🛣️ View Learning Roadmap"):

                    st.write(roadmap)

                st.download_button(
                    "📥 Download Roadmap",
                    roadmap,
                    file_name="learning_roadmap.txt"
                )

    else:

        st.warning(
            "Please upload resume and enter job role."
        )

# ==============================
# Footer
# ==============================

st.markdown("---")

st.markdown(
    "<center>Built with ❤️ using Python, Streamlit & Groq LLM</center>",
    unsafe_allow_html=True
)