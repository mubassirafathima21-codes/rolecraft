
import os
import streamlit as st
import pymupdf
from dotenv import load_dotenv
from groq import Groq

# ==========================================================
# ROLECRAFT — ROYAL NOIR
# ==========================================================

load_dotenv()

st.set_page_config(
    page_title="ROLECRAFT | Career Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# CSS DESIGN
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

:root {
    --bg: #100A14;
    --panel: #1D1223;
    --pink: #FF3F81;
    --violet: #A66BFF;
    --white: #FFF8FC;
    --muted: #BBAABD;
}

.stApp {
    background: #100A14;
    color: #FFF8FC;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background: #170E1D;
    border-right: 1px solid #38223E;
}

[data-testid="stSidebar"] * {
    color: #FFF8FC;
}

h1, h2, h3 {
    color: #FFF8FC !important;
}

p, label {
    color: #BBAABD;
}

/* HERO */

.hero {
    background: linear-gradient(125deg, #38172F, #261331 52%, #171020);
    border: 1px solid #60304F;
    border-radius: 25px;
    padding: 55px 42px;
    margin: 15px 0 55px 0;
}

.eyebrow {
    color: #FF80AD;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: 800;
    text-transform: uppercase;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(38px, 5vw, 65px);
    line-height: 1.12;
    margin: 38px 0 25px;
    color: #FFF8FC;
}

.gradient-text {
    background: linear-gradient(90deg, #FF3F81, #C18AFF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    font-size: 15px;
    line-height: 1.9;
    max-width: 690px;
    color: #D5C2D5;
}

/* SECTION */

.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    color: #FFF8FC;
    margin-bottom: 5px;
}

.section-subtitle {
    font-size: 13px;
    color: #BBAABD;
    margin-bottom: 25px;
}

/* CARDS */

.feature-card {
    background: linear-gradient(145deg, #26172F, #1A1021);
    border: 1px solid #432747;
    border-radius: 20px;
    padding: 25px;
    min-height: 205px;
    margin-bottom: 15px;
    transition: 0.25s ease;
}

.feature-card:hover {
    border-color: #A66BFF;
    transform: translateY(-4px);
}

.feature-icon {
    font-size: 27px;
    margin-bottom: 28px;
    color: #FFF8FC;
}

.feature-card h3 {
    font-size: 16px;
    margin-bottom: 15px;
}

.feature-card p {
    font-size: 12px;
    line-height: 1.8;
}

/* CTA */

.cta-card {
    background: linear-gradient(120deg, #38172F, #261331, #17152B);
    border: 1px solid #60304F;
    border-radius: 25px;
    padding: 30px;
    margin: 30px 0 25px;
}

.cta-label {
    color: #FF80AD;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: 800;
}

.cta-card h2 {
    font-family: 'Playfair Display', serif;
    font-size: 32px;
    margin-top: 35px;
}

/* PANELS */

.panel {
    background: #1D1223;
    border: 1px solid #432747;
    border-radius: 18px;
    padding: 24px;
    margin: 15px 0;
}

/* BUTTONS */

div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(100deg, #FF3F81, #A66BFF);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 23px;
    font-weight: 800;
    transition: 0.2s ease;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    border: 1px solid #FF8CB5;
    color: white;
    transform: translateY(-2px);
}

/* INPUTS */

div[data-testid="stFileUploader"] {
    background: #211528;
    border: 1px dashed #A66BFF;
    border-radius: 14px;
    padding: 15px;
}

.stTextInput input,
.stTextArea textarea {
    background: #211528 !important;
    color: #FFF8FC !important;
    border: 1px solid #53345B !important;
    border-radius: 10px !important;
}

div[data-testid="stMetric"] {
    background: #211528;
    border: 1px solid #432747;
    padding: 15px;
    border-radius: 12px;
}

hr {
    border-color: #432747;
}

footer, #MainMenu {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ==========================================================
# SESSION STATE
# ==========================================================

defaults = {
    "selected_page": "Overview",
    "resume_text": "",
    "resume_result": "",
    "recruiter_result": "",
    "career_result": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def go_to_page(page):
    st.session_state.selected_page = page


# ==========================================================
# AI ENGINE
# ==========================================================

def ask_rolecraft(prompt):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY missing. Check your .env file."
        )

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
You are ROLECRAFT, an expert AI career intelligence
assistant.

Analyse resumes, identify skills, compare job
requirements, simulate recruiter evaluations and
create realistic career roadmaps.

Be detailed, accurate, professional and encouraging.

Never invent qualifications, work experience,
achievements or skills.

Use well-organised Markdown headings, lists and tables.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_completion_tokens=3500,
        temperature=0.4
    )

    answer = response.choices[0].message.content

    if not answer:
        raise ValueError("The AI returned an empty response.")

    return answer


# ==========================================================
# PDF READER
# ==========================================================

def extract_resume(uploaded_file):

    with pymupdf.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    ) as pdf:

        return "\n".join(
            page.get_text() for page in pdf
        ).strip()


# ==========================================================
# REPORT DISPLAY
# ==========================================================

def display_result(result, filename):

    st.markdown("---")
    st.markdown("## ✦ Your ROLECRAFT Intelligence Report")

    st.markdown(
        '<div class="panel">',
        unsafe_allow_html=True
    )

    st.markdown(result)

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

    st.download_button(
        "⬇ DOWNLOAD YOUR REPORT",
        data=result,
        file_name=filename,
        mime="text/markdown",
        use_container_width=True
    )


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.html("""
    <div style="padding:20px 5px 25px">
        <div style="font-size:28px;font-weight:900">
            ROLE<span style="color:#FF3F81">CRAFT</span> ✦
        </div>
        <div style="font-size:10px;letter-spacing:2px;color:#BBAABD">
            YOUR AI CAREER STUDIO
        </div>
    </div>
    """)

    st.markdown("---")

    st.html("""
    <div style="color:#FF80AD;letter-spacing:3px;
                font-size:11px;font-weight:800">
        YOUR WORKSPACE
    </div>
    """)

    st.radio(
        "Navigation",
        [
            "Overview",
            "Resume Intelligence",
            "Recruiter Simulator",
            "Career DNA"
        ],
        key="selected_page",
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.html("""
    <div style="background:#26172F;padding:17px;border-radius:14px">
        <div style="color:#FF5C96;font-weight:800;font-size:12px">
            ✦ CAREER INTELLIGENCE
        </div>
        <p style="font-size:12px;line-height:1.8;color:#BBAABD">
            Understand your potential.<br>
            Discover your next opportunity.<br>
            Build your future.
        </p>
    </div>
    """)


page = st.session_state.selected_page


# ==========================================================
# OVERVIEW
# ==========================================================

if page == "Overview":

    st.html("""
    <div class="hero">

        <div class="eyebrow">
            ✦ THE FUTURE OF CAREER INTELLIGENCE
        </div>

        <h1>
            Build a career<br>
            <span class="gradient-text">
                worth remembering.
            </span>
        </h1>

        <p>
            Your personal AI career studio. Decode your resume,
            understand your potential and turn your next
            opportunity into your biggest breakthrough.
        </p>

    </div>
    """)

    st.html("""
    <div class="section-heading">
        Your career command center
    </div>
    <div class="section-subtitle">
        Everything you need to move forward, in one place.
    </div>
    """)

    col1, col2, col3 = st.columns(3)

    with col1:

        st.html("""
        <div class="feature-card">
            <div class="feature-icon">✦</div>
            <h3>Resume Intelligence</h3>
            <p>
                Discover resume strengths, identify weaknesses
                and understand how to improve your profile.
            </p>
        </div>
        """)

        st.button(
            "START YOUR ANALYSIS →",
            key="overview_resume",
            use_container_width=True,
            on_click=go_to_page,
            args=("Resume Intelligence",)
        )

    with col2:

        st.html("""
        <div class="feature-card">
            <div class="feature-icon">♛</div>
            <h3>Recruiter Simulator</h3>
            <p>
                See your resume through a recruiter's eyes
                and discover what makes your profile stand out.
            </p>
        </div>
        """)

        st.button(
            "ENTER RECRUITER STUDIO →",
            key="overview_recruiter",
            use_container_width=True,
            on_click=go_to_page,
            args=("Recruiter Simulator",)
        )

    with col3:

        st.html("""
        <div class="feature-card">
            <div class="feature-icon">❖</div>
            <h3>Career DNA</h3>
            <p>
                Explore your existing skills and get a
                practical roadmap for your professional growth.
            </p>
        </div>
        """)

        st.button(
            "DISCOVER YOUR CAREER DNA →",
            key="overview_career",
            use_container_width=True,
            on_click=go_to_page,
            args=("Career DNA",)
        )

    st.html("""
    <div class="cta-card">

        <div class="cta-label">
            YOUR NEXT MOVE STARTS HERE
        </div>

        <h2>
            Ready to discover your potential?
        </h2>

        <p>
            Upload your resume and let AI help you see what is possible.
        </p>

    </div>
    """)

    st.button(
        "START YOUR ANALYSIS →",
        key="cta_resume",
        on_click=go_to_page,
        args=("Resume Intelligence",)
    )


# ==========================================================
# RESUME INTELLIGENCE
# ==========================================================

elif page == "Resume Intelligence":

    st.html("""
    <div class="eyebrow">✦ RESUME INTELLIGENCE / 01</div>

    <h1 style="font-family:'Playfair Display'">
        Decode your <span class="gradient-text">potential.</span>
    </h1>

    <p>
        Transform your resume into a strategic career advantage.
    </p>
    """)

    st.markdown("### ✦ Upload your resume")

    uploaded_file = st.file_uploader(
        "Upload your resume in PDF format",
        type=["pdf"],
        key="resume_upload"
    )

    if uploaded_file:

        try:
            extracted = extract_resume(uploaded_file)

            if extracted:
                st.session_state.resume_text = extracted
                st.success("Resume successfully uploaded!")

                with st.expander("Preview extracted resume"):
                    st.text(extracted[:5000])
            else:
                st.warning(
                    "No readable text found in this PDF."
                )

        except Exception as error:
            st.error(f"PDF error: {error}")

    job_description = st.text_area(
        "Target job description (optional)",
        placeholder="Paste the job description here...",
        height=160,
        key="resume_job_description"
    )

    if st.button(
        "ANALYSE MY RESUME ✦",
        use_container_width=True,
        key="analyse_resume"
    ):

        resume_text = st.session_state.resume_text

        if not resume_text:
            st.warning("Please upload your resume first.")

        else:

            prompt = f"""
Analyse this resume as an expert career consultant.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description or "Not provided. Perform general analysis."}

Prepare:

# 1. Resume Overview
# 2. Key Strengths
# 3. Technical and Soft Skills
# 4. Improvement Areas
# 5. Job Match Analysis
# 6. Resume Improvement Suggestions
# 7. Stronger Example Resume Bullet Points
# 8. Five Recommended Next Steps

Never invent achievements or experience.
Explain the reasons behind your recommendations.
"""

            try:
                with st.spinner(
                    "✦ ROLECRAFT is analysing your resume..."
                ):
                    result = ask_rolecraft(prompt)

                st.session_state.resume_result = result
                st.success("Your analysis is ready!")

            except Exception as error:
                st.error(f"AI error: {error}")

    if st.session_state.resume_result:
        display_result(
            st.session_state.resume_result,
            "ROLECRAFT_Resume_Analysis.md"
        )


# ==========================================================
# RECRUITER SIMULATOR
# ==========================================================

elif page == "Recruiter Simulator":

    st.html("""
    <div class="eyebrow">✦ RECRUITER SIMULATOR / 02</div>

    <h1 style="font-family:'Playfair Display'">
        Think like a <span class="gradient-text">recruiter.</span>
    </h1>

    <p>
        Discover how a recruiter might evaluate your profile.
    </p>
    """)

    recruiter_resume = st.text_area(
        "Paste your resume",
        value=st.session_state.resume_text,
        height=220,
        placeholder="Enter your resume details...",
        key="recruiter_resume"
    )

    target_role = st.text_input(
        "Target job role",
        placeholder="Example: Junior Python Developer",
        key="recruiter_role"
    )

    if st.button(
        "RUN RECRUITER EVALUATION ✦",
        use_container_width=True,
        key="recruiter_button"
    ):

        if not recruiter_resume.strip():
            st.warning("Please enter your resume.")

        elif not target_role.strip():
            st.warning("Please enter a target role.")

        else:

            prompt = f"""
Act as an experienced technology recruiter.

RESUME:
{recruiter_resume}

TARGET ROLE:
{target_role}

Prepare a professional recruiter evaluation:

# 1. First Impression
# 2. Candidate Strengths
# 3. Missing Skills and Concerns
# 4. Technical Readiness
# 5. Interview Competitiveness
# 6. Recruiter Recommendations
# 7. Ten Potential Interview Questions
# 8. Final Recruiter Verdict

Be honest and constructive.
Do not invent candidate information.
Do not claim to predict actual hiring decisions.
"""

            try:
                with st.spinner(
                    "✦ Simulating recruiter evaluation..."
                ):
                    result = ask_rolecraft(prompt)

                st.session_state.recruiter_result = result
                st.success("Recruiter evaluation completed!")

            except Exception as error:
                st.error(f"AI error: {error}")

    if st.session_state.recruiter_result:
        display_result(
            st.session_state.recruiter_result,
            "ROLECRAFT_Recruiter_Report.md"
        )


# ==========================================================
# CAREER DNA
# ==========================================================

elif page == "Career DNA":

    st.html("""
    <div class="eyebrow">✦ CAREER DNA / 03</div>

    <h1 style="font-family:'Playfair Display'">
        Discover your <span class="gradient-text">direction.</span>
    </h1>

    <p>
        Explore your strengths and discover your next career direction.
    </p>
    """)

    skills = st.text_area(
        "What skills do you have?",
        placeholder="Python, Java, HTML, CSS, communication...",
        height=100,
        key="dna_skills"
    )

    interests = st.text_area(
        "What are you interested in?",
        placeholder="Artificial Intelligence, web development...",
        height=100,
        key="dna_interests"
    )

    experience = st.text_area(
        "Education, experience and projects",
        placeholder="Describe your education and projects...",
        height=120,
        key="dna_experience"
    )

    ambition = st.text_input(
        "Your biggest career ambition",
        placeholder="Example: Become an AI Engineer",
        key="dna_ambition"
    )

    if st.button(
        "GENERATE MY CAREER DNA ✦",
        use_container_width=True,
        key="dna_button"
    ):

        if not skills.strip() or not interests.strip():
            st.warning("Please enter your skills and interests.")

        else:

            prompt = f"""
You are ROLECRAFT's career strategist.

SKILLS:
{skills}

INTERESTS:
{interests}

EDUCATION AND EXPERIENCE:
{experience or "Not provided"}

CAREER AMBITION:
{ambition or "Not specified"}

Create a detailed personalised report:

# 1. Career Profile
# 2. Five Suitable Career Paths
# 3. Skill Gap Analysis
# 4. Learning Roadmap
# 5. Three Portfolio Project Ideas
# 6. Entry-Level Career Opportunities
# 7. 90-Day Action Plan
# 8. Final Career Strategy

Be realistic, specific and actionable.
"""

            try:
                with st.spinner(
                    "✦ Discovering your career possibilities..."
                ):
                    result = ask_rolecraft(prompt)

                st.session_state.career_result = result
                st.success("Your Career DNA is ready!")

            except Exception as error:
                st.error(f"AI error: {error}")

    if st.session_state.career_result:
        display_result(
            st.session_state.career_result,
            "ROLECRAFT_Career_DNA.md"
        )


# ==========================================================
# FOOTER
# ==========================================================

st.html("""
<div style="text-align:center;padding:35px 20px;margin-top:35px;
            border-top:1px solid #432747;">

    <div style="font-size:19px;font-weight:900;color:#FFF8FC;">
        ROLE<span style="color:#FF3F81;">CRAFT</span> ✦
    </div>

    <p style="font-size:11px;letter-spacing:2px;color:#BBAABD;">
        INTELLIGENCE FOR YOUR NEXT CHAPTER
    </p>

    <p style="font-size:11px;color:#BBAABD;">
        Built to help you understand your potential.
    </p>

</div>
""")
