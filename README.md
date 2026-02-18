
# NLP-Based Bug Report Classification and Prioritization System

This project is a cloud-ready web application that automatically classifies bug reports into categories (e.g., UI, Backend, Security) and predicts their priority (e.g., Low, Medium, High, Critical) using Natural Language Processing (NLP) and Machine Learning.

## Features
- **Automated Classification**: Categorizes bug reports based on title and description.
- **Priority Prediction**: Estimates the severity/priority of the bug.
- **REST API**: Fast and efficient backend using FastAPI.
- **Interactive UI**: User-friendly frontend built with Streamlit.
- **Scalable**: Docker-ready and deployable on platforms like Render.

## Project Structure
```
bug-nlp-project/
│
├── data/                   # Contains synthetic dataset (bug_reports.csv)
├── notebooks/              # Scripts for data generation and model training
│   ├── generate_data.py
│   └── train_model.py
├── models/                 # Saved ML models and vectorizers
├── backend/                # FastAPI application
│   ├── main.py
│   └── model_loader.py
├── frontend/               # Streamlit application
│   └── app.py
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Setup & Installation

### Prerequisites
- Python 3.8+
- pip

### 1. Clone the Repository
(If you downloaded this code, navigate to the project directory)
```bash
cd bug-nlp-project
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Data and Train Models
Before running the app, you need to generate the synthetic data and train the models.
```bash
# Generate data
python notebooks/generate_data.py

# Train models
python notebooks/train_model.py
```
This will create `bug_reports.csv` in `data/` and `.joblib` files in `models/`.

## Running Locally

### 1. Start the Backend (FastAPI)
Open a new terminal window:
```bash
uvicorn backend.main:app --reload
```
The API will be available at `http://127.0.0.1:8000`. You can test it at `http://127.0.0.1:8000/docs`.

### 2. Start the Frontend (Streamlit)
Open another terminal window:
```bash
streamlit run frontend/app.py
```
The UI will open in your browser at `http://localhost:8501`.

## Deployment (Render)

### Deploying the Backend
1. Create a generic `render.yaml` or connect your GitHub repo to Render.
2. Select **Web Service** for the backend.
3. Set Build Command: `pip install -r requirements.txt`
4. Set Start Command: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

### Deploying the Frontend
Streamlit apps can be deployed on **Streamlit Cloud** or Render.
- For Streamlit Cloud: Connect your repo and point to `frontend/app.py`.
- Update `API_URL` in `frontend/app.py` to point to your deployed Backend URL.

## API Usage
**POST** `/predict`
```json
{
  "title": "Login page is extremely slow",
  "description": "It takes 20 seconds to load the login form."
}
```
**Response:**
```json
{
  "category": "Performance",
  "priority": "High"
}
```
