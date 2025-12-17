import streamlit as st
import pandas as pd
from utils import extract_text_from_pdf, clean_text, extract_skills
from model import train_model, predict_role, get_job_recommendations
from genai import get_ai_feedback

# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("📄 AI Resume Analyzer & Job Recommendation System")
st.markdown("### 🚀 Unlock Your Career Potential with AI")

# Sidebar
st.sidebar.header("Upload Resume")
uploaded_file = st.sidebar.file_uploader("Upload your Resume (PDF)", type=["pdf"])

# Initialize Model
@st.cache_resource
def load_ml_model():
    return train_model()

model = load_ml_model()

if uploaded_file is not None:
    try:
        # Resume Processing
        with st.spinner('Analyzing Resume...'):
            # 1. Extract Text
            raw_text = extract_text_from_pdf(uploaded_file)
            cleaned_text = clean_text(raw_text)
            
            # 2. Extract Skills
            skills = extract_skills(cleaned_text)
            
            # 3. Predict Role
            predicted_role = predict_role(model, skills)
            recommendations = get_job_recommendations(predicted_role)

        # Layout: 2 Columns
        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("### 🛠️ Extracted Skills")
            if skills:
                st.write(", ".join([f"`{skill}`" for skill in skills]))
            else:
                st.warning("No skills detected. Try adding more technical keywords to your resume.")
                
            st.markdown("### 🎯 Predicted Job Role")
            st.success(f"**{predicted_role}**")
            
            st.markdown("### 💼 Recommended Job Titles")
            for job in recommendations:
                st.write(f"- {job}")

        with col2:
            st.markdown("### 🤖 AI Feedback & Analysis")
            if st.button("Get AI Analysis"):
                with st.spinner('Generating AI Feedback...'):
                    feedback = get_ai_feedback(raw_text, predicted_role)
                    st.markdown(feedback)
        
        # Expander for Raw Text
        with st.expander("See Extracted Resume Text"):
            st.text(raw_text)

    except Exception as e:
        st.error(f"An error occurred: {e}")

else:
    st.info("👆 Please upload a PDF resume to get started.")
    
    # Demo Description
    st.markdown("---")
    st.markdown("""
    ### How it works:
    1. **Upload Resume**: Upload your CV in PDF format.
    2. **Skill Extraction**: The system scans for technical and soft skills.
    3. **Role Prediction**: Machine Learning predicts the best job role for you.
    4. **AI Feedback**: Get personalized improvement tips using Generative AI.
    """)
