
from backend.database import submissions_collection

def generate_profile(user_id: str):
    subs = list(submissions_collection.find({"user_id": user_id}))

    if not subs:
        return {}

    total = len(subs)
    correct = sum(1 for s in subs if s["correct"])

    avg_time = sum(s["time_taken"] for s in subs) / total

    error_dist = {"conceptual": 0, "careless": 0, "time": 0}

    for s in subs:
        if not s["correct"]:
            error_dist[s["error_type"]] += 1

    for k in error_dist:
        error_dist[k] /= total

    return {
        "accuracy": correct / total,
        "avg_time": avg_time,
        "error_distribution": error_dist
    }