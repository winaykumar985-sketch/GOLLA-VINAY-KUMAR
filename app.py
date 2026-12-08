import streamlit as st
import base64
import os

st.set_page_config(page_title="Golla Vinay Kumar | Portfolio", page_icon="💼", layout="wide")

def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return None

img_base64 = get_base64_image("profile.jpeg")
img_html = (
    f'<div class="profile-wrapper"><img src="data:image/jpeg;base64,{img_base64}" class="profile-pic" alt="Golla Vinay Kumar"></div>'
    if img_base64
    else '<div class="profile-placeholder">GV</div>'
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background: radial-gradient(circle at 15% 20%, #1e293b 0%, #0f172a 45%, #020617 100%);
    color: #f8fafc;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

section[data-testid="stSidebar"] {
    background: rgba(15, 23, 42, 0.92);
    border-right: 1px solid rgba(148, 163, 184, 0.15);
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

.hero-card {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.75), rgba(15, 23, 42, 0.85));
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(56, 189, 248, 0.2);
    border-radius: 24px;
    padding: 40px;
    display: flex;
    align-items: center;
    gap: 36px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
    margin-bottom: 32px;
}

.profile-wrapper {
    width: 170px;
    height: 170px;
    border-radius: 50%;
    overflow: hidden;
    background-color: #ffffff;
    border: 3px solid #38bdf8;
    box-shadow: 0 0 28px rgba(56, 189, 248, 0.35);
    flex-shrink: 0;
    display: flex;
    align-items: flex-end;
    justify-content: center;
}

.profile-pic {
    width: 100% !important;
    height: 100% !important;
    object-fit: contain !important;
    object-position: center bottom !important;
    transform: scale(1.08);
    display: block;
}

.profile-placeholder {
    width: 170px;
    height: 170px;
    border-radius: 50%;
    background: linear-gradient(135deg, #0284c7, #6366f1);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 3rem;
    font-weight: 800;
    color: white;
    flex-shrink: 0;
}

.hero-badge {
    display: inline-block;
    background: rgba(56, 189, 248, 0.12);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.35);
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    margin-bottom: 14px;
}

.hero-name {
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, #ffffff 0%, #38bdf8 60%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 0 8px 0;
    line-height: 1.15;
}

.hero-role {
    font-size: 1.15rem;
    color: #94a3b8;
    font-weight: 500;
    margin-bottom: 18px;
}

.hero-bio {
    font-size: 0.98rem;
    line-height: 1.7;
    color: #cbd5e1;
    margin: 0;
}

.glass-card {
    background: rgba(30, 41, 59, 0.55);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 20px;
    padding: 28px;
    height: 100%;
    transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
    margin-bottom: 24px;
}

.glass-card:hover {
    transform: translateY(-4px);
    border-color: rgba(56, 189, 248, 0.4);
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
}

.card-title {
    font-size: 1.35rem;
    font-weight: 700;
    color: #f8fafc;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 1px solid rgba(148, 163, 184, 0.18);
    display: flex;
    align-items: center;
    gap: 10px;
}

.edu-item {
    border-left: 3px solid #38bdf8;
    padding-left: 16px;
    margin-bottom: 22px;
}

.edu-degree {
    font-size: 1.05rem;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 4px;
}

.edu-school {
    font-size: 0.92rem;
    color: #94a3b8;
}

.skill-group-title {
    font-size: 0.85rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: #38bdf8;
    margin: 14px 0 8px 0;
}

.skill-pill {
    display: inline-block;
    background: rgba(15, 23, 42, 0.8);
    border: 1px solid rgba(148, 163, 184, 0.25);
    color: #e2e8f0;
    padding: 6px 13px;
    border-radius: 10px;
    font-size: 0.85rem;
    font-weight: 500;
    margin: 0 6px 8px 0;
    transition: all 0.2s ease;
}

.skill-pill:hover {
    border-color: #38bdf8;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.1);
}

.project-card {
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 16px;
    transition: border-color 0.25s ease;
}

.project-card:hover {
    border-color: rgba(129, 140, 248, 0.5);
}

.project-title {
    font-size: 1.08rem;
    font-weight: 700;
    color: #f8fafc;
    margin-bottom: 8px;
}

.project-desc {
    font-size: 0.92rem;
    color: #cbd5e1;
    line-height: 1.6;
}

.sidebar-box {
    background: rgba(30, 41, 59, 0.6);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 14px;
    padding: 16px;
    margin-bottom: 16px;
}

.status-dot {
    height: 10px;
    width: 10px;
    background-color: #22c55e;
    border-radius: 50%;
    display: inline-block;
    margin-right: 8px;
    box-shadow: 0 0 8px #22c55e;
}

@media (max-width: 768px) {
    .hero-card {
        flex-direction: column;
        text-align: center;
        padding: 28px 20px;
    }
    .hero-name {
        font-size: 2rem;
    }
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div class="sidebar-box">
        <div style="font-size: 0.85rem; color: #22c55e; font-weight: 600;">
            <span class="status-dot"></span>Available for Opportunities
        </div>
    </div>
    <div class="sidebar-box">
        <div style="font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.8px; color: #38bdf8; font-weight: 700; margin-bottom: 10px;">
            Contact Info
        </div>
        <div style="font-size: 0.95rem; margin-bottom: 8px;">📍 Bengaluru, Karnataka</div>
    </div>
    <div class="sidebar-box">
        <div style="font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.8px; color: #38bdf8; font-weight: 700; margin-bottom: 10px;">
            Target Roles
        </div>
        <div style="font-size: 0.92rem; line-height: 1.6;">
            Entry-level Technical, MIS, or Business Analytics
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown(f"""
<div class="hero-card">
    {img_html}
    <div>
        <div class="hero-badge">PORTFOLIO &bull; BENGALURU, INDIA</div>
        <h1 class="hero-name">Golla Vinay Kumar</h1>
        <div class="hero-role">MBA Candidate in Business Analytics &nbsp;|&nbsp; B.Com in Computer Applications</div>
        <p class="hero-bio">
            I am a Bangalore-based professional with a strong foundation in computer applications and business operations.
            Currently pursuing an MBA specializing in Business Analytics, I am passionate about utilizing data management tools
            and process automation to solve practical business problems. I am seeking entry-level technical and MIS roles
            to leverage my analytical foundation.
        </p>
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="glass-card">
        <div class="card-title">🎓 Education</div>
        <div class="edu-item">
            <div class="edu-degree">Master of Business Administration (MBA) - Business Analytics</div>
            <div class="edu-school">Atria Institute of Technology, Bengaluru &bull; Pursuing</div>
        </div>
        <div class="edu-item" style="margin-bottom: 0;">
            <div class="edu-degree">Bachelor of Commerce (B.Com) - Computer Applications</div>
            <div class="edu-school">Sri Krishnadevaraya University &bull; Graduated 2025</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glass-card">
        <div class="card-title">🛠️ Technical Skills</div>
        <div class="skill-group-title">Data Management</div>
        <div>
            <span class="skill-pill">Microsoft Excel (XLOOKUP, Pivot Tables, Power Query, SUMIFS)</span>
            <span class="skill-pill">Oracle SQL*Plus</span>
            <span class="skill-pill">Google Apps Script</span>
        </div>
        <div class="skill-group-title">Programming & Web</div>
        <div>
            <span class="skill-pill">Python (Fundamentals, Conditional Logic, Loops)</span>
            <span class="skill-pill">HTML</span>
            <span class="skill-pill">CSS</span>
            <span class="skill-pill">JavaScript</span>
        </div>
        <div class="skill-group-title">Testing & ERP</div>
        <div>
            <span class="skill-pill">Manual & Foundational Software Testing</span>
            <span class="skill-pill">Tally Prime</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="glass-card">
    <div class="card-title">🚀 Projects & Certifications</div>
    <div class="project-card">
        <div class="project-title">Educational & Interactive Web Applications</div>
        <div class="project-desc">
            Developed <strong>PowerCall</strong> using React and Tailwind CSS, and built a 3-lane educational math runner game hosted via GitHub Pages covering curriculum for Class 1 to 10.
        </div>
    </div>
    <div class="project-card" style="margin-bottom: 0;">
        <div class="project-title">Professional Certifications & Training</div>
        <div class="project-desc">
            &bull; <strong>Flipkart Supply Chain Operations Academy:</strong> Achieved a 90% score on the digital assessment.<br>
            &bull; <strong>Software Testing Training:</strong> Completed comprehensive testing training at QSpiders, Hebbal.<br>
            &bull; <strong>Financial & Business Training:</strong> Completed Tally Prime Level 1 certification, Tata Capital Financial Literacy training, and BDE BFSI training at MITRAz Skills.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)
