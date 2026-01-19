from transformers import pipeline

class TransformerIntentClassifier:
    def __init__(self):
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )
        self.labels = ["navigational", "informational", "transactional"]

    def predict(self, query: str) -> str:
        result = self.classifier(query, self.labels)
        return result["labels"][0]
