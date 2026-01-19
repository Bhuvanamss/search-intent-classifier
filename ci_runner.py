import sys

MIN_MRR = 0.5
MIN_NDCG = 0.7

def ci_check(metrics):
    if metrics["MRR"] < MIN_MRR:
        print("❌ CI FAIL: MRR below threshold")
        sys.exit(1)

    if metrics["NDCG"] < MIN_NDCG:
        print("❌ CI FAIL: NDCG below threshold")
        sys.exit(1)

    print("✅ CI PASS: Search relevance acceptable")
    sys.exit(0)

if __name__ == "__main__":
    sample_metrics = {
        "MRR": 1.0,
        "NDCG": 1.0
    }
    ci_check(sample_metrics)
