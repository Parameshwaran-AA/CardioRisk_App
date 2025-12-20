import streamlit as st
import requests
import pandas as pd

# 1. PAGE CONFIGURATION
st.set_page_config(
    page_title="CardioCare | Clinical Portal",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2.CSS 
st.markdown("""
    <style>
    /* 1. Main Medical Background (Clinical Sky Blue) */
    .stApp {
        background-color: #EAF2F8 !important;
    }
    
    /* 2. Force ALL Labels & Text to Deep Hospital Navy */
    /* This targets the specific 'invisible' labels in your screenshot */
    label, p, span, .stMarkdown, [data-testid="stWidgetLabel"] p {
        color: #0B2447 !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        opacity: 1 !important;
    }

    /* 3. Headers Visibility */
    h1, h2, h3, h4, h5, h6 {
        color: #0B2447 !important;
        font-family: 'Helvetica Neue', Arial, sans-serif !important;
    }

    /* 4. Tab Visibility (Assessment / Analytics labels) */
    button[data-baseweb="tab"] p {
        color: #0B2447 !important;
        font-size: 18px !important;
    }

    /* 5. Clinical Input Container (White Card) */
    .clinical-card {
        background-color: #FFFFFF !important;
        padding: 35px;
        border-radius: 12px;
        border-left: 8px solid #2D31FA;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
        margin-bottom: 25px;
    }

    /* 6. Sidebar Specifics */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 2px solid #D5DBDB;
    }

    /* 7. Diagnostic Button Styling */
    .stButton>button {
        background-color: #2D31FA !important;
        color: white !important;
        font-weight: bold !important;
        height: 50px !important;
        border-radius: 8px !important;
        border: none !important;
        width: 100% !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. SIDEBAR (Patient Registry)
with st.sidebar:
    st.markdown("### 🏥 Provider Portal")
    st.image("https://cdn-icons-png.flaticon.com/512/2966/2966327.png", width=100)
    st.divider()
    
    age = st.slider("Patient Age", 18, 100, 50)
    st.write("") # Spacer
    sex = st.radio("Biological Sex", ["Male", "Female"], horizontal=True)
    
    st.divider()
    st.caption("**System: HIPAA Compliant Environment**")
    st.caption("**Model: XGBoost Classifier (F1: 0.87)**")

# 4. MAIN INTERFACE
st.title("🫀 CardioAI™ Diagnostics")
st.markdown("##### Professional Heart Disease Classification System")

tab1, tab2 = st.tabs(["📋 Clinical Assessment", "📊 System Analytics"])

with tab1:
    # Wrap all assessment fields in a Clinical Card
    st.markdown('<div class="clinical-card">', unsafe_allow_html=True)
    
    st.subheader("I. Physical Examination & Vitals")
    c1, c2, c3 = st.columns(3)
    with c1:
        trestbps = st.number_input("Resting Blood Pressure (mmHg)", 80, 200, 120)
        thalch = st.number_input("Maximum Heart Rate Achieved", 60, 220, 150)
    with c2:
        chol = st.number_input("Serum Cholestoral (mg/dl)", 100, 600, 200)
        fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ["FALSE", "TRUE"])
    with c3:
        restecg = st.selectbox("Resting ECG Results", ["normal", "lv hypertrophy", "st-t abnormality"])
        slope = st.selectbox("Peak Exercise ST Segment Slope", ["upsloping", "flat", "downsloping"])

    st.divider()

    st.subheader("II. Symptoms & Diagnostic Imaging")
    c4, c5, c6 = st.columns(3)
    with c4:
        cp = st.selectbox("Chest Pain Category", ["typical angina", "atypical angina", "non-anginal", "asymptomatic"])
        exang = st.selectbox("Exercise Induced Angina", ["FALSE", "TRUE"])
    with c5:
        oldpeak = st.slider("ST Depression (Relative to Rest)", 0.0, 6.0, 1.0)
        ca = st.selectbox("Major Vessels Colored by Fluoroscopy", [0.0, 1.0, 2.0, 3.0])
    with c6:
        thal = st.selectbox("Thalassemia Status", ["normal", "fixed defect", "reversable defect"])

    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("RUN COMPLETE DIAGNOSTIC ANALYSIS"):
        payload = {
            "age": age, "sex": sex, "cp": cp, "trestbps": trestbps, "chol": chol,
            "fbs": fbs, "restecg": restecg, "thalch": thalch, "exang": exang,
            "oldpeak": oldpeak, "slope": slope, "ca": ca, "thal": thal
        }
        
        with st.spinner("Processing clinical biomarkers via XGBoost model..."):
            try:
                # Hits the 'api' container name defined in docker-compose
                response = requests.post("http://api:8000/predict", json=payload)
                res = response.json()
                
                st.divider()
                st.subheader("Final Diagnostic Report")
                
                if res["prediction"] == 1:
                    st.error(f"### ⚠️ POSITIVE: {res['label']}")
                    st.warning("Urgent clinical follow-up is recommended.")
                else:
                    st.success(f"### ✅ NEGATIVE: {res['label']}")
                    st.info("Patient profile is within normal clinical variance.")

            except Exception:
                st.error("API Error: Backend inference service unreachable.")

with tab2:
    st.subheader("Performance Analytics")
    st.info("Winning Model: **XGBoost (Hyper-Optimized)**")
    st.write("Best Validation F1-Score: **0.8744**") 
    
    st.divider()
    # Comparison Chart from your DagsHub Results
    df_perf = pd.DataFrame({
        'Algorithm': ['XGBoost', 'Ridge', 'LightGBM', 'GradBoost'],
        'F1-Score': [0.8744, 0.8612, 0.8584, 0.8530]
    })
    st.bar_chart(df_perf, x='Algorithm', y='F1-Score')
    st.caption("Data source: Verified 16-experiment DagsHub log.")

st.divider()
