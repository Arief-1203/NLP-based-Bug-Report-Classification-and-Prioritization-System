
import joblib
import os
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
import re
import nltk

class ModelLoader:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelLoader, cls).__new__(cls)
            cls._instance.vectorizer = None
            cls._instance.category_model = None
            cls._instance.priority_model = None
            cls._instance._load_models()
        return cls._instance

    def _load_models(self):
        # Use absolute paths based on script location (backend/)
        script_dir = os.path.dirname(os.path.abspath(__file__))
        models_dir = os.path.join(script_dir, "../models")
        
        # Ensure NLTK data (might be needed for preprocessing if not already downloaded)
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
             nltk.download('stopwords')
             nltk.download('wordnet')
             nltk.download('omw-1.4')

        print("Loading models...")
        try:
            self.vectorizer = joblib.load(os.path.join(models_dir, "tfidf_vectorizer.joblib"))
            self.category_model = joblib.load(os.path.join(models_dir, "category_model.joblib"))
            self.priority_model = joblib.load(os.path.join(models_dir, "priority_model.joblib"))
            print("Models loaded successfully.")
        except FileNotFoundError as e:
            print(f"Error loading models: {e}. Make sure to train models first.")
            # In a real app, you might want to raise an error or handle this gracefully

    def preprocess_text(self, text):
        # Must match training preprocessing exactly
        text = text.lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        lemmatizer = WordNetLemmatizer()
        words = text.split()
        words = [lemmatizer.lemmatize(word) for word in words if word not in stopwords.words('english')]
        return ' '.join(words)

    def predict(self, title, description):
        if not self.vectorizer or not self.category_model or not self.priority_model:
            raise Exception("Models not loaded.")

        full_text = title + " " + description
        processed_text = self.preprocess_text(full_text)
        features = self.vectorizer.transform([processed_text])

        category = self.category_model.predict(features)[0]
        priority = self.priority_model.predict(features)[0]

        return {
            "category": category,
            "priority": priority
        }

model_loader = ModelLoader()
