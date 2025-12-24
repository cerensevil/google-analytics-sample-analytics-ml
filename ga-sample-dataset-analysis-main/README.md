# Google Analytics Machine Learning Project

## 📊 Project Overview

This project implements machine learning models on Google Analytics sample dataset to predict user session quality and conversion probability. The project uses BigQuery as the data source and includes comprehensive data processing, analysis, and interactive dashboard capabilities.

## 🎯 Main Features

### 1. **Session Quality Prediction** 🎯
- **Purpose:** Predict quality of user sessions based on engagement metrics
- **Model Type:** 3-Category Classification (Low, Medium, High Quality)
- **Models:** Logistic Regression, Random Forest, Gradient Boosting
- **Accuracy:** ~87.7%
- **Categories:**
  - Low Quality (0-2 minutes) - 79.6% of sessions
  - Medium Quality (2-10 minutes) - 14.4% of sessions  
  - High Quality (10+ minutes) - 6.1% of sessions

### 2. **Conversion Prediction** 💰
- **Purpose:** Predict conversion (purchase) probability
- **Model Type:** Binary Classification
- **Models:** XGBoost, Random Forest
- **Accuracy:** ~96%
- **Classes:**
  - Converted (Purchased)
  - Not Converted (Not Purchased)

## 🏗️ Project Structure

```
google_analytics_sample_dataset/
├── README.md                           # This file (English)
├── README_TR.md                        # Turkish documentation
├── bigquery_data_exploration.ipynb     # Data discovery and gap analysis
├── data_processing.ipynb               # Feature engineering pipeline
├── session_duration_clustering.ipynb   # K-means clustering analysis
├── ga-sample-project-2025-b03bed072637.json  # BigQuery service account key
└── streamlit_project/                  # Interactive dashboard
    ├── 1__Overview.py                  # Main dashboard page
    └── pages/
        ├── Session_Quality_Prediction_Models.py
        └── Conversion_Prediction_Models.py
```

## 📈 Data Pipeline

### **Data Source**
- **BigQuery Project:** `ga-sample-project-2025`
- **Dataset:** `Google_Analytics_Sample`
- **Tables:** 366 `ga_sessions_*` tables (Aug 2016 - Aug 2017)
- **Total Sessions:** ~900K sessions
- **Data Size:** ~2.9GB

### **Feature Engineering**
The `data_processing.ipynb` creates a cleaned dataset with 22 engineered features:

**Behavioral Features:**
- `session_duration`, `pageviews`, `bounces`, `hits`
- `time_on_site`, `avg_session_duration`

**Quality Metrics:**
- `session_quality` (3-category classification)
- `bounce_rate`, `pages_per_session`

**Traffic Features:**
- `device_category`, `channel_group`, `source`, `medium`
- `country`, `city`, `browser`, `operating_system`

**Conversion Features:**
- `transactions`, `revenue`, `converted` (binary)

## 🔍 Analysis Notebooks

### 1. **bigquery_data_exploration.ipynb**
- BigQuery dataset and schema discovery
- Data availability analysis for different analysis types
- Page performance data exploration
- Event tracking data assessment
- Navigation flow analysis
- Identifies missing analysis areas

### 2. **data_processing.ipynb**
- Comprehensive ETL pipeline
- Feature engineering from raw GA sessions
- Data cleaning and validation
- Creates `cleaned_behavior_data` table in BigQuery

### 3. **session_duration_clustering.ipynb**
- K-means clustering analysis on session patterns
- Elbow method for optimal cluster selection
- 4-cluster solution with detailed analysis
- Cluster characteristics and business insights

## 🚀 Dashboard (Streamlit)

Interactive web application with real-time BigQuery integration:

### **Features:**
- **Overview Page:** Project summary and model comparisons
- **Session Quality Models:** Interactive predictions and model performance
- **Conversion Prediction:** XGBoost vs RandomForest comparison
- **Real-time Data:** Direct BigQuery connectivity

### **Run Dashboard:**
```bash
cd streamlit_project
streamlit run 1__Overview.py
```

**Access:** `http://localhost:8502`

## 🛠️ Technology Stack

- **Data Storage:** Google BigQuery
- **Data Processing:** pandas, numpy
- **Machine Learning:** scikit-learn, XGBoost
- **Clustering:** K-means (scikit-learn)
- **Dashboard:** Streamlit
- **Visualization:** matplotlib, seaborn, plotly
- **Authentication:** Google Cloud service account
- **Language:** Python 3.9+

## 📋 Setup Instructions

### **1. Prerequisites**
```bash
pip install pandas numpy scikit-learn xgboost streamlit
pip install google-cloud-bigquery google-auth matplotlib seaborn
```

### **2. BigQuery Setup**
1. Ensure `ga-sample-project-2025-b03bed072637.json` service account key is in project root
2. BigQuery project: `ga-sample-project-2025`
3. Dataset: `Google_Analytics_Sample`

### **3. Run Data Processing**
```bash
jupyter notebook data_processing.ipynb
# Execute all cells to create cleaned_behavior_data table
```

### **4. Launch Dashboard**
```bash
cd streamlit_project
streamlit run 1__Overview.py
```

## 📊 Model Performance

### **Session Quality Classification**
- **Overall Accuracy:** 87.7%
- **Low Quality (Class 0):** Precision 92%, Recall 97%
- **Medium Quality (Class 1):** Precision 64%, Recall 58%  
- **High Quality (Class 2):** Precision 77%, Recall 35%
- **Challenge:** Class imbalance (79.6% low quality sessions)

### **Conversion Prediction**
- **XGBoost Accuracy:** ~96%
- **Random Forest Accuracy:** ~95%
- **ROC-AUC:** >0.95
- **Challenge:** Highly imbalanced dataset (~2% conversion rate)

## 📈 Business Impact

### **Session Quality Insights:**
- Identify high-value users with deep engagement
- Optimize content for medium-quality sessions
- Reduce bounce rate for low-quality sessions

### **Conversion Predictions:**
- Target high-conversion probability users
- Optimize marketing spend allocation  
- Personalize user experience based on conversion likelihood

## 🔮 Future Enhancements

### **Planned Analysis Areas:**
- **Page Performance Analysis:** Most visited pages, time per page, exit rates
- **Event Tracking Analysis:** User interaction patterns, event funnels
- **Navigation Flow Analysis:** Site navigation paths, landing page optimization
- **Advanced Engagement Metrics:** Device/channel performance analysis

### **Model Improvements:**
- Address class imbalance with advanced techniques
- Feature selection optimization
- Hyperparameter tuning
- Ensemble methods exploration

## 📝 Data Quality & Validation

- **Data Coverage:** Aug 2016 - Aug 2017 (366 daily tables)
- **Missing Data Handling:** Comprehensive NULL value treatment
- **Feature Validation:** Statistical validation of engineered features
- **Model Validation:** Train/test split with cross-validation

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-analysis`)
3. Commit changes (`git commit -am 'Add new analysis'`)
4. Push to branch (`git push origin feature/new-analysis`)
5. Create Pull Request

## 📄 License

This project is for educational and portfolio purposes. Google Analytics sample dataset is used under Google's terms of service.

## 📞 Contact

- **Project:** Google Analytics ML Analysis
- **Technology:** BigQuery + Python + Streamlit
- **Year:** 2025

---

**Note:** This project demonstrates end-to-end machine learning pipeline from raw Google Analytics data to production-ready predictive models with interactive dashboard capabilities.