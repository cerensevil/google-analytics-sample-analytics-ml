# Google Analytics Sample Analysis & Machine Learning (ENG)

## Overview
This project is an end-to-end data analytics and machine learning study based on the Google Analytics Sample dataset.  
The project covers the full analytics lifecycle, including data cleaning with BigQuery SQL, exploratory data analysis (EDA), user behavior analysis, and machine learning models for conversion prediction.

The main objective is to understand user acquisition, traffic sources, on-site behavior, and to build predictive models that estimate conversion likelihood using session-level data.


## Dataset
- **Source:** Google Analytics Sample Dataset (BigQuery)
- **Granularity:** Session-level data
- **Size:** ~900,000+ sessions
- **Key Dimensions:** source, medium, channel group, device, geography
- **Key Metrics:** pageviews, bounces, session duration, transactions, revenue


## Project Scope
The project addresses the following analytical questions:

- Which acquisition channels drive the most valuable traffic?
- How do users behave on the website after landing?
- What behavioral patterns distinguish converting and non-converting users?
- Can conversion probability be predicted using session-level features?


## Analysis Workflow

### 1. Data Exploration & Initial Inspection
- Loading the Google Analytics Sample data from BigQuery
- Inspecting dataset structure, size, and variables
- Missing value analysis and basic statistical summaries
- Initial assessment of acquisition and behavioral features  
(Notebook: `bigquery_data_exploration.ipynb`)

### 2. Creating a Clean Analysis Table in BigQuery
- Processing raw Google Analytics data directly in BigQuery
- Cleaning and transforming acquisition and session-level metrics
- Creating a final analysis-ready table for downstream analytics
- Persisting the `cleaned_acquisition_data` table in BigQuery  
(SQL: `cleaned_acquisition_data.sql`)

### 3. Data Processing & Feature Engineering (Python)
- Loading the cleaned BigQuery table into the Python environment
- Data preprocessing and feature engineering steps
- Preparing session-level metrics for analysis and modeling
- Creating the conversion label (`transactions > 0`)
- Producing clean datasets for modeling and advanced analysis  
(Notebook: `data_processing.ipynb`)

### 4. Acquisition & Traffic Analysis
- Analysis of traffic sources, mediums, and channel groups
- Comparing acquisition channels based on engagement and conversion metrics
- Device and geographic performance analysis  
(Notebook: `acquisition_traffic_analysis.ipynb`)

### 5. Behavior & Engagement Analysis
- Analysis of pageviews, bounce behavior, and session duration
- Evaluation of session quality and engagement metrics
- Behavioral comparison of converting vs non-converting sessions  
(SQL: `behavior_metrics.sql` and notebook outputs)

### 6. Session Duration Clustering
- Applying K-Means clustering using session duration and engagement features
- Identifying distinct behavioral session segments
- Interpreting cluster characteristics  
(Notebook: `session_duration_clustering.ipynb`)

### 7. Conversion Prediction Models
- Feature selection for conversion modeling
- Building Random Forest and XGBoost classification models
- Model evaluation using accuracy, precision, recall, F1-score, and ROC-AUC
- Addressing class imbalance in conversion data  
(Notebook: `conversion_prediction_models.ipynb`)



## Project Structure

 ```text
google-analytics-sample-analysis-ml/
│
├── notebooks/
│ ├── bigquery_data_exploration.ipynb
│ ├── data_processing.ipynb
│ ├── acquisition_traffic_analysis.ipynb
│ ├── conversion_prediction_models.ipynb
│ └── session_duration_clustering.ipynb
│
├── sql/
│ ├── acquisition_cleaning.sql
│ └── behavior_metrics.sql
│
├── streamlit_project
│ ├── pages
│   ├── Conversion_Prediction_Models
│   └── Session_Quality_Prediction_Models
│
├── README.md
├── SETUP.md
├── requirements.txt
└── .gitignore
```


## Technologies Used
- Python (Pandas, NumPy, Scikit-learn, XGBoost)
- BigQuery SQL
- Jupyter Notebook
- Machine Learning (Classification, Clustering)
- Streamlit (planned for dashboard development)


## Key Outcomes
- Identified high-performing acquisition channels and traffic sources
- Analyzed user engagement and behavioral patterns
- Built and evaluated machine learning models for conversion prediction
- Created a scalable project structure suitable for dashboard deployment
- Streamlit dashboard for interactive visualization


## Setup
See `SETUP.md` for environment setup and execution details.


---



# Google Analytics Sample Analysis & Machine Learning (Türkçe)

## Genel Bakış
Bu proje, Google Analytics Sample veri seti kullanılarak gerçekleştirilen uçtan uca bir veri analitiği ve makine öğrenmesi çalışmasıdır.  
Proje kapsamında BigQuery SQL ile veri temizleme, Python ile keşifsel veri analizi (EDA), kullanıcı davranış analizi ve dönüşüm tahminine yönelik makine öğrenmesi modelleri geliştirilmiştir.

Projenin temel amacı; kullanıcı kazanımı, trafik kaynakları ve site içi davranışları analiz etmek ve oturum bazlı veriler kullanarak dönüşüm olasılığını tahmin edebilen modeller oluşturmaktır.

---

## Veri Seti
- **Kaynak:** Google Analytics Sample Dataset (BigQuery)
- **Seviye:** Oturum (session) bazlı veriler
- **Büyüklük:** ~900.000+ oturum
- **Temel Boyutlar:** source, medium, channel group, device, geography
- **Temel Metrikler:** pageviews, bounces, session duration, transactions, revenue

---

## Proje Kapsamı
Bu projede aşağıdaki analitik sorular ele alınmıştır:

- Hangi kullanıcı kazanım kanalları daha değerli trafik getiriyor?
- Kullanıcılar siteye geldikten sonra nasıl davranıyor?
- Dönüşüm yapan ve yapmayan kullanıcılar hangi davranışsal farklılıklara sahip?
- Oturum bazlı özellikler kullanılarak dönüşüm olasılığı tahmin edilebilir mi?

---


## Analiz Akışı

### 1. Veri Keşfi ve İlk İnceleme
- Google Analytics Sample verisinin BigQuery üzerinden yüklenmesi
- Veri setinin yapısı, boyutu ve değişkenlerinin incelenmesi
- Eksik değer analizi ve temel istatistiksel özetler
- Kullanıcı kazanımı ve davranış değişkenlerinin ilk değerlendirmesi  
(Notebook: `bigquery_data_exploration.ipynb`)

### 2. BigQuery Üzerinde Temiz Veri Tablosu Oluşturma
- Ham Google Analytics verilerinin BigQuery üzerinde işlenmesi
- Acquisition ve session bazlı metriklerin temizlenmesi
- Analizlerde kullanılacak nihai tablonun oluşturulması
- `cleaned_acquisition_data` tablosunun BigQuery’de kalıcı olarak üretilmesi  
(SQL: `cleaned_acquisition_data.sql`)

### 3. Veri Temizleme ve Özellik Hazırlama (Python)
- BigQuery’den çekilen temiz verinin Python ortamına alınması
- Feature engineering ve veri ön işleme adımları
- Oturum (session) bazlı metriklerin düzenlenmesi
- Dönüşüm etiketi oluşturulması (`transactions > 0`)
- Modelleme ve ileri analizler için hazır veri setlerinin oluşturulması  
(Notebook: `data_processing.ipynb`)

### 4. Kullanıcı Kazanımı ve Trafik Analizi
- Trafik kaynakları, medium ve channel group bazlı analizler
- Kullanıcı kazanım kanallarının etkileşim ve dönüşüm performanslarının karşılaştırılması
- Cihaz ve coğrafi kırılımlarda performans analizi  
(Notebook: `acquisition_traffic_analysis.ipynb`)

### 5. Davranış ve Etkileşim Analizi
- Sayfa görüntüleme, bounce davranışı ve oturum süresi analizleri
- Oturum kalitesi ve etkileşim metriklerinin değerlendirilmesi
- Dönüşüm yapan ve yapmayan oturumların davranışsal karşılaştırması  
(SQL: `behavior_metrics.sql` ve notebook çıktıları)

### 6. Oturum Süresi Kümeleme Analizi
- Oturum süresi ve etkileşim metrikleri kullanılarak K-Means kümeleme
- Farklı oturum davranış segmentlerinin belirlenmesi
- Küme özelliklerinin yorumlanması  
(Notebook: `session_duration_clustering.ipynb`)

### 7. Dönüşüm Tahmin Modelleri
- Dönüşüm tahmini için özellik seçimi
- Random Forest ve XGBoost sınıflandırma modellerinin kurulması
- Accuracy, precision, recall, F1-score ve ROC-AUC metrikleri ile model değerlendirmesi
- Dengesiz sınıf dağılımının ele alınması  
(Notebook: `conversion_prediction_models.ipynb`)

---

## Proje Yapısı

 ```text
google-analytics-sample-analysis-ml/
│
├── notebooks/
│ ├── bigquery_data_exploration.ipynb
│ ├── data_processing.ipynb
│ ├── acquisition_traffic_analysis.ipynb
│ ├── conversion_prediction_models.ipynb
│ └── session_duration_clustering.ipynb
│
├── sql/
│ ├── acquisition_cleaning.sql
│ └── behavior_metrics.sql
│
├── streamlit_project
│ ├── pages
│   ├── Conversion_Prediction_Models
│   └── Session_Quality_Prediction_Models
│
├── README.md
├── SETUP.md
├── requirements.txt
└── .gitignore
```


---

## Kullanılan Teknolojiler
- Python (Pandas, NumPy, Scikit-learn, XGBoost)
- BigQuery SQL
- Jupyter Notebook
- Makine Öğrenmesi 
- Streamlit 

---

## Temel Çıktılar
- Yüksek performanslı kullanıcı kazanım kanallarının belirlenmesi
- Kullanıcı etkileşimi ve davranış desenlerinin analizi
- Dönüşüm tahmini için makine öğrenmesi modellerinin geliştirilmesi ve değerlendirilmesi
- Dashboard geliştirmeye uygun, ölçeklenebilir proje yapısının oluşturulması

---

## Kurulum
Ortam kurulumu ve çalıştırma adımları için `SETUP.md` dosyasına bakınız.






