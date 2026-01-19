from evaluation.search_metrics import reciprocal_rank, ndcg

def evaluate_search(results, relevant_doc):
    relevances = [1 if r == relevant_doc else 0 for r in results]

    return {
        "MRR": reciprocal_rank(results, relevant_doc),
        "NDCG": ndcg(relevances)
    }
