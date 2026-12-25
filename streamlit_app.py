
# import streamlit as st
# import requests

# # --------------------------------------------------
# # PAGE CONFIGURATION
# # --------------------------------------------------

# st.set_page_config(
#     page_title="Student Wellbeing | Assessment",
#     page_icon="",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# API_URL = "http://127.0.0.1:8000/predict"

# # --------------------------------------------------
# # CUSTOM CSS
# # --------------------------------------------------

# st.markdown("""
# <style>
#     @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

#     * {
#         font-family: 'Inter', sans-serif;
#     }

#     .stApp {
#         background-color: #F5F7FA;
#     }

#     [data-testid="stSidebar"] {
#         background-color: #142235;
#     }

#     [data-testid="stSidebar"] * {
#         color: #FFFFFF !important;
#     }

#     .main-header {
#         font-size: 30px;
#         font-weight: 700;
#         color: #172B4D;
#         margin-bottom: 5px;
#     }

#     .sub-header {
#         color: #667085;
#         font-size: 14px;
#         margin-bottom: 25px;
#     }

#     .section-title {
#         font-size: 18px;
#         font-weight: 600;
#         color: #172B4D;
#         margin: 15px 0;
#     }

#     .result-card {
#         background: white;
#         padding: 25px;
#         border-radius: 12px;
#         border: 1px solid #E4E7EC;
#         margin-top: 15px;
#     }

#     .result-label {
#         color: #667085;
#         font-size: 13px;
#     }

#     .result-value {
#         font-size: 26px;
#         font-weight: 700;
#         color: #172B4D;
#         margin-top: 8px;
#     }

#     div.stButton > button {
#         background-color: #176B68;
#         color: white;
#         border: none;
#         border-radius: 7px;
#         padding: 12px 25px;
#         font-weight: 600;
#         width: 100%;
#     }

#     div.stButton > button:hover {
#         background-color: #105451;
#         color: white;
#     }

#     .disclaimer {
#         background: #FFF8E7;
#         border-left: 4px solid #D9A441;
#         padding: 14px;
#         border-radius: 5px;
#         color: #745A24;
#         font-size: 12px;
#         margin-top: 20px;
#     }
# </style>
# """, unsafe_allow_html=True)


# # --------------------------------------------------
# # SIDEBAR
# # --------------------------------------------------

# with st.sidebar:
#     st.markdown("## StudentWell")
#     st.caption("STUDENT WELLBEING ANALYTICS")

#     st.divider()

#     st.markdown("### Navigation")
#     st.markdown("▣  Assessment")
#     st.markdown("◈  Prediction")

#     st.divider()

#     st.caption("MACHINE LEARNING PROJECT")
#     st.caption("Powered by Random Forest")


# # --------------------------------------------------
# # MAIN HEADER
# # --------------------------------------------------

# st.markdown(
#     '<div class="main-header">Student Assessment</div>',
#     unsafe_allow_html=True
# )

# st.markdown(
#     '<div class="sub-header">'
#     'Enter the student feature values to generate an ML model prediction.'
#     '</div>',
#     unsafe_allow_html=True
# )

# st.info(
#     "Current API accepts 12 preprocessed numerical features. "
#     "Enter encoded and standardized values, not raw student categories."
# )


# # --------------------------------------------------
# # INPUT FORM
# # --------------------------------------------------

# with st.form("student_assessment"):

#     st.markdown(
#         '<div class="section-title">01. Personal Information</div>',
#         unsafe_allow_html=True
#     )

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         gender = st.number_input(
#             "Gender (encoded)",
#             value=0.0,
#             format="%.4f"
#         )

#     with col2:
#         age = st.number_input(
#             "Age (standardized)",
#             value=0.0,
#             format="%.4f"
#         )

#     with col3:
#         family_background = st.number_input(
#             "Family Background (encoded/scaled)",
#             value=0.0,
#             format="%.4f"
#         )

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         relationship_status = st.number_input(
#             "Relationship Status",
#             value=0.0,
#             format="%.4f"
#         )

#     with col2:
#         marital_status = st.number_input(
#             "Marital Status",
#             value=0.0,
#             format="%.4f"
#         )

#     with col3:
#         living_style = st.number_input(
#             "Living Style",
#             value=0.0,
#             format="%.4f"
#         )

#     st.divider()

#     st.markdown(
#         '<div class="section-title">02. Academic Information</div>',
#         unsafe_allow_html=True
#     )

#     col1, col2 = st.columns(2)

#     with col1:
#         current_semester = st.number_input(
#             "Current Semester (standardized)",
#             value=0.0,
#             format="%.4f"
#         )

#     with col2:
#         cgpa = st.number_input(
#             "CGPA (standardized)",
#             value=0.0,
#             format="%.4f"
#         )

#     st.divider()

#     st.markdown(
#         '<div class="section-title">03. Lifestyle & Health Information</div>',
#         unsafe_allow_html=True
#     )

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         friend_circle = st.number_input(
#             "Friend Circle",
#             value=0.0,
#             format="%.4f"
#         )

#     with col2:
#         health_condition = st.number_input(
#             "Health Condition",
#             value=0.0,
#             format="%.4f"
#         )

#     with col3:
#         cost_without_study = st.number_input(
#             "Cost Without Study",
#             value=0.0,
#             format="%.4f"
#         )

#     home_division = st.number_input(
#         "Home Division",
#         value=0.0,
#         format="%.4f"
#     )

#     st.divider()

#     submitted = st.form_submit_button(
#         "Generate Prediction",
#         use_container_width=True
#     )


# # --------------------------------------------------
# # API INTEGRATION
# # --------------------------------------------------

# if submitted:

#     payload = {
#         "gender": gender,
#         "age": age,
#         "family_background": family_background,
#         "relationship_status": relationship_status,
#         "marital_status": marital_status,
#         "living_style": living_style,
#         "current_semester": current_semester,
#         "cgpa": cgpa,
#         "friend_circle": friend_circle,
#         "health_condition": health_condition,
#         "cost_without_study": cost_without_study,
#         "home_division": home_division
#     }

#     with st.spinner("Processing student information..."):

#         try:
#             response = requests.post(
#                 API_URL,
#                 json=payload,
#                 timeout=30
#             )

#             if response.status_code == 200:

#                 result = response.json()

#                 st.divider()
#                 st.markdown("## Prediction Results")

#                 prediction = result["prediction"]
#                 probability = result.get("probability")

#                 col1, col2 = st.columns(2)

#                 with col1:
#                     st.markdown(
#                         '<div class="result-card">'
#                         '<div class="result-label">MODEL PREDICTION</div>'
#                         f'<div class="result-value">Class {prediction}</div>'
#                         '</div>',
#                         unsafe_allow_html=True
#                     )

#                 with col2:
#                     st.markdown(
#                         '<div class="result-card">'
#                         '<div class="result-label">CLASS 1 PROBABILITY</div>'
#                         f'<div class="result-value">'
#                         f'{probability * 100:.2f}%'
#                         f'</div>'
#                         '</div>',
#                         unsafe_allow_html=True
#                     ) if probability is not None else st.info(
#                         "Probability is not available."
#                     )

#                 if prediction == 1:
#                     st.warning(
#                         "The model predicted class 1. "
#                         "This result does not establish depression."
#                     )
#                 else:
#                     st.success(
#                         "The model predicted class 0. "
#                         "This does not rule out depression."
#                     )

#                 if probability is not None:
#                     st.markdown("### Model Probability")
#                     st.progress(float(probability))

#                 st.markdown(
#                     f'<div class="disclaimer">{result["disclaimer"]}</div>',
#                     unsafe_allow_html=True
#                 )

#             else:
#                 st.error(
#                     f"API Error {response.status_code}: {response.text}"
#                 )

#         except requests.exceptions.ConnectionError:
#             st.error(
#                 "Cannot connect to FastAPI. "
#                 "Please start your backend server first."
#             )

#         except requests.exceptions.Timeout:
#             st.error("API request timed out. Please try again.")

#         except (KeyError, ValueError, TypeError):
#             st.error("Invalid response received from the API.")


# # --------------------------------------------------
# # FOOTER
# # --------------------------------------------------

# st.divider()

# st.caption(
#     "Student Depression Detection | "
#     "FastAPI + Streamlit + Random Forest"
# )

# st.caption(
#     "Educational and research purposes only. "
#     "Not a clinical diagnostic tool."
# )
# 111111111111111111111111111111111111111111111111111111111111111111111111111111111


import streamlit as st
import requests

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Student Wellbeing | Research Portal",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000/predict"


# ==========================================================
# 2. CUSTOM STYLING
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');

* {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F7F8FA;
    color: #182230;
}

[data-testid="stSidebar"] {
    background: #101D2D;
    border-right: 1px solid #26384B;
}

[data-testid="stSidebar"] * {
    color: #E8EDF3;
}

[data-testid="stSidebar"] .stCaption {
    color: #9EACBC !important;
}

.main .block-container {
    padding: 2.2rem 3rem;
    max-width: 1500px;
}

.top-label {
    color: #16877D;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.page-title {
    font-size: 32px;
    font-weight: 700;
    color: #172B43;
    margin-top: 8px;
}

.page-description {
    color: #758195;
    font-size: 14px;
    margin-top: 5px;
    margin-bottom: 25px;
}

.section-heading {
    color: #172B43;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 4px;
}

.section-description {
    color: #8A94A4;
    font-size: 12px;
    margin-bottom: 18px;
}

.panel {
    background: #FFFFFF;
    border: 1px solid #E5E9EF;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 16px;
}

.panel-title {
    color: #182B42;
    font-size: 15px;
    font-weight: 700;
}

.panel-subtitle {
    color: #8792A2;
    font-size: 12px;
    margin-top: 5px;
}

.side-heading {
    font-size: 19px;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 2px;
}

.side-caption {
    font-size: 10px;
    color: #91A5B8;
    letter-spacing: 1.5px;
}

.side-info {
    background: #1B2B3F;
    padding: 15px;
    border-radius: 9px;
    border: 1px solid #2A4057;
    margin-top: 20px;
}

.result-heading {
    color: #172B43;
    font-size: 22px;
    font-weight: 700;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: #147D73;
    color: white;
    border: none;
    border-radius: 7px;
    height: 46px;
    font-weight: 600;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #10665E;
    color: white;
    border: none;
}

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E5E9EF;
    padding: 18px;
    border-radius: 10px;
}

div[data-testid="stMetricLabel"] {
    color: #778395;
}

div[data-testid="stMetricValue"] {
    color: #172B43;
}

hr {
    border-color: #E5E9EF;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown(
        '<div class="side-heading">STUDENT WELL</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="side-caption">RESEARCH & ANALYTICS</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Workspace")

    st.markdown("**01  Assessment Portal**")
    st.caption("Student information and model input")

    st.markdown("**02  Prediction Analysis**")
    st.caption("Model-generated output")

    st.divider()

    st.markdown("### Model Information")

    st.markdown("""
    <div class="side-info">
        <div style="font-size:11px;color:#91A5B8;">ALGORITHM</div>
        <div style="font-size:15px;font-weight:600;margin-top:5px;">
            Random Forest
        </div>
        <div style="font-size:11px;color:#91A5B8;margin-top:14px;">
            BACKEND
        </div>
        <div style="font-size:14px;font-weight:600;margin-top:5px;">
            FastAPI
        </div>
        <div style="font-size:11px;color:#91A5B8;margin-top:14px;">
            FRONTEND
        </div>
        <div style="font-size:14px;font-weight:600;margin-top:5px;">
            Streamlit
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("EDUCATIONAL ML PROJECT")
    st.caption("Version 1.0.0")


# ==========================================================
# 4. PAGE HEADER
# ==========================================================

st.markdown(
    '<div class="top-label">STUDENT WELLBEING / ASSESSMENT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="page-title">Assessment Portal</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="page-description">'
    'Enter the required student feature values and submit them '
    'to the machine learning prediction service.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================================
# 5. API STATUS
# ==========================================================

try:
    health_response = requests.get(
        "http://127.0.0.1:8000/health",
        timeout=3
    )

    if health_response.status_code == 200:
        st.success("Prediction service is connected.")
    else:
        st.warning("Prediction service returned an unexpected status.")

except requests.exceptions.RequestException:
    st.error("Backend disconnected. Start your FastAPI server first.")


st.divider()


# ==========================================================
# 6. MAIN LAYOUT
# ==========================================================

left_panel, right_panel = st.columns(
    [1.8, 1],
    gap="large"
)


# ==========================================================
# 7. STUDENT INPUT FORM
# ==========================================================

with left_panel:

    st.markdown(
        '<div class="section-heading">Student Information</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">'
        'Complete all feature fields using preprocessed numerical values.'
        '</div>',
        unsafe_allow_html=True
    )

    with st.form("assessment_form"):

        # Personal information
        st.markdown("#### 01 / Personal Information")

        col1, col2 = st.columns(2)

        with col1:
            gender = st.number_input(
                "Gender",
                value=0.0,
                format="%.4f"
            )

            family_background = st.number_input(
                "Family Background",
                value=0.0,
                format="%.4f"
            )

            marital_status = st.number_input(
                "Marital Status",
                value=0.0,
                format="%.4f"
            )

            relationship_status = st.number_input(
                "Relationship Status",
                value=0.0,
                format="%.4f"
            )

        with col2:
            age = st.number_input(
                "Age",
                value=0.0,
                format="%.4f"
            )

            living_style = st.number_input(
                "Living Style",
                value=0.0,
                format="%.4f"
            )

            friend_circle = st.number_input(
                "Friend Circle",
                value=0.0,
                format="%.4f"
            )

            home_division = st.number_input(
                "Home Division",
                value=0.0,
                format="%.4f"
            )

        st.divider()

        # Academic information
        st.markdown("#### 02 / Academic Information")

        col1, col2 = st.columns(2)

        with col1:
            current_semester = st.number_input(
                "Current Semester",
                value=0.0,
                format="%.4f"
            )

        with col2:
            cgpa = st.number_input(
                "CGPA",
                value=0.0,
                format="%.4f"
            )

        st.divider()

        # Health information
        st.markdown("#### 03 / Health & Financial Information")

        col1, col2 = st.columns(2)

        with col1:
            health_condition = st.number_input(
                "Health Condition",
                value=0.0,
                format="%.4f"
            )

        with col2:
            cost_without_study = st.number_input(
                "Cost Without Study",
                value=0.0,
                format="%.4f"
            )

        st.markdown("")
        submitted = st.form_submit_button(
            "Submit Assessment",
            use_container_width=True
        )


# ==========================================================
# 8. INFORMATION PANEL
# ==========================================================

with right_panel:

    st.markdown(
        '<div class="panel-title">Assessment Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="panel-subtitle">'
        'Machine learning based student wellbeing research.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("")

    st.metric(
        label="Input Features",
        value="12"
    )

    st.metric(
        label="ML Algorithm",
        value="Random Forest"
    )

    st.metric(
        label="Prediction Service",
        value="FastAPI"
    )

    st.divider()

    st.markdown("#### How it works")

    st.markdown("""
    **01 — Input**

    Student feature values are collected.

    **02 — Processing**

    Data is passed to the trained ML model.

    **03 — Prediction**

    The model returns its predicted class and, if available, probability.
    """)

    st.divider()

    st.markdown("#### Important Information")

    st.caption(
        "This interface is designed for educational and research "
        "purposes. Model predictions are not clinical diagnoses."
    )


# ==========================================================
# 9. PREDICTION API INTEGRATION
# ==========================================================


# ==========================================================
# 9. PREDICTION API INTEGRATION
# ==========================================================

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

    try:
        with st.spinner("Generating model prediction..."):

            response = requests.post(
                API_URL,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=30
            )

        if response.status_code == 200:

            result = response.json()

            prediction = result["prediction"]
            probability = result.get("probability")

            st.divider()
            st.markdown("## Prediction Analysis")
            st.success("Prediction generated successfully!")

            result_col1, result_col2 = st.columns(2)

            with result_col1:
                st.metric(
                    label="Predicted Class",
                    value=str(prediction)
                )

            with result_col2:
                if probability is not None:
                    st.metric(
                        label="Class 1 Probability",
                        value=f"{probability * 100:.2f}%"
                    )
                else:
                    st.metric(
                        label="Probability",
                        value="Unavailable"
                    )

            if prediction == 1:
                st.warning(
                    "The model predicted class 1. "
                    "This is not a clinical diagnosis."
                )

            elif prediction == 0:
                st.info(
                    "The model predicted class 0. "
                    "This does not rule out depression."
                )

            if probability is not None and 0 <= probability <= 1:
                st.markdown("#### Class 1 Probability")
                st.progress(float(probability))

            st.markdown("#### Model Response")

            with st.expander("View complete API response"):
                st.json(result)

            st.caption(result.get("disclaimer", ""))

        else:
            st.error(f"API Error: {response.status_code}")

            try:
                st.json(response.json())
            except ValueError:
                st.code(response.text)

    except requests.exceptions.ConnectionError:
        st.error("FastAPI backend is not reachable.")

    except requests.exceptions.Timeout:
        st.error("API request timed out.")

    except requests.exceptions.RequestException as e:
        st.error(f"Request failed: {e}")

    except (ValueError, KeyError, TypeError) as e:
        st.error(f"Invalid API response: {e}")


# ==========================================================
# 10. FOOTER
# ==========================================================


# ==========================================================
# 10. FOOTER
# ==========================================================

st.divider()

footer_left, footer_right = st.columns(2)

with footer_left:
    st.caption("STUDENT WELLBEING RESEARCH PORTAL")

with footer_right:
    st.caption(
        "For educational and research purposes only."
    )
