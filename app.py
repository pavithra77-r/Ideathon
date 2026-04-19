import streamlit as st
from backend import (
    calculate_ats_score,
    get_missing_keywords,
    recruiter_glance_feedback,
    rewrite_resume
)

st.set_page_config(
    page_title="ATS-GPT",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 40px;
    font-weight: 800;
    color: #F8FAFC;
    margin-bottom: 0;
}
.sub-title {
    font-size: 18px;
    color: #CBD5E1;
    margin-top: 0;
    margin-bottom: 20px;
}
.card {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.25);
    margin-bottom: 20px;
}
.metric-box {
    background: linear-gradient(135deg, #312E81, #1D4ED8);
    padding: 18px;
    border-radius: 16px;
    text-align: center;
    color: white;
    font-weight: 600;
}
.good {
    color: #22C55E;
    font-weight: bold;
}
.warning {
    color: #FACC15;
    font-weight: bold;
}
.bad {
    color: #EF4444;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">ATS-GPT</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-title">Resume Rewriter That Bridges ATS Screening and Recruiter Expectations</p>',
    unsafe_allow_html=True
)

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Resume Analyzer", "Project Info"])

if page == "Project Info":
    st.markdown("## About ATS-GPT")
    st.write("""
This system helps students improve resumes for both ATS screening and recruiter visibility.

### Frontend Features
- Paste resume text
- Paste job description
- See ATS score
- Detect missing keywords
- Get 6-second recruiter feedback
- Improve resume bullets instantly
""")
    st.stop()

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📄 Resume Content")
    resume_text = st.text_area(
        "Paste your resume text here",
        height=250,
        placeholder="Paste your full resume text here..."
    )

    st.subheader("📝 Job Description")
    jd_text = st.text_area(
        "Paste the job description here",
        height=250,
        placeholder="Paste company job description here..."
    )

    analyze_clicked = st.button("🔍 Analyze Resume")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("✨ Demo Workflow")
    st.write("""
1. Paste resume text  
2. Paste job description  
3. Click **Analyze Resume**  
4. View ATS score, missing keywords, recruiter scan feedback  
5. Click **Improve Resume** to see better bullet suggestions
""")
    st.markdown('</div>', unsafe_allow_html=True)

if analyze_clicked:
    if not resume_text.strip():
        st.error("Please paste your resume text.")
    elif not jd_text.strip():
        st.error("Please paste the job description.")
    else:
        score = calculate_ats_score(resume_text, jd_text)
        missing_keywords = get_missing_keywords(resume_text, jd_text)
        feedback = recruiter_glance_feedback(resume_text)

        st.markdown("## 📊 Analysis Results")

        m1, m2, m3 = st.columns(3)

        with m1:
            st.markdown(
                f'<div class="metric-box">ATS Score<br><span style="font-size:30px;">{score}/100</span></div>',
                unsafe_allow_html=True
            )

        with m2:
            rejection = "Low"
            rejection_class = "good"
            if score < 70:
                rejection = "Medium"
                rejection_class = "warning"
            if score < 50:
                rejection = "High"
                rejection_class = "bad"

            st.markdown(
                f'<div class="metric-box">Rejection Risk<br><span class="{rejection_class}" style="font-size:28px;">{rejection}</span></div>',
                unsafe_allow_html=True
            )

        with m3:
            st.markdown(
                f'<div class="metric-box">Recruiter Scan Notes<br><span style="font-size:30px;">{len(feedback)}</span></div>',
                unsafe_allow_html=True
            )

        st.progress(score / 100)

        st.markdown("---")

        left, right = st.columns(2)

        with left:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("❌ Missing Keywords")
            if missing_keywords:
                for kw in missing_keywords:
                    st.markdown(f"- {kw}")
            else:
                st.success("No major missing keywords detected.")
            st.markdown('</div>', unsafe_allow_html=True)

        with right:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("👀 6-Second Recruiter Test")
            for item in feedback:
                st.markdown(f"- {item}")
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📌 Resume Text")
        st.text_area("Current Resume Content", resume_text, height=220)
        st.markdown('</div>', unsafe_allow_html=True)

        if st.button("✨ Improve Resume"):
            improved_resume = rewrite_resume(resume_text, jd_text)

            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("✅ Improved Resume Suggestions")
            st.text_area("Suggested Improved Content", improved_resume, height=220)
            st.markdown('</div>', unsafe_allow_html=True)