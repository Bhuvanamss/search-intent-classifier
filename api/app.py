from fastapi import FastAPI
from pydantic import BaseModel
from intent.intent_classifier import IntentClassifier
from rewrite.query_rewriter import rewrite_query

app = FastAPI(title="Search Intent Classifier API")

classifier = IntentClassifier()
classifier.train("data/sample_queries.csv")

class QueryRequest(BaseModel):
    query: str

@app.post("/analyze")
def analyze_query(req: QueryRequest):
    intent = classifier.predict(req.query)
    rewritten = rewrite_query(req.query, intent)

    return {
        "query": req.query,
        "intent": intent,
        "rewritten_query": rewritten
    }
