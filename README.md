# Search Query Intent Classifier & Semantic Rewriter

## Problem
Search engines often fail to understand user intent, leading to poor retrieval results.

## Solution
This project classifies search queries into navigational, informational, or transactional intents and rewrites them to improve search relevance.

## Features
- Query intent classification
- Semantic query rewriting
- FastAPI service
- Simple evaluation layer

## Tech Stack
Python, scikit-learn, NLP, FastAPI

## How to Run
1. Install dependencies
2. Run `python main.py`
3. Or start API using `uvicorn api.app:app --reload`

## Advanced Features
- Transformer-based zero-shot intent classification
- Semantic query rewriting
- Search relevance evaluation (MRR, NDCG)
- CI-compatible pass/fail validation

