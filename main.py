#from intent.intent_classifier import IntentClassifier
from rewrite.query_rewriter import rewrite_query
from evaluation.evaluator import evaluate
from intent.transformer_intent_classifier import TransformerIntentClassifier

DATA_PATH = "data/sample_queries.csv"


intent_model = TransformerIntentClassifier()

def run(query):
    intent = intent_model.predict(query)
    rewritten = rewrite_query(query, intent)
    result = evaluate(query, rewritten)

    print("Query:", query)
    print("Intent:", intent)
    print("Rewritten:", rewritten)
    print("Evaluation:", result)
