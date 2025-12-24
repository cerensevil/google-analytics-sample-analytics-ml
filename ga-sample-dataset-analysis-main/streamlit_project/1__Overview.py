"""
Google Analytics Sample Dataset Machine Learning Models
"""

import streamlit as st

# Sayfa konfigurasyonu
st.set_page_config(
    page_title="Google Analytics Sample Dataset ML Models",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Header with logo
col1, col2 = st.columns([1, 5])

with col1:
    # Google Analytics logo
    st.image("https://www.gstatic.com/analytics-suite/header/suite/v2/ic_analytics.svg", width=80)

with col2:
    st.title("Google Analytics ML Models")
    st.markdown("### Machine Learning Model Comparison Dashboard")

st.markdown("---")

# Two Main Projects
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🎯 Session Quality Prediction")
    st.markdown("""
    **Purpose:** Predict quality of user sessions
    
    **Model:** 3-Category Classification
    - Low Quality (0-2 minutes)
    - Medium Quality (2-10 minutes)  
    - High Quality (10+ minutes)
    
    **Modeller:** Logistic Regression, Random Forest, Gradient Boosting
    
    **Accuracy:** ~87.7%
    """)

with col2:
    st.markdown("### 💰 Conversion Prediction")
    st.markdown("""
    **Purpose:** Predict conversion (purchase) probability
    
    **Model:** Binary Classification
    - Converted (Purchased)
    - Not Converted (Not Purchased)
    
    **Modeller:** XGBoost, Random Forest
    
    **Accuracy:** ~96%
    """)

st.markdown("---")

st.markdown("""
## 📊 Project Summary

This dashboard presents two core ML models on Google Analytics sample dataset:

### **Session Quality**
Quality classification based on time users spend on the site.
Used to identify users with deep engagement.

### **Conversion Prediction**
Predict which sessions will lead to conversion (purchase).
Used to optimize marketing strategies.

---

**Technology Stack:**
- BigQuery (Data storage and querying)
- scikit-learn (ML models)
- Streamlit (Dashboard)
- Python 3.9+
""")

st.markdown("---")
st.caption("Google Analytics Sample Dataset | Machine Learning Models | 2025")
