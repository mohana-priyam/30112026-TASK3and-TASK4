


import json

from pipeline.retriever import Retriever
from evaluation.retrieval_metrics import calculate_metrics


def load_golden_dataset():
    dataset_path = "data/golden_30.jsonl"
    records = []

    with open(dataset_path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def main():
    retriever = Retriever()
    dataset = load_golden_dataset()

    precision_scores = []
    recall_scores = []
    reciprocal_scores = []

    document_count = 0
    sql_count = 0
    unanswerable_count = 0

    print("\nDOCUMENT RETRIEVAL EVALUATION")
    print("=" * 60)

    for index, record in enumerate(dataset, start=1):
        question = record["question"]
        ground_truth = record["ground_truth"]
        expected_source = record["source"]

        if ground_truth.strip().lower() == "i don't know":
            unanswerable_count += 1
            print(f"\nQuestion {index}: {question}")
            print("Type: UNANSWERABLE")
            print("Expected answer: I don't know")
            continue

        if expected_source.startswith("company.db"):
            sql_count += 1
            print(f"\nQuestion {index}: {question}")
            print("Type: SQL - evaluated separately")
            continue

        document_count += 1

        results = retriever.search(question, top_k=5)

        retrieved_sources = [
            result["metadata"]["source"]
            for result in results
        ]

        metrics = calculate_metrics(
            retrieved_sources,
            [expected_source],
            k=5
        )

        precision_scores.append(metrics["precision_at_k"])
        recall_scores.append(metrics["recall_at_k"])
        reciprocal_scores.append(metrics["reciprocal_rank"])

        print(f"\nQuestion {index}: {question}")
        print(f"Expected source: {expected_source}")
        print(f"Retrieved sources: {retrieved_sources}")
        print(f"Metrics: {metrics}")

    print("\n" + "=" * 60)
    print("FINAL EVALUATION SUMMARY")
    print("=" * 60)

    print(f"Total questions: {len(dataset)}")
    print(f"Document retrieval questions: {document_count}")
    print(f"SQL questions (evaluated separately): {sql_count}")
    print(f"Unanswerable questions: {unanswerable_count}")

    if document_count > 0:
        print(
            f"Precision@5: "
            f"{sum(precision_scores) / document_count:.4f}"
        )
        print(
            f"Recall@5: "
            f"{sum(recall_scores) / document_count:.4f}"
        )
        print(
            f"MRR: "
            f"{sum(reciprocal_scores) / document_count:.4f}"
        )


if __name__ == "__main__":
    main()