"""
Conversion Prediction Model Comparison
XGBoost vs RandomForest
"""

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder, LabelEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, accuracy_score, precision_score, recall_score, f1_score
from xgboost import XGBClassifier
import xgboost as xgb
import matplotlib.pyplot as plt
import seaborn as sns
from google.cloud import bigquery
from google.oauth2 import service_account

# Page configuration
st.set_page_config(
    page_title="Conversion Prediction Models",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Conversion Prediction Models")
st.markdown("### XGBoost vs RandomForest")
st.markdown("---")

# Data loading
@st.cache_data
def load_data():
    """Fetch data from BigQuery - JSON key authentication"""
    import os
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    key_path = os.path.join(project_root, 'ga-sample-project-2025-b03bed072637.json')
    
    credentials = service_account.Credentials.from_service_account_file(key_path)
    client = bigquery.Client(credentials=credentials, project=credentials.project_id)
    
    query = """
    SELECT *
    FROM `ga-sample-project-2025.Google_Analytics_Sample.cleaned_acquisition_data`
    """
    
    df = client.query(query).to_dataframe()
    return df

@st.cache_data
def train_xgboost_model(df, test_size=0.2, selected_features=None):
    """Train XGBoost model"""
    df = df.fillna({
        'pageviews': 0,
        'bounces': 0,
        'time_on_site': 0,
        'session_quality': 0,
        'transactions': 0,
        'device_category': 'Unknown',
        'channel_group': 'Unknown',
        'source': 'Unknown',
        'medium': 'Unknown',
        'country': 'Unknown'
    })
    
    df['converted'] = (df['transactions'] > 0).astype(int)
    
    feature_cols_numeric = ['pageviews', 'bounces', 'time_on_site', 'session_quality']
    feature_cols_categorical = ['device_category', 'channel_group', 'source', 'medium', 'country']
    all_features = feature_cols_numeric + feature_cols_categorical
    
    if selected_features is not None:
        all_features = [f for f in all_features if f in selected_features]
    
    X = df[all_features].copy()
    y = df['converted'].copy()
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    
    X_train_enc = X_train.copy()
    X_test_enc = X_test.copy()
    label_encoders = {}
    
    for col in feature_cols_categorical:
        if col in X_train_enc.columns:
            le = LabelEncoder()
            all_unique_values = pd.concat([X_train[col], X_test[col]]).astype(str).unique()
            le.fit(all_unique_values)
            X_train_enc[col] = le.transform(X_train[col].astype(str))
            X_test_enc[col] = le.transform(X_test[col].astype(str))
            label_encoders[col] = le
    
    xgb_model = XGBClassifier(
        n_estimators=500,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric='logloss',
        random_state=42,
        scale_pos_weight=20
    )
    
    xgb_model.fit(X_train_enc, y_train)
    
    y_pred = xgb_model.predict(X_test_enc)
    y_proba = xgb_model.predict_proba(X_test_enc)[:, 1]
    
    return {
        'model': xgb_model,
        'y_test': y_test,
        'y_pred': y_pred,
        'y_proba': y_proba,
        'X_test': X_test,
        'conversion_rate': y.mean()
    }

@st.cache_data
def train_random_forest_model(df, test_size=0.2, selected_features=None):
    """Train RandomForest model"""
    df = df.fillna({
        'pageviews': 0,
        'bounces': 0,
        'time_on_site': 0,
        'session_quality': 0,
        'transactions': 0,
        'device_category': 'Unknown',
        'channel_group': 'Unknown',
        'source': 'Unknown',
        'medium': 'Unknown',
        'country': 'Unknown'
    })
    
    df['converted'] = (df['transactions'] > 0).astype(int)
    
    feature_cols_numeric = ['pageviews', 'bounces', 'time_on_site', 'session_quality']
    feature_cols_categorical = ['device_category', 'channel_group', 'source', 'medium', 'country']
    all_features = feature_cols_numeric + feature_cols_categorical
    
    if selected_features is not None:
        all_features = [f for f in all_features if f in selected_features]
    
    X = df[all_features].copy()
    y = df['converted'].copy()
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    
    numeric_transformer = Pipeline(steps=[('scaler', StandardScaler())])
    categorical_transformer = Pipeline(steps=[('onehot', OneHotEncoder(handle_unknown='ignore'))])
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, feature_cols_numeric),
            ('cat', categorical_transformer, feature_cols_categorical)
        ]
    )
    
    rf_model = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        random_state=42,
        n_jobs=-1,
        class_weight='balanced'
    )
    
    clf = Pipeline(steps=[
        ('preprocess', preprocessor),
        ('model', rf_model)
    ])
    
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    y_proba = clf.predict_proba(X_test)[:, 1]
    
    return {
        'model': clf,
        'y_test': y_test,
        'y_pred': y_pred,
        'y_proba': y_proba,
        'X_test': X_test,
        'conversion_rate': y.mean()
    }

# Main flow
try:
    with st.spinner("Loading data from BigQuery..."):
        df = load_data()
    
    total_sessions = len(df)
    total_conversions = (df['transactions'] > 0).sum()
    conversion_rate = (total_conversions / total_sessions) * 100
    
    # Sidebar - Veri Seti Bilgileri
    with st.sidebar:
        st.header("Dataset Information")
        
        st.metric("Total Sessions", f"{total_sessions:,}")
        st.metric("Total Conversions", f"{total_conversions:,}")
        st.metric("Conversion Rate", f"{conversion_rate:.2f}%")
        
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
        st.info(f"Train: {(1-test_size)*100:.0f}% | Test: {test_size*100:.0f}%")
        
        st.markdown("---")
        
        st.subheader("Feature Selection")
        
        all_possible_features = [
            'pageviews', 'bounces', 'time_on_site', 'session_quality',
            'device_category', 'channel_group', 'source', 'medium', 'country'
        ]
        
        with st.expander("🔧 Customize Features", expanded=False):
            selected_features = st.multiselect(
                "Select Features to Use",
                options=all_possible_features,
                default=all_possible_features,
                help="Remove features you don't want to use for training"
            )
        
        st.metric("Selected Features", f"{len(selected_features)}/{len(all_possible_features)}")
        
        if len(selected_features) < 3:
            st.warning("⚠️ Select at least 3 features")
        
        st.markdown("---")
        
        st.info("""
        **Features:**
        - pageviews, bounces
        - time_on_site, session_quality
        - device_category, channel_group
        - source, medium, country
        """)
    
    st.success(f"✅ Data loaded: {total_sessions:,} sessions")
    
    # Model comparison headers
    st.markdown("---")
    st.header("Model Performance Comparison")
    
    # Her iki modeli de eğit
    with st.spinner("Training models..."):
        xgb_results = train_xgboost_model(df, test_size, selected_features if len(selected_features) >= 3 else None)
        rf_results = train_randomforest_model(df, test_size, selected_features if len(selected_features) >= 3 else None)
    
    # Model performans karşılaştırması
    st.subheader("All Models Comparison")
    
    xgb_accuracy = accuracy_score(xgb_results['y_test'], xgb_results['y_pred'])
    xgb_precision = precision_score(xgb_results['y_test'], xgb_results['y_pred'], average='weighted')
    xgb_recall = recall_score(xgb_results['y_test'], xgb_results['y_pred'], average='weighted')
    xgb_f1 = f1_score(xgb_results['y_test'], xgb_results['y_pred'], average='weighted')
    xgb_roc_auc = roc_auc_score(xgb_results['y_test'], xgb_results['y_proba'])
    
    rf_accuracy = accuracy_score(rf_results['y_test'], rf_results['y_pred'])
    rf_precision = precision_score(rf_results['y_test'], rf_results['y_pred'], average='weighted')
    rf_recall = recall_score(rf_results['y_test'], rf_results['y_pred'], average='weighted')
    rf_f1 = f1_score(rf_results['y_test'], rf_results['y_pred'], average='weighted')
    rf_roc_auc = roc_auc_score(rf_results['y_test'], rf_results['y_proba'])
    
    model_comparison = pd.DataFrame({
        'Model': ['XGBoost', 'RandomForest'],
        'Test Accuracy': [xgb_accuracy, rf_accuracy],
        'Precision': [xgb_precision, rf_precision],
        'Recall': [xgb_recall, rf_recall],
        'F1 Score': [xgb_f1, rf_f1],
        'ROC-AUC': [xgb_roc_auc, rf_roc_auc]
    })
    
    st.dataframe(
        model_comparison.style.format({
            'Test Accuracy': '{:.4f}',
            'Precision': '{:.4f}',
            'Recall': '{:.4f}',
            'F1 Score': '{:.4f}',
            'ROC-AUC': '{:.4f}'
        }).background_gradient(subset=['Test Accuracy', 'F1 Score', 'ROC-AUC'], cmap='RdYlGn'),
        use_container_width=True
    )
    
    st.info("""
    **Performance Metrics:**
    - **Accuracy:** Overall correctness
    - **Precision:** Correct positive predictions
    - **Recall:** Captured positive cases
    - **F1 Score:** Harmonic mean of precision & recall
    - **ROC-AUC:** Model discrimination ability
    """)
    
    st.markdown("---")
    
    # Model detayları - Tab yapısı
    tab1, tab2 = st.tabs(["XGBoost Model", "RandomForest Model"])
    
    with tab1:
        st.subheader("🚀 XGBoost Conversion Prediction")
        
        st.markdown("""
        **Model Details:**
        - Gradient Boosting based fast and powerful model
        - scale_pos_weight=20 for class imbalance
        - 500 trees, max_depth=6, learning_rate=0.05
        """)
        
        # Classification Report
        st.subheader("Classification Report")
        report = classification_report(xgb_results['y_test'], xgb_results['y_pred'], output_dict=True)
        report_df = pd.DataFrame(report).transpose()
        st.dataframe(report_df.round(3), use_container_width=True)
        
        # Confusion Matrix
        st.subheader("Confusion Matrix")
        cm = confusion_matrix(xgb_results['y_test'], xgb_results['y_pred'])
        
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                    xticklabels=['Not Converted', 'Converted'],
                    yticklabels=['Not Converted', 'Converted'], ax=ax)
        ax.set_ylabel('Actual')
        ax.set_xlabel('Predicted')
        st.pyplot(fig)
        plt.close(fig)
    
    with tab2:
        st.subheader("🌲 RandomForest Conversion Prediction")
        
        st.markdown("""
        **Model Details:**
        - Ensemble of 200 trees
        - Pipeline with StandardScaler and OneHotEncoder
        - Balanced class weights
        """)
        
        # Classification Report
        st.subheader("Classification Report")
        report = classification_report(rf_results['y_test'], rf_results['y_pred'], output_dict=True)
        report_df = pd.DataFrame(report).transpose()
        st.dataframe(report_df.round(3), use_container_width=True)
        
        # Confusion Matrix
        st.subheader("Confusion Matrix")
        cm = confusion_matrix(rf_results['y_test'], rf_results['y_pred'])
        
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Greens',
                    xticklabels=['Not Converted', 'Converted'],
                    yticklabels=['Not Converted', 'Converted'], ax=ax)
        ax.set_ylabel('Actual')
        ax.set_xlabel('Predicted')
        st.pyplot(fig)
        plt.close(fig)

except Exception as e:
    st.error(f"❌ Error occurred: {str(e)}")
    st.info("Please check BigQuery connection and JSON key file.")

st.markdown("---")
st.caption("Conversion Prediction Models | Binary Classification | BigQuery Data")

