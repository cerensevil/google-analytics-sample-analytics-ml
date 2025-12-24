# Setup Instructions for Contributors

## Prerequisites
- Python 3.9+
- Google Cloud Account
- BigQuery access

## Local Development Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd google_analytics_sample_dataset
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. BigQuery Setup
1. Create a Google Cloud Project
2. Enable BigQuery API
3. Create a service account with BigQuery permissions
4. Download service account JSON key
5. Rename to `ga-sample-project-2025-b03bed072637.json` (or update file path in notebooks)
6. Place in project root directory

### 5. Data Setup
Run the data processing notebook to create cleaned dataset:
```bash
jupyter notebook data_processing.ipynb
```

### 6. Launch Dashboard
```bash
cd streamlit_project
streamlit run 1__Overview.py
```

## Important Notes
- Never commit the service account JSON key file
- The key file is included in .gitignore for security
- Use your own BigQuery project and dataset for development