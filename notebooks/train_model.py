
import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import classification_report, accuracy_score
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import re
import os

# Download NLTK data
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

def preprocess_text(text):
    # Lowercase
    text = text.lower()
    # Remove special characters
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Tokenization (simple split for now) & Lemmatization
    lemmatizer = WordNetLemmatizer()
    words = text.split()
    words = [lemmatizer.lemmatize(word) for word in words if word not in stopwords.words('english')]
    return ' '.join(words)

def train_models():
    # Use absolute paths based on script location
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, "../data/bug_reports.csv")
    models_dir = os.path.join(script_dir, "../models")

    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found. Run generate_data.py first.")
        return

    df = pd.read_csv(data_path)
    
    print("Preprocessing data...")
    df['clean_text'] = df['title'] + " " + df['description']
    df['clean_text'] = df['clean_text'].apply(preprocess_text)

    # Features
    vectorizer = TfidfVectorizer(max_features=1000)
    X = vectorizer.fit_transform(df['clean_text'])

    # Targets
    y_category = df['category']
    y_priority = df['priority']

    # Train Category Model
    print("Training Category Model...")
    X_train, X_test, y_train, y_test = train_test_split(X, y_category, test_size=0.2, random_state=42)
    clf_category = RandomForestClassifier(n_estimators=100, random_state=42)
    clf_category.fit(X_train, y_train)
    
    y_pred = clf_category.predict(X_test)
    print("Category Model Performance:")
    print(classification_report(y_test, y_pred))

    # Train Priority Model
    print("Training Priority Model...")
    X_train_p, X_test_p, y_train_p, y_test_p = train_test_split(X, y_priority, test_size=0.2, random_state=42)
    clf_priority = SVC(kernel='linear', probability=True, random_state=42) # SVM often works well for text
    clf_priority.fit(X_train_p, y_train_p)

    y_pred_p = clf_priority.predict(X_test_p)
    print("Priority Model Performance:")
    print(classification_report(y_test_p, y_pred_p))

    # Save Models and Vectorizer
    print("Saving models...")
    os.makedirs(models_dir, exist_ok=True)
    joblib.dump(vectorizer, os.path.join(models_dir, "tfidf_vectorizer.joblib"))
    joblib.dump(clf_category, os.path.join(models_dir, "category_model.joblib"))
    joblib.dump(clf_priority, os.path.join(models_dir, "priority_model.joblib"))
    print("Models saved successfully.")

if __name__ == "__main__":
    train_models()
