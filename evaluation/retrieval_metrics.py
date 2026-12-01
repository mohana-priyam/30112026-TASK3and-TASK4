def precision_at_k(retrieved_sources, relevant_sources, k=5):
    retrieved = list(dict.fromkeys(retrieved_sources))[:k]
    relevant = set(relevant_sources)

    if k <= 0:
        return 0.0

    relevant_count = sum(
        1 for source in retrieved if source in relevant
    )

    return relevant_count / k


def recall_at_k(retrieved_sources, relevant_sources, k=5):
    retrieved = list(dict.fromkeys(retrieved_sources))[:k]
    relevant = set(relevant_sources)

    if not relevant:
        return 0.0

    relevant_count = sum(
        1 for source in retrieved if source in relevant
    )

    return relevant_count / len(relevant)


def reciprocal_rank(retrieved_sources, relevant_sources):
    relevant = set(relevant_sources)

    for rank, source in enumerate(
        dict.fromkeys(retrieved_sources), start=1
    ):
        if source in relevant:
            return 1 / rank

    return 0.0


def calculate_metrics(retrieved_sources, relevant_sources, k=5):
    return {
        "precision_at_k": precision_at_k(
            retrieved_sources, relevant_sources, k
        ),
        "recall_at_k": recall_at_k(
            retrieved_sources, relevant_sources, k
        ),
        "reciprocal_rank": reciprocal_rank(
            retrieved_sources, relevant_sources
        )
    }

