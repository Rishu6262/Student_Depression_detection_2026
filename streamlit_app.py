
import streamlit as st
import requests

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Wellbeing | Assessment",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000/predict"

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    * {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: #F5F7FA;
    }

    [data-testid="stSidebar"] {
        background-color: #142235;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    .main-header {
        font-size: 30px;
        font-weight: 700;
        color: #172B4D;
        margin-bottom: 5px;
    }

    .sub-header {
        color: #667085;
        font-size: 14px;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 18px;
        font-weight: 600;
        color: #172B4D;
        margin: 15px 0;
    }

    .result-card {
        background: white;
        padding: 25px;
        border-radius: 12px;
        border: 1px solid #E4E7EC;
        margin-top: 15px;
    }

    .result-label {
        color: #667085;
        font-size: 13px;
    }

    .result-value {
        font-size: 26px;
        font-weight: 700;
        color: #172B4D;
        margin-top: 8px;
    }

    div.stButton > button {
        background-color: #176B68;
        color: white;
        border: none;
        border-radius: 7px;
        padding: 12px 25px;
        font-weight: 600;
        width: 100%;
    }

    div.stButton > button:hover {
        background-color: #105451;
        color: white;
    }

    .disclaimer {
        background: #FFF8E7;
        border-left: 4px solid #D9A441;
        padding: 14px;
        border-radius: 5px;
        color: #745A24;
        font-size: 12px;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.markdown("## StudentWell")
    st.caption("STUDENT WELLBEING ANALYTICS")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("▣  Assessment")
    st.markdown("◈  Prediction")

    st.divider()

    st.caption("MACHINE LEARNING PROJECT")
    st.caption("Powered by Random Forest")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-header">Student Assessment</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-header">'
    'Enter the student feature values to generate an ML model prediction.'
    '</div>',
    unsafe_allow_html=True
)

st.info(
    "Current API accepts 12 preprocessed numerical features. "
    "Enter encoded and standardized values, not raw student categories."
)


# --------------------------------------------------
# INPUT FORM
# --------------------------------------------------

with st.form("student_assessment"):

    st.markdown(
        '<div class="section-title">01. Personal Information</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.number_input(
            "Gender (encoded)",
            value=0.0,
            format="%.4f"
        )

    with col2:
        age = st.number_input(
            "Age (standardized)",
            value=0.0,
            format="%.4f"
        )

    with col3:
        family_background = st.number_input(
            "Family Background (encoded/scaled)",
            value=0.0,
            format="%.4f"
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        relationship_status = st.number_input(
            "Relationship Status",
            value=0.0,
            format="%.4f"
        )

    with col2:
        marital_status = st.number_input(
            "Marital Status",
            value=0.0,
            format="%.4f"
        )

    with col3:
        living_style = st.number_input(
            "Living Style",
            value=0.0,
            format="%.4f"
        )

    st.divider()

    st.markdown(
        '<div class="section-title">02. Academic Information</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        current_semester = st.number_input(
            "Current Semester (standardized)",
            value=0.0,
            format="%.4f"
        )

    with col2:
        cgpa = st.number_input(
            "CGPA (standardized)",
            value=0.0,
            format="%.4f"
        )

    st.divider()

    st.markdown(
        '<div class="section-title">03. Lifestyle & Health Information</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        friend_circle = st.number_input(
            "Friend Circle",
            value=0.0,
            format="%.4f"
        )

    with col2:
        health_condition = st.number_input(
            "Health Condition",
            value=0.0,
            format="%.4f"
        )

    with col3:
        cost_without_study = st.number_input(
            "Cost Without Study",
            value=0.0,
            format="%.4f"
        )

    home_division = st.number_input(
        "Home Division",
        value=0.0,
        format="%.4f"
    )

    st.divider()

    submitted = st.form_submit_button(
        "Generate Prediction",
        use_container_width=True
    )


# --------------------------------------------------
# API INTEGRATION
# --------------------------------------------------

if submitted:

    payload = {
        "gender": gender,
        "age": age,
        "family_background": family_background,
        "relationship_status": relationship_status,
        "marital_status": marital_status,
        "living_style": living_style,
        "current_semester": current_semester,
        "cgpa": cgpa,
        "friend_circle": friend_circle,
        "health_condition": health_condition,
        "cost_without_study": cost_without_study,
        "home_division": home_division
    }

    with st.spinner("Processing student information..."):

        try:
            response = requests.post(
                API_URL,
                json=payload,
                timeout=30
            )

            if response.status_code == 200:

                result = response.json()

                st.divider()
                st.markdown("## Prediction Results")

                prediction = result["prediction"]
                probability = result.get("probability")

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(
                        '<div class="result-card">'
                        '<div class="result-label">MODEL PREDICTION</div>'
                        f'<div class="result-value">Class {prediction}</div>'
                        '</div>',
                        unsafe_allow_html=True
                    )

                with col2:
                    st.markdown(
                        '<div class="result-card">'
                        '<div class="result-label">CLASS 1 PROBABILITY</div>'
                        f'<div class="result-value">'
                        f'{probability * 100:.2f}%'
                        f'</div>'
                        '</div>',
                        unsafe_allow_html=True
                    ) if probability is not None else st.info(
                        "Probability is not available."
                    )

                if prediction == 1:
                    st.warning(
                        "The model predicted class 1. "
                        "This result does not establish depression."
                    )
                else:
                    st.success(
                        "The model predicted class 0. "
                        "This does not rule out depression."
                    )

                if probability is not None:
                    st.markdown("### Model Probability")
                    st.progress(float(probability))

                st.markdown(
                    f'<div class="disclaimer">{result["disclaimer"]}</div>',
                    unsafe_allow_html=True
                )

            else:
                st.error(
                    f"API Error {response.status_code}: {response.text}"
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to FastAPI. "
                "Please start your backend server first."
            )

        except requests.exceptions.Timeout:
            st.error("API request timed out. Please try again.")

        except (KeyError, ValueError, TypeError):
            st.error("Invalid response received from the API.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Student Depression Detection | "
    "FastAPI + Streamlit + Random Forest"
)

st.caption(
    "Educational and research purposes only. "
    "Not a clinical diagnostic tool."
)
