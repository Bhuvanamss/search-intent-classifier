import math

def reciprocal_rank(results, relevant_doc):
    for idx, doc in enumerate(results):
        if doc == relevant_doc:
            return 1 / (idx + 1)
    return 0

def dcg(relevances):
    return sum(
        (rel / math.log2(idx + 2))
        for idx, rel in enumerate(relevances)
    )

def ndcg(relevances):
    ideal = sorted(relevances, reverse=True)
    ideal_dcg = dcg(ideal)
    if ideal_dcg == 0:
        return 0
    return dcg(relevances) / ideal_dcg
