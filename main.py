import streamlit as st
from pypdf import PdfReader
import os
import json
from dotenv import load_dotenv
from openai import OpenAI

# Force read the environment file manually to ignore VS Code terminal blockings
load_dotenv(override=True)

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Resume Optimizer Pro",
    page_icon="💼",
    layout="wide"
)

# --- 2. SOBER & PROFESSIONAL CORPORATE STYLING ---
st.markdown("""
    <style>
    [data-testid="stAppViewContainer"] { 
        background-color: #F8FAFC; 
        color: #1E293B; 
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; 
    }
    .main-title { 
        font-size: 2.25rem; 
        font-weight: 700; 
        color: #0F172A; 
        margin-bottom: 2rem;
        border-bottom: 2px solid #E2E8F0;
        padding-bottom: 1rem;
    }
    .stTextArea textarea, .stFileUploader { 
        background-color: #FFFFFF !important; 
        border: 1px solid #CBD5E1 !important; 
        border-radius: 6px !important; 
    }
    .stButton>button { 
        background-color: #0F172A !important; 
        color: #FFFFFF !important; 
        font-weight: 600 !important; 
        font-size: 1rem !important; 
        padding: 10px 20px !important; 
        border-radius: 6px !important; 
        border: none !important;
        transition: background-color 0.2s ease;
        width: 100%;
    }
    .stButton>button:hover { 
        background-color: #1E293B !important; 
    }
    .report-card { 
        background-color: #FFFFFF; 
        border-radius: 8px; 
        padding: 2rem; 
        border: 1px solid #E2E8F0; 
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05); 
        margin-top: 1.5rem; 
    }
    .report-card h2 { color: #0F172A !important; font-size: 1.5rem; border-bottom: 1px solid #E2E8F0; padding-bottom: 0.5rem; margin-top: 0; }
    .report-card h3 { color: #334155 !important; font-size: 1.2rem; margin-top: 1.5rem; }
    
    /* Custom style rules for the metrics dashboard box */
    [data-testid="stMetricSimpleValue"] {
        font-size: 2rem !important;
        font-weight: 700 !important;
        color: #0F172A !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- 3. FREE OPENAI-COMPATIBLE PROCESSING ENGINE ---
def analyze_resume_dossier(resume, job_description):
    """Queries Groq ecosystem leveraging OpenAI SDK bindings with structured criteria."""
    try:
        # Check Streamlit Cloud Secrets first, fall back to local background .env file
        if "GROQ_API_KEY" in st.secrets:
            api_key = st.secrets["GROQ_API_KEY"]
        else:
            api_key = os.getenv("GROQ_API_KEY")
            
        if not api_key:
            return None, "Error: The application was unable to find your GROQ_API_KEY inside the background configuration layers."
        
        client = OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=api_key.strip()
        )
        
        prompt = f"""
        You are an expert technical recruiter. Analyze the candidate resume against the target job requirements.
        
        Job Requirements:
        {job_description if job_description else 'General Job Application'}
        
        Candidate Resume:
        {resume}
        
        You MUST respond completely and strictly in valid raw JSON format. Do not write any conversational text or markdown blocks outside the JSON layout. 
        
        Your JSON layout structure must match this exact design schema:
        {{
            "score_clarity": [Integer between 1 and 10],
            "score_skills": [Integer between 1 and 10],
            "score_experience": [Integer between 1 and 10],
            "score_improvements": [Integer between 1 and 10],
            "text_clarity": "Bullet points discussing text readability and visual design structure.",
            "text_skills": "Bullet points discussing technical/soft skill grouping and ATS keyword gaps.",
            "text_experience": "Bullet points evaluating work descriptions, usage of action verbs, and numerical metrics.",
            "text_improvements": "Bullet points detailing critical immediate adjustments based on target requirements.",
            "decision": "STATUS: SELECT, HOLD, or REJECT",
            "conclusion": "A comprehensive analytical breakdown of why this status was selected, what core areas holding them back must be addressed, and an ultimate recommendation."
        }}
        """
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        
        # Load string into a manageable python dictionary format 
        data_packet = json.loads(response.choices[0].message.content)
        return data_packet, None
    except Exception as e:
        return None, f"Ecosystem Routing Connection Error: {e}"

def parse_pdf(uploaded_file):
    """Extracts text components cleanly out of an uploaded PDF."""
    try:
        reader = PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        st.error(f"Error parsing PDF file structure: {e}")
        return None

# --- 4. CORE INTERACTIVE DASHBOARD STRUCTURE ---
st.markdown('<div class="main-title">💼 AI Resume Optimizer Pro</div>', unsafe_allow_html=True)

col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.markdown("### 📋 Target Job Profile")
    job_desc_input = st.text_area(
        "Job Description / Core Requirements (Optional):", 
        height=260, 
        placeholder="Paste target responsibilities, or leave empty for a general application review..."
    )

with col_right:
    st.markdown("### 📤 Candidate Document")
    uploaded_pdf_file = st.file_uploader(
        "Upload Resume (PDF format only):", 
        type=["pdf"]
    )
    if uploaded_pdf_file:
        st.success(f"Attached file: {uploaded_pdf_file.name}")

st.markdown("<br>", unsafe_allow_html=True)

# --- 5. COMPILING & COMPUTE CONTEXT TRACKER ---
if st.button("Run Profile Analysis", type="primary"):
    if not uploaded_pdf_file:
        st.warning("Please submit a candidate resume to evaluate.")
    else:
        status_bar = st.progress(0)
        status_text = st.empty()
        
        status_text.text("Extracting text components from document layout...")
        status_bar.progress(30)
        extracted_resume_text = parse_pdf(uploaded_pdf_file)
        
        if extracted_resume_text:
            status_text.text("Processing custom evaluation frameworks over secure layers...")
            status_bar.progress(70)
            
            report_data, system_error = analyze_resume_dossier(extracted_resume_text, job_desc_input)
            
            status_bar.progress(100)
            status_text.empty()
            status_bar.empty()
            
            if system_error:
                st.error(system_error)
            elif report_data:
                st.toast("Analysis successfully complete.", icon="✅")
                st.markdown('## 📈 Analysis Intelligence Dossier')
                
                # Dynamic Interlocking Metric Dashboard row layout setup
                metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
                with metric_col1:
                    st.metric(label="📄 Content Impact", value=f"{report_data.get('score_clarity')}/10")
                with metric_col2:
                    st.metric(label="🎯 Skills Alignment", value=f"{report_data.get('score_skills')}/10")
                with metric_col3:
                    st.metric(label="💼 Work Experience", value=f"{report_data.get('score_experience')}/10")
                with metric_col4:
                    st.metric(label="🚀 Room to Optimize", value=f"{report_data.get('score_improvements')}/10")
                
                # Beautiful text display architecture card
                with st.container():
                    st.markdown('<div class="report-card">', unsafe_allow_html=True)
                    
                    # Section 1
                    st.markdown("### 📄 1. Content Clarity and Impact")
                    st.markdown(report_data.get('text_clarity'))
                    
                    # Section 2
                    st.markdown("### 🎯 2. Skills Presentation")
                    st.markdown(report_data.get('text_skills'))
                    
                    # Section 3
                    st.markdown("### 💼 3. Experience Description")
                    st.markdown(report_data.get('text_experience'))
                    
                    # Section 4
                    st.markdown("### 🚀 4. Specific Improvements")
                    st.markdown(report_data.get('text_improvements'))
                    
                    st.markdown("<hr style='border: 1px solid #E2E8F0; margin-top:2rem; margin-bottom:2rem;'>", unsafe_allow_html=True)
                    
                    # Section 5: The Interactive Conclusion Matrix
                    st.markdown("## 🏁 Executive Conclusion Matrix")
                    
                    decision_status = report_data.get('decision', 'STATUS: UNKNOWN').upper()
                    if "SELECT" in decision_status:
                        st.success(f"**{decision_status}**")
                    elif "HOLD" in decision_status:
                        st.warning(f"**{decision_status}**")
                    else:
                        st.error(f"**{decision_status}**")
                        
                    st.markdown(report_data.get('conclusion'))
                    
                    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

# --- 6. COMPENSATION ALIGNMENT SIMULATOR INTERACTIVE MODULE ---
st.markdown("### 📈 Compensation Range Alignment Simulator")
with st.container():
    col_sim1, col_sim2 = st.columns(2, gap="large")
    with col_sim1:
        base_salary = st.slider("Market Base Salary Baseline ($)", min_value=40000, max_value=250000, value=90000, step=5000)
        ats_match = st.slider("Calculated Keyword Match Alignment (%)", min_value=0, max_value=100, value=60, step=5)
        gaps_resolved = st.checkbox("Assume Missing Qualifications Restructured?", value=False)
    with col_sim2:
        match_premium = 1 + ((ats_match // 10) * 0.035)
        skills_premium = 0.10 if gaps_resolved else 0.0
        projected_compensation = base_salary * (match_premium + skills_premium)
        st.markdown("<br>", unsafe_allow_html=True)
        st.metric(
            label="Projected Optimizable Compensation Valuation", 
            value=f"${projected_compensation:,.2f}",
            delta=f"+${(projected_compensation - base_salary):,.2f} Optimization Delta" if projected_compensation > base_salary else None
        )