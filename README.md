# 📉 Customer Churn Intelligence System

An end-to-end **Customer Churn Intelligence** platform that goes beyond prediction to deliver **explainable insights and actionable retention intelligence** using **Machine Learning + GenAI**, powered by a **FastAPI backend** and an interactive **Streamlit frontend**.

This project demonstrates how churn models can be transformed into **decision-support systems** rather than isolated predictive notebooks.

---

##  Project Overview

Customer churn is one of the most critical business problems in banking and subscription-driven industries.  
While most churn projects stop at prediction, this system focuses on:

- **Why a customer is likely to churn**
- **How the risk can be interpreted in business terms**
- **What retention actions can be considered**

The system combines:
- Traditional ML for churn prediction  
- Rule-based + feature-driven explainability  
- GenAI-powered natural language reasoning  
- A real-time user-facing web application  

---

##  Problem Statement

Given customer attributes such as:
- Credit score and demographics  
- Account balance and salary  
- Product usage and engagement behavior  

The system aims to:
1. Predict the probability of customer churn  
2. Explain the churn risk in **business-friendly language**  
3. Categorize customers into **Low / Medium / High churn risk**  
4. Generate **intelligent insights** to support retention decisions  

---

##  System Architecture 

```text
Raw Customer Data
        ↓
Feature Engineering
        ↓
ML Churn Model
        ↓
FastAPI Backend (Inference + GenAI)
        ↓
Streamlit Frontend (Intelligence Dashboard)
```

---

##  Project Structure

```text
-CUSTOMER-CHURN-ANALYSIS/
│
├── app/
│ ├── main.py # FastAPI Backend
│ └── streamlit_app.py # Streamlit UI
│
├── artifacts/ # Generated artifacts (Model)
│
├── pipelines/
│ ├── churn_intelligence_pipeline.py
│ └── inference_pipeline.py
│
├── src/ # Model training and explainability logic
│ ├── explainability/
│ ├── gen_ai/
│ ├── data_validation.py
│ ├── feature_engineering.py
│ ├── preprocessing.py
│ ├── model.py
│ └── train.py
│
├── test/
│
├── .env # Environment variables (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

##  Methodology & Design Choices

### 1️⃣ Data Validation
- Schema and column checks before training  
- Prevents silent failures due to malformed data  

---

### 2️⃣ Feature Engineering
Business-driven features designed to capture churn behavior:
- **CreditUtilization** = Balance / CreditScore  
- **BalanceToSalaryRatio**  
- **EngagementScore** (products + activity + credit card ownership)  

The **same feature logic** is reused across:
- Training
- Inference
- Explainability  

➡️ This ensures **training–inference consistency**.

---

### 3️⃣ Model Training
- Scikit-learn pipelines used for preprocessing and modeling  
- Multiple algorithms evaluated during experimentation  
- Best-performing model selected based on business-aligned metrics  
- Model artifacts generated via reproducible training scripts  

---

### 4️⃣ Inference Pipeline
- Loads trained model and feature metadata  
- Applies identical transformations to unseen input  
- Outputs churn probability with confidence interpretation  

---

### 5️⃣ Explainability Layer (No SHAP by Design)
Instead of relying solely on technical explainability tools, the system focuses on:
- Feature contribution reasoning  
- Rule-based risk signals  
- Human-readable explanations  

This makes outputs understandable to **non-technical stakeholders**.

---

### 6️⃣ GenAI-Powered Intelligence
A GenAI layer converts structured churn signals into:
- Natural language explanations answering **“Why will this customer churn?”**
- Context-aware reasoning based on customer profile  

---

### 7️⃣ FastAPI Backend Architecture
A dedicated, high-performance REST API built with FastAPI that:
- **Decouples** the user interface from heavy ML and GenAI inference
- **Validates** incoming frontend requests securely using Pydantic models
- **Scales** independently of the Streamlit dashboard via a `POST /predict` endpoint

---

### 8️⃣ Streamlit Frontend Dashboard
The interactive user-facing application providing:
- Real-time customer input  
- Churn probability prediction  
- Risk categorization (Low / Medium / High)  
- Clear textual explanations of churn risk  

---

##  How to Run Locally

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

---

### 2️⃣ Train the model
```bash
python src/train.py
```

---

### 3️⃣ Run the API Backend (Terminal 1)
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
Access the Swagger UI at `http://localhost:8000/docs`.

---

### 4️⃣ Run the Streamlit Frontend (Terminal 2)
```bash
streamlit run app/streamlit_app.py --server.port 8501
```

---

### 5️⃣ Access the App
Open your browser and navigate to:
```text
http://localhost:8501
```

---

##  Environment Variables

Create a `.env` file locally:
```
GROQ_API_KEY=your_api_key_here
```

---

##  Key Takeaways

- End-to-end ML + GenAI system  
- Business-first explainability  
- Production-aware design  
- Interview-ready project  

---

##  Author
**Samyak Jain**  
B.Tech CSE | Data Science & Machine Learning
