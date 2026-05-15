import streamlit as st
import anthropic
import json
import re
from datetime import datetime

st.set_page_config(
    page_title="AI Resume Analyzer & Job Matcher",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 12px;
        color: white;
        margin-bottom: 2rem;
    }
    .score-box {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1.2rem;
        text-align: center;
        border: 1px solid #e0e0e0;
    }
    .score-number {
        font-size: 2.5rem;
        font-weight: 700;
    }
    .score-label {
        font-size: 0.85rem;
        color: #666;
        margin-top: 4px;
    }
    .section-card {
        background: white;
        border: 1px solid #e8e8e8;
        border-radius: 10px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1rem;
    }
    .tip-box {
        background: #e8f4fd;
        border-left: 4px solid #2196F3;
        padding: 0.8rem 1rem;
        border-radius: 0 8px 8px 0;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
    }
    .badge {
        display: inline-block;
        background: #e3f2fd;
        color: #1565c0;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 8px;
    }
    .footer {
        text-align: center;
        color: #999;
        font-size: 0.8rem;
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid #eee;
    }
    div[data-testid="stTextArea"] textarea {
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="main-header">
    <span class="badge">✨ GenAI Project by Mohammed Jawad</span>
    <h1 style="margin: 0.3rem 0 0.5rem; font-size: 2rem;">🤖 AI Resume Analyzer & Job Matcher</h1>
    <p style="margin: 0; opacity: 0.88; font-size: 1rem;">
        Paste your resume and job description — Claude AI analyzes fit, finds gaps, and gives you actionable improvements.
    </p>
</div>
""", unsafe_allow_html=True)


with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input(
        "Anthropic API Key",
        type="password",
        placeholder="sk-ant-...",
        help="Get your free API key at console.anthropic.com"
    )
    st.caption("Your key is never stored.")

    st.divider()
    st.subheader("📌 About This Project")
    st.markdown("""
    This app uses **Claude claude-sonnet-4-20250514** (Anthropic) to:
    - 🎯 Calculate resume-job match score
    - 🔍 Find skill gaps & missing keywords
    - 💡 Suggest improvements
    - 🤖 Give ATS optimization tips
    - 📄 Export detailed report
    """)

    st.divider()
    st.subheader("🛠️ Tech Stack")
    st.markdown("""
    - **Frontend**: Streamlit
    - **AI**: Anthropic Claude API
    - **Language**: Python 3.10+
    - **Deployment**: Streamlit Cloud / HuggingFace Spaces
    """)


SAMPLE_RESUME = """Mohammed Jawad — Data Science & AI Enthusiast
Email: mdjawad9228@gmail.com

EXPERIENCE
Software Development Intern — Aksharaplus, LLC
• Built Auto-Question Generation (AQG) system using Python & Streamlit
• Created MCQ, True/False, Open-Ended question generators using Bloom's Taxonomy
• Deployed Flask-based backend for serving questions

PROJECTS
Customer Churn Prediction Dashboard
• End-to-end ML app using Gradient Boosting Classifier, Pandas, Scikit-learn, Streamlit
• EDA, feature engineering, model evaluation (ROC-AUC, Precision, Recall)

Crypto Price Prediction
• Time-series ML model, lag features, rolling averages, regression metrics (MAE, MSE, R²)

Student Mark Prediction
• Linear Regression model deployed as Flask/Streamlit web app

SKILLS
Python, SQL, Pandas, NumPy, Scikit-learn, TensorFlow, Streamlit, Flask, Tableau, Power BI, GitHub

EDUCATION
B.Tech CSE — 7.3 CGPA (2021–2025)
Certification: Full Stack Data Science & AI — Naresh IT"""

SAMPLE_JD = """Data Scientist — AI/ML Role at TechCorp India

We are looking for a passionate Data Scientist to join our AI team.

Requirements:
• 0-2 years experience in Machine Learning or Data Science
• Proficiency in Python, Pandas, NumPy, Scikit-learn
• Experience with NLP and Large Language Models (LLMs)
• Knowledge of SQL and database management
• Familiarity with cloud platforms (AWS/GCP/Azure)
• Experience with MLOps and model deployment
• Strong understanding of statistics and ML algorithms
• Nice to have: TensorFlow/PyTorch, Docker, REST APIs

Responsibilities:
• Build and deploy ML models for production
• Work with large datasets to extract insights
• Collaborate with product and engineering teams"""

col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("📄 Your Resume")
    resume_text = st.text_area(
        "Paste your resume here",
        height=320,
        placeholder="Paste your full resume text...",
        label_visibility="collapsed"
    )
    if st.button("Load sample resume", use_container_width=False):
        st.session_state["sample_resume"] = SAMPLE_RESUME
        st.rerun()
    if "sample_resume" in st.session_state:
        resume_text = st.session_state["sample_resume"]

with col2:
    st.subheader("💼 Job Description")
    jd_text = st.text_area(
        "Paste job description here",
        height=320,
        placeholder="Paste the job description you're applying for...",
        label_visibility="collapsed"
    )
    if st.button("Load sample JD", use_container_width=False):
        st.session_state["sample_jd"] = SAMPLE_JD
        st.rerun()
    if "sample_jd" in st.session_state:
        jd_text = st.session_state["sample_jd"]


st.markdown("<br>", unsafe_allow_html=True)
analyze_clicked = st.button("🔍 Analyze with AI", type="primary", use_container_width=True)


def call_claude(api_key, resume, jd):
    client = anthropic.Anthropic(api_key=api_key)
    prompt = f"""You are an expert resume coach and ATS specialist. Analyze the resume against the job description.
Return ONLY a valid JSON object with no markdown, no backticks, no explanation.

RESUME:
{resume}

JOB DESCRIPTION:
{jd}

Return this exact JSON:
{{
  "matchScore": <integer 0-100>,
  "atsScore": <integer 0-100>,
  "gapCount": <integer>,
  "strengthCount": <integer>,
  "overview": "<2-3 sentence overall assessment>",
  "strengths": ["strength 1", "strength 2", "strength 3", "strength 4"],
  "gaps": ["gap 1", "gap 2", "gap 3", "gap 4"],
  "improvements": ["improvement 1", "improvement 2", "improvement 3", "improvement 4"],
  "atsTips": ["tip 1", "tip 2", "tip 3", "tip 4"],
  "verdict": "<one word: Strong / Good / Fair / Weak>"
}}"""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = message.content[0].text.strip()
    raw = re.sub(r"```json|```", "", raw).strip()
    return json.loads(raw)


def score_color(score):
    if score >= 75:
        return "#27ae60"
    elif score >= 50:
        return "#f39c12"
    else:
        return "#e74c3c"


def generate_report(result, resume, jd):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        "=" * 60,
        "   AI RESUME ANALYSIS REPORT",
        f"   Generated: {now}",
        "=" * 60,
        "",
        "SCORES",
        f"  Match Score  : {result['matchScore']}%",
        f"  ATS Score    : {result['atsScore']}%",
        f"  Skill Gaps   : {result['gapCount']}",
        f"  Strengths    : {result['strengthCount']}",
        f"  Verdict      : {result['verdict']}",
        "",
        "OVERALL ASSESSMENT",
        f"  {result['overview']}",
        "",
        "KEY STRENGTHS",
        *[f"  • {s}" for s in result['strengths']],
        "",
        "SKILL GAPS & MISSING KEYWORDS",
        *[f"  • {g}" for g in result['gaps']],
        "",
        "SUGGESTED IMPROVEMENTS",
        *[f"  • {i}" for i in result['improvements']],
        "",
        "ATS OPTIMIZATION TIPS",
        *[f"  • {t}" for t in result['atsTips']],
        "",
        "=" * 60,
        "Built by Mohammed Jawad | AI Resume Analyzer GenAI Project",
        "=" * 60,
    ]
    return "\n".join(lines)


if analyze_clicked:
    if not api_key:
        st.error("⚠️ Please enter your Anthropic API key in the sidebar.")
    elif not resume_text.strip():
        st.error("⚠️ Please paste your resume.")
    elif not jd_text.strip():
        st.error("⚠️ Please paste the job description.")
    else:
        with st.spinner("🤖 Claude is analyzing your resume..."):
            try:
                result = call_claude(api_key, resume_text, jd_text)

                st.markdown("---")
                st.subheader("📊 Analysis Results")

                c1, c2, c3, c4 = st.columns(4)
                with c1:
                    color = score_color(result["matchScore"])
                    st.markdown(f"""<div class="score-box">
                        <div class="score-number" style="color:{color}">{result['matchScore']}%</div>
                        <div class="score-label">Match Score</div>
                    </div>""", unsafe_allow_html=True)
                with c2:
                    color = score_color(result["atsScore"])
                    st.markdown(f"""<div class="score-box">
                        <div class="score-number" style="color:{color}">{result['atsScore']}%</div>
                        <div class="score-label">ATS Score</div>
                    </div>""", unsafe_allow_html=True)
                with c3:
                    st.markdown(f"""<div class="score-box">
                        <div class="score-number" style="color:#e74c3c">{result['gapCount']}</div>
                        <div class="score-label">Skill Gaps</div>
                    </div>""", unsafe_allow_html=True)
                with c4:
                    st.markdown(f"""<div class="score-box">
                        <div class="score-number" style="color:#27ae60">{result['strengthCount']}</div>
                        <div class="score-label">Strengths</div>
                    </div>""", unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

                verdict_colors = {
                    "Strong": "#27ae60", "Good": "#2196F3",
                    "Fair": "#f39c12", "Weak": "#e74c3c"
                }
                verdict = result.get("verdict", "Fair")
                vc = verdict_colors.get(verdict, "#888")
                st.markdown(f"""
                <div style="background:{vc}15; border:1px solid {vc}40; border-radius:10px; padding:1rem 1.4rem; margin-bottom:1rem;">
                    <b style="color:{vc}; font-size:1.1rem;">Verdict: {verdict}</b><br>
                    <span style="color:#444; font-size:0.95rem;">{result['overview']}</span>
                </div>""", unsafe_allow_html=True)

                col_a, col_b = st.columns(2, gap="large")

                with col_a:
                    st.markdown("### ✅ Key Strengths")
                    for s in result["strengths"]:
                        st.markdown(f'<div class="tip-box">✅ {s}</div>', unsafe_allow_html=True)

                    st.markdown("### 🤖 ATS Optimization Tips")
                    for t in result["atsTips"]:
                        st.markdown(f'<div class="tip-box">🤖 {t}</div>', unsafe_allow_html=True)

                with col_b:
                    st.markdown("### ⚠️ Skill Gaps & Missing Keywords")
                    for g in result["gaps"]:
                        st.markdown(f'<div class="tip-box" style="background:#fff8e1; border-color:#FFC107;">⚠️ {g}</div>', unsafe_allow_html=True)

                    st.markdown("### 💡 Suggested Improvements")
                    for i in result["improvements"]:
                        st.markdown(f'<div class="tip-box" style="background:#f3e5f5; border-color:#9C27B0;">💡 {i}</div>', unsafe_allow_html=True)

                st.markdown("---")
                report_text = generate_report(result, resume_text, jd_text)
                st.download_button(
                    label="📥 Download Full Report (.txt)",
                    data=report_text,
                    file_name=f"resume_analysis_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                    mime="text/plain",
                    use_container_width=True
                )

            except json.JSONDecodeError:
                st.error("❌ Failed to parse AI response. Please try again.")
            except anthropic.AuthenticationError:
                st.error("❌ Invalid API key. Please check your Anthropic API key.")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")


st.markdown("""
<div class="footer">
    Built with ❤️ by <b>Mohammed Jawad</b> | Powered by Claude AI (Anthropic) | GenAI Portfolio Project
</div>
""", unsafe_allow_html=True)
