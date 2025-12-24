"""
Session Quality Prediction - 3-Category Classification
Real-time model training from BigQuery
Logistic Regression, Random Forest, Gradient Boosting
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)
from google.cloud import bigquery
from google.oauth2 import service_account

st.set_page_config(page_title="Session Quality Models", page_icon="🤖", layout="wide")

st.title("🤖 Session Quality Prediction Models")
st.markdown("### 3-Category Classification - Logistic Regression, Random Forest, Gradient Boosting")
st.markdown("---")

# Session Quality Details
st.markdown("## 📊 Session Quality Classification Details")

st.markdown("### Target Variable: 3-Category")

col1, col2, col3 = st.columns(3)

with col1:
    st.error("#### 0 = Low Quality")
    st.markdown("""
    <div style='font-size: 17px;'>
    <b>Session Duration: 0-2 minutes</b>
    
    • 718,985 sessions (79.6%)<br>
    • Quick exits<br>
    • Low engagement<br>
    • <b>Model Performance: ✅ Excellent</b><br>
    &nbsp;&nbsp;→ Recall: 97%<br>
    &nbsp;&nbsp;→ Precision: 92%
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.warning("#### 1 = Medium Quality")
    st.markdown("""
    <div style='font-size: 17px;'>
    <b>Session Duration: 2-10 minutes</b>
    
    • 129,896 sessions (14.4%)<br>
    • Medium level engagement<br>
    • Limited browsing<br>
    • <b>Model Performance: ⚠️ Medium</b><br>
    &nbsp;&nbsp;→ Recall: 58%<br>
    &nbsp;&nbsp;→ Precision: 64%
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.success("#### 2 = High Quality")
    st.markdown("""
    <div style='font-size: 17px;'>
    <b>Session Duration: 10+ minutes</b>
    
    • 54,772 sessions (6.1%)<br>
    • Deep engagement<br>
    • Extended browsing<br>
    • <b>Model Performance: ⚠️ Low</b><br>
    &nbsp;&nbsp;→ Recall: 35%<br>
    &nbsp;&nbsp;→ Precision: 77%<br>
    &nbsp;&nbsp;→ Class imbalance effect
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Load data from BigQuery
@st.cache_data
def load_data():
    """BigQuery'den veri çek"""
    import os
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    key_path = os.path.join(project_root, 'ga-sample-project-2025-b03bed072637.json')
    
    credentials = service_account.Credentials.from_service_account_file(key_path)
    client = bigquery.Client(credentials=credentials, project=credentials.project_id)
    
    query = """
    SELECT 
      pageviews,
      hits,
      timeOnSite,
      bounces,
      is_bounce,
      newVisits,
      is_new_visitor,
      has_transaction,
      deviceCategory,
      session_duration_minutes,
      isMobile
    FROM 
      `ga-sample-project-2025.Google_Analytics_Sample.cleaned_behavior_data`
    WHERE 
      date BETWEEN '20160801' AND '20170801'
      AND session_duration_minutes IS NOT NULL
      AND pageviews > 0
    """
    
    df = client.query(query).to_dataframe()
    return df

@st.cache_data
def train_models(df, test_size=0.2, selected_features=None):
    """3 modeli eğit ve sonuçları döndür"""
    
    df = df.copy()
    
    # Quality label oluştur
    df['quality_label'] = pd.cut(
        df['session_duration_minutes'],
        bins=[0, 2, 10, float('inf')],
        labels=[0, 1, 2],
        include_lowest=True
    ).astype(int)
    
    # Feature Engineering
    df['pageview_hit_ratio'] = df['pageviews'] / (df['hits'] + 0.001)
    df['interaction_score'] = df['pageviews'] * 0.7 + df['hits'] * 0.3
    df['hits_per_pageview'] = df['hits'] / (df['pageviews'] + 0.001)
    
    # Eksik değerleri doldur
    numeric_cols = ['bounces', 'newVisits']
    for col in numeric_cols:
        df[col] = df[col].fillna(0)
    
    categorical_cols = ['deviceCategory']
    for col in categorical_cols:
        df[col] = df[col].fillna('Unknown')
    
    # One-Hot Encoding
    device_dummies = pd.get_dummies(df['deviceCategory'], prefix='device')
    df = pd.concat([df, device_dummies], axis=1)
    
    # Feature selection
    numeric_features = [
        'pageviews', 'hits', 'bounces', 'newVisits',
        'pageview_hit_ratio', 'interaction_score', 'hits_per_pageview'
    ]
    
    boolean_features = ['is_bounce', 'is_new_visitor', 'has_transaction', 'isMobile']
    
    categorical_features = [
        col for col in df.columns 
        if col.startswith('device_')
    ]
    
    feature_cols = numeric_features + boolean_features + categorical_features
    feature_cols = [col for col in feature_cols if col in df.columns]
    
    # Kullanıcı tarafından seçilen feature'ları filtrele
    if selected_features is not None:
        feature_cols = [col for col in feature_cols if col in selected_features]
    
    X = df[feature_cols].copy()
    y = df['quality_label'].copy()
    
    X = X.fillna(0)
    X = X.replace([np.inf, -np.inf], 0)
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    
    # StandardScaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Model 1: Logistic Regression
    lr_model = LogisticRegression(max_iter=1000, random_state=42)
    lr_model.fit(X_train_scaled, y_train)
    y_train_pred_lr = lr_model.predict(X_train_scaled)
    y_test_pred_lr = lr_model.predict(X_test_scaled)
    
    # Model 2: Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1)
    rf_model.fit(X_train, y_train)
    y_train_pred_rf = rf_model.predict(X_train)
    y_test_pred_rf = rf_model.predict(X_test)
    
    # Model 3: Gradient Boosting
    gb_model = GradientBoostingClassifier(n_estimators=100, max_depth=5, random_state=42)
    gb_model.fit(X_train, y_train)
    y_train_pred_gb = gb_model.predict(X_train)
    y_test_pred_gb = gb_model.predict(X_test)
    
    # Sonuçları topla
    results = {
        'models': {
            'Logistic Regression': {'model': lr_model, 'y_train_pred': y_train_pred_lr, 'y_test_pred': y_test_pred_lr},
            'Random Forest': {'model': rf_model, 'y_train_pred': y_train_pred_rf, 'y_test_pred': y_test_pred_rf},
            'Gradient Boosting': {'model': gb_model, 'y_train_pred': y_train_pred_gb, 'y_test_pred': y_test_pred_gb}
        },
        'y_train': y_train,
        'y_test': y_test,
        'X_train': X_train,
        'X_test': X_test,
        'feature_cols': feature_cols,
        'quality_distribution': df['quality_label'].value_counts().sort_index()
    }
    
    return results

# Ana akış
try:
    with st.spinner("Loading data from BigQuery..."):
        df = load_data()
    
    total_sessions = len(df)
    st.success(f"✅ Data loaded: {total_sessions:,} sessions")
    
    # Feature Engineering önce yapılmalı (sidebar için liste oluşturmak için)
    df_preview = df.copy()
    
    # Quality label
    df_preview['quality_label'] = pd.cut(
        df_preview['session_duration_minutes'],
        bins=[0, 2, 10, float('inf')],
        labels=[0, 1, 2],
        include_lowest=True
    ).astype(int)
    
    # Feature Engineering
    df_preview['pageview_hit_ratio'] = df_preview['pageviews'] / (df_preview['hits'] + 0.001)
    df_preview['interaction_score'] = df_preview['pageviews'] * 0.7 + df_preview['hits'] * 0.3
    df_preview['hits_per_pageview'] = df_preview['hits'] / (df_preview['pageviews'] + 0.001)
    
    # One-Hot Encoding
    numeric_cols = ['bounces', 'newVisits']
    for col in numeric_cols:
        df_preview[col] = df_preview[col].fillna(0)
    
    categorical_cols = ['deviceCategory']
    for col in categorical_cols:
        df_preview[col] = df_preview[col].fillna('Unknown')
    
    device_dummies = pd.get_dummies(df_preview['deviceCategory'], prefix='device')
    df_preview = pd.concat([df_preview, device_dummies], axis=1)
    
    # Tüm feature listesi
    numeric_features = [
        'pageviews', 'hits', 'bounces', 'newVisits',
        'pageview_hit_ratio', 'interaction_score', 'hits_per_pageview'
    ]
    boolean_features = ['is_bounce', 'is_new_visitor', 'has_transaction', 'isMobile']
    categorical_features = [
        col for col in df_preview.columns 
        if col.startswith('device_')
    ]
    all_possible_features = numeric_features + boolean_features + categorical_features
    
    # Sidebar
    with st.sidebar:
        st.header("Dataset Information")
        
        st.metric("Total Sessions", f"{total_sessions:,}")
        
        st.markdown("---")
        
        st.subheader("Model Parameters")
        test_size = st.slider(
            "Test Size",
            min_value=0.1,
            max_value=0.5,
            value=0.2,
            step=0.05,
            help="Proportion of data used for testing"
        )
        train_size = 1 - test_size
        train_count = int(total_sessions * train_size)
        test_count = int(total_sessions * test_size)
        
        st.metric("Training Set", f"{train_count:,} ({train_size*100:.0f}%)")
        st.metric("Test Set", f"{test_count:,} ({test_size*100:.0f}%)")
        
        st.markdown("---")
        
        st.subheader("Feature Selection")
        
        # Expandable feature selection
        with st.expander("🔧 Customize Features", expanded=False):
            selected_features = st.multiselect(
                "Select Features to Use",
                options=all_possible_features,
                default=all_possible_features,
                help="Remove features you don't want to use for training"
            )
        
        st.metric("Selected Features", f"{len(selected_features)}/{len(all_possible_features)}")
        
        if len(selected_features) < 5:
            st.warning("⚠️ Select at least 5 features for meaningful results")
        
        st.markdown("---")
        
        st.subheader("Target Variable (3-Category)")
        st.write("""
        **0 = Low Quality (0-2 min)**
        - ~79.6% of sessions
        
        **1 = Medium Quality (2-10 min)**
        - ~14.4% of sessions
        
        **2 = High Quality (10+ min)**
        - ~6.1% of sessions
        """)
        
        st.markdown("---")
        
        st.info("""
        **Note:** timeOnSite feature is NOT used 
        to prevent data leakage!
        """)
    
    # Train models
    with st.spinner("Training models..."):
        results = train_models(df, test_size, selected_features if len(selected_features) >= 5 else None)
    
    # Feature bilgisi göster
    st.info(f"ℹ️ **Training with {len(results['feature_cols'])} features** (out of {len(all_possible_features)} possible)")
    
    st.markdown("---")
    st.header("Model Performance Comparison")
    
    # Metrikleri hesapla
    model_comparison = []
    
    for model_name, model_data in results['models'].items():
        train_acc = accuracy_score(results['y_train'], model_data['y_train_pred'])
        test_acc = accuracy_score(results['y_test'], model_data['y_test_pred'])
        precision = precision_score(results['y_test'], model_data['y_test_pred'], average='weighted')
        recall = recall_score(results['y_test'], model_data['y_test_pred'], average='weighted')
        f1 = f1_score(results['y_test'], model_data['y_test_pred'], average='weighted')
        overfitting = train_acc - test_acc
        
        model_comparison.append({
            'Model': model_name,
            'Train Accuracy': train_acc,
            'Test Accuracy': test_acc,
            'Precision': precision,
            'Recall': recall,
            'F1 Score': f1,
            'Overfitting': overfitting
        })
    
    model_results = pd.DataFrame(model_comparison)
    
    # Tablo gösterimi (önce)
    st.subheader("All Models Comparison")
    
    st.dataframe(
        model_results.style.format({
            'Train Accuracy': '{:.4f}',
            'Test Accuracy': '{:.4f}',
            'Precision': '{:.4f}',
            'Recall': '{:.4f}',
            'F1 Score': '{:.4f}',
            'Overfitting': '{:.4f}'
        }).background_gradient(subset=['Test Accuracy', 'F1 Score'], cmap='RdYlGn')
        .background_gradient(subset=['Overfitting'], cmap='RdYlGn_r'),
        use_container_width=True
    )
    
    st.info("""
    **Overfitting Check:**
    - If Train Accuracy >> Test Accuracy, there is overfitting
    - Overfitting < 0.001: No overfitting ✅
    - Overfitting > 0.05: Slight overfitting ⚠️
    - Overfitting > 0.1: Severe overfitting ❌
    """)
    
    st.markdown("---")
    
    # En iyi model (sonra)
    best_model_name = model_results.loc[model_results['Test Accuracy'].idxmax(), 'Model']
    best_acc = model_results.loc[model_results['Test Accuracy'].idxmax(), 'Test Accuracy']
    
    st.success(f"🏆 Best Model: **{best_model_name}** (Test Accuracy: **{best_acc:.4f}**)")
    
    # Performans metrikleri
    col1, col2, col3, col4 = st.columns(4)
    
    best_row = model_results[model_results['Model'] == best_model_name].iloc[0]
    
    with col1:
        st.metric("Test Accuracy", f"{best_row['Test Accuracy']:.4f}")
    with col2:
        st.metric("Precision (Weighted)", f"{best_row['Precision']:.4f}")
    with col3:
        st.metric("Recall (Weighted)", f"{best_row['Recall']:.4f}")
    with col4:
        st.metric("F1 Score (Weighted)", f"{best_row['F1 Score']:.4f}")
    
    st.markdown("---")
    
    # Model detayları - Tabs
    tab1, tab2, tab3 = st.tabs(["Logistic Regression", "Random Forest", "Gradient Boosting"])
    
    with tab1:
        st.subheader("📊 Logistic Regression")
        
        lr_data = results['models']['Logistic Regression']
        
        st.markdown("""
        **Model Details:**
        - Simple and fast baseline model
        - Uses StandardScaler for feature scaling
        - max_iter=1000 for convergence
        """)
        
        # Classification Report
        st.subheader("Classification Report")
        report = classification_report(
            results['y_test'], 
            lr_data['y_test_pred'], 
            target_names=['Low Quality', 'Medium Quality', 'High Quality'],
            output_dict=True
        )
        report_df = pd.DataFrame(report).transpose()
        st.dataframe(report_df.round(3), use_container_width=True)
        
        # Confusion Matrix
        st.subheader("Confusion Matrix")
        cm = confusion_matrix(results['y_test'], lr_data['y_test_pred'])
        
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=['Low', 'Medium', 'High'],
                    yticklabels=['Low', 'Medium', 'High'], ax=ax)
        ax.set_ylabel('Actual')
        ax.set_xlabel('Predicted')
        ax.set_title('Confusion Matrix - Logistic Regression')
        st.pyplot(fig)
        plt.close(fig)
    
    with tab2:
        st.subheader("🌲 Random Forest")
        
        rf_data = results['models']['Random Forest']
        
        st.markdown("""
        **Model Details:**
        - Ensemble of 100 decision trees
        - max_depth=10 to prevent overfitting
        - No scaling required
        """)
        
        # Classification Report
        st.subheader("Classification Report")
        report = classification_report(
            results['y_test'], 
            rf_data['y_test_pred'], 
            target_names=['Low Quality', 'Medium Quality', 'High Quality'],
            output_dict=True
        )
        report_df = pd.DataFrame(report).transpose()
        st.dataframe(report_df.round(3), use_container_width=True)
        
        # Feature Importance
        st.subheader("Feature Importance (Top 20)")
        
        feature_importance = pd.DataFrame({
            'feature': results['feature_cols'],
            'importance': rf_data['model'].feature_importances_
        }).sort_values('importance', ascending=False).head(20)
        
        fig, ax = plt.subplots(figsize=(10, 8))
        ax.barh(feature_importance['feature'], feature_importance['importance'], color='skyblue')
        ax.set_xlabel('Importance')
        ax.set_title('Top 20 Features - Random Forest')
        ax.invert_yaxis()
        st.pyplot(fig)
        plt.close(fig)
    
    with tab3:
        st.subheader("🚀 Gradient Boosting")
        
        gb_data = results['models']['Gradient Boosting']
        
        st.markdown("""
        **Model Details:**
        - Sequential ensemble learning
        - 100 estimators, max_depth=5
        - Usually achieves best accuracy
        """)
        
        # Classification Report
        st.subheader("Classification Report")
        report = classification_report(
            results['y_test'], 
            gb_data['y_test_pred'], 
            target_names=['Low Quality', 'Medium Quality', 'High Quality'],
            output_dict=True
        )
        report_df = pd.DataFrame(report).transpose()
        st.dataframe(report_df.round(3), use_container_width=True)
        
        # Feature Importance
        st.subheader("Feature Importance (Top 20)")
        
        feature_importance = pd.DataFrame({
            'feature': results['feature_cols'],
            'importance': gb_data['model'].feature_importances_
        }).sort_values('importance', ascending=False).head(20)
        
        fig, ax = plt.subplots(figsize=(10, 8))
        ax.barh(feature_importance['feature'], feature_importance['importance'], color='lightgreen')
        ax.set_xlabel('Importance')
        ax.set_title('Top 20 Features - Gradient Boosting')
        ax.invert_yaxis()
        st.pyplot(fig)
        plt.close(fig)
    
    # Class Distribution
    st.markdown("---")
    st.header("Class Distribution Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Target Variable Distribution")
        dist = results['quality_distribution']
        
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.bar(['Low Quality\n(0-2 min)', 'Medium Quality\n(2-10 min)', 'High Quality\n(10+ min)'], 
               dist.values, 
               color=['coral', 'skyblue', 'lightgreen'])
        ax.set_ylabel('Session Count')
        ax.set_title('Session Quality Distribution')
        ax.grid(axis='y', alpha=0.3)
        st.pyplot(fig)
        plt.close(fig)
    
    with col2:
        st.subheader("Class Imbalance Impact")
        st.write(f"""
        **Class Distribution:**
        - Low Quality (0): {dist[0]:,} sessions ({dist[0]/dist.sum()*100:.1f}%)
        - Medium Quality (1): {dist[1]:,} sessions ({dist[1]/dist.sum()*100:.1f}%)
        - High Quality (2): {dist[2]:,} sessions ({dist[2]/dist.sum()*100:.1f}%)
        
        **Model Performance:**
        - Low Quality: Excellent (majority class)
        - Medium Quality: Moderate (minority)
        - High Quality: Lower (rare class)
        
        Class imbalance affects recall for minority classes.
        """)

except Exception as e:
    st.error(f"❌ Error occurred: {str(e)}")
    st.info("Please check BigQuery connection and JSON key file.")

# Footer
st.markdown("---")
st.caption("Session Quality Prediction Models | 3-Category Classification | BigQuery Data")

