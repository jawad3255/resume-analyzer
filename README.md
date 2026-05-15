# 🤖 AI Resume Analyzer & Job Matcher

A GenAI-powered web app built with **Streamlit** and **Anthropic Claude API** that analyzes your resume against any job description and gives actionable feedback.

**Built by Mohammed Jawad** | Portfolio Project

---

## ✨ Features

- 🎯 **Match Score** — How well your resume fits the job (0–100%)
- 🤖 **ATS Score** — Applicant Tracking System friendliness
- ⚠️ **Skill Gaps** — Missing keywords and skills
- ✅ **Strengths** — What you're doing right
- 💡 **Improvements** — Specific actionable suggestions
- 📥 **Export Report** — Download full analysis as .txt

---

## 🚀 Deploy on Streamlit Cloud (Free)

1. **Fork or upload** this project to your GitHub repo

2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub

3. Click **New app** → select your repo → set `app.py` as the main file

4. Click **Deploy** — your app goes live in ~60 seconds!

5. Users enter their own Anthropic API key in the sidebar

---

## 🤗 Deploy on Hugging Face Spaces (Free)

1. Go to [huggingface.co/spaces](https://huggingface.co/spaces)

2. Click **Create new Space** → choose **Streamlit** as the SDK

3. Upload `app.py` and `requirements.txt`

4. Your app is live at `https://huggingface.co/spaces/YOUR_USERNAME/ai-resume-analyzer`

---

## 💻 Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| AI Model | Claude claude-sonnet-4-20250514 (Anthropic) |
| Language | Python 3.10+ |
| API Client | anthropic Python SDK |

---

## 📌 How to Use

1. Enter your **Anthropic API key** in the sidebar (get one free at [console.anthropic.com](https://console.anthropic.com))
2. Paste your **resume** in the left panel
3. Paste the **job description** you're applying for in the right panel
4. Click **Analyze with AI** 🔍
5. View your scores, gaps, and improvements
6. Download the full report

---

## 📄 Add to Your Resume

> **AI Resume Analyzer & Job Matcher** | Python, Streamlit, Claude API
> Built a GenAI web application that analyzes resume-job fit using Anthropic's Claude API.
> Features: match scoring, ATS optimization, skill gap detection, and downloadable reports.
> Deployed publicly on Streamlit Cloud / Hugging Face Spaces.

---

## 🔑 Get a Free API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Sign up for free
3. Navigate to **API Keys** → **Create Key**
4. Free tier includes enough credits to test the app

---

*Mohammed Jawad | mdjawad9228@gmail.com | linkedin.com/in/mohammed-jawad-aquib-momin-928a40258*
