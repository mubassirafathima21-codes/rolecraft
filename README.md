**Live App:** [Open ROLECRAFT](https://rolecraft-ljnmnxidgkzrv6sqjq5ecw.streamlit.app/)


# ✦ ROLECRAFT — AI Career Intelligence Studio

### Build a career worth remembering.

ROLECRAFT is an AI-powered career intelligence platform designed to help individuals understand their professional potential, improve their resumes, prepare for recruitment and discover suitable career opportunities.

It combines artificial intelligence with an elegant, interactive interface to transform career development into a smarter experience.

---

## ✦ Features

### 1. Resume Intelligence
- Upload resumes in PDF format.
- Extract resume content automatically.
- Identify strengths and improvement areas.
- Analyse compatibility with a target job description.
- Receive actionable resume improvement suggestions.
- Download your AI-generated analysis.

### 2. Recruiter Simulator
- Evaluate resumes from a recruiter's perspective.
- Identify candidate strengths and missing skills.
- Assess technical readiness.
- Generate potential interview questions.
- Receive constructive recruiter feedback.

### 3. Career DNA
- Explore personal skills and interests.
- Discover suitable career paths.
- Identify skill gaps.
- Generate personalised learning roadmaps.
- Receive a practical 90-day career action plan.

---

## ✦ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Groq API | AI-powered career analysis |
| PyMuPDF | PDF resume text extraction |
| Python-dotenv | Secure environment configuration |
| HTML & CSS | User interface styling |

---

## ✦ Installation and Setup

### Prerequisites
- Python 3.10 or above
- Git
- A Groq API key

### 1. Clone the repository

```bash
git clone https://github.com/mubassirafathima21-codes/rolecraft.git
```

### 2. Navigate into the project

```bash
cd rolecraft
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project folder.

Add:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Replace the placeholder with your own Groq API key.

**Never upload your `.env` file to GitHub.**

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

---

## ✦ Project Structure

```text
rolecraft/
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

Note: `.env` is created locally and is excluded from GitHub.

---

## ✦ Project Objective

The objective of ROLECRAFT is to make career development more accessible through artificial intelligence.

Instead of simply reviewing a resume, ROLECRAFT provides an integrated career intelligence experience that helps users understand their abilities, recognise opportunities and take meaningful steps towards professional growth.

---

## ✦ Future Enhancements

- Advanced resume scoring.
- More detailed job matching.
- Resume improvement recommendations.
- Interview preparation assistant.
- Personalised career analytics.
- Additional resume formats.

---

## ✦ Developed With

**ROLECRAFT — Intelligence for Your Next Chapter.**

Built to help you understand your potential.
