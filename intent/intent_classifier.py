import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer

class IntentClassifier:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.model = LogisticRegression(max_iter=200)

    def train(self, csv_path):
        df = pd.read_csv(csv_path)
        X = self.vectorizer.fit_transform(df["query"])
        y = df["intent"]
        self.model.fit(X, y)

    def predict(self, query):
        X = self.vectorizer.transform([query])
        return self.model.predict(X)[0]
