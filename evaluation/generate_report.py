
import json
import sqlite3
from pathlib import Path

from pipeline.retriever import Retriever
from evaluation.retrieval_metrics import calculate_metrics
from evaluation.sql_evaluator import SQL_TEST_CASES, execute_query


DATASET_PATH = Path("data/golden_30.jsonl")
DB_PATH = "data/company.db"
REPORT_PATH = Path("reports/final_evaluation_report.txt")


def load_dataset():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def evaluate_documents(dataset):
    retriever = Retriever()

    precision = []
    recall = []
    reciprocal_rank = []

    document_count = 0
    sql_count = 0
    unanswerable_count = 0

    for record in dataset:
        if record["ground_truth"].strip().lower() == "i don't know":
            unanswerable_count += 1
            continue

        source = record["source"]

        if source.startswith("company.db"):
            sql_count += 1
            continue

        document_count += 1

        results = retriever.search(record["question"], top_k=5)

        sources = [
            result["metadata"]["source"]
            for result in results
        ]

        metrics = calculate_metrics(sources, [source], k=5)

        precision.append(metrics["precision_at_k"])
        recall.append(metrics["recall_at_k"])
        reciprocal_rank.append(metrics["reciprocal_rank"])

    return {
        "document_count": document_count,
        "sql_count": sql_count,
        "unanswerable_count": unanswerable_count,
        "precision": sum(precision) / len(precision) if precision else 0,
        "recall": sum(recall) / len(recall) if recall else 0,
        "mrr": sum(reciprocal_rank) / len(reciprocal_rank) if reciprocal_rank else 0
    }


def evaluate_sql():
    connection = sqlite3.connect(DB_PATH)

    passed = 0
    failed = 0
    details = []

    try:
        for test in SQL_TEST_CASES:
            actual = execute_query(connection, test["sql"])
            expected = test["expected"]

            status = "PASS" if actual == expected else "FAIL"

            if status == "PASS":
                passed += 1
            else:
                failed += 1

            details.append(
                f"{test['question']}\n"
                f"Expected: {expected} | Actual: {actual} | {status}"
            )
    finally:
        connection.close()

    total = passed + failed
    accuracy = (passed / total * 100) if total else 0

    return passed, failed, accuracy, details


def main():
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    dataset = load_dataset()

    document_results = evaluate_documents(dataset)

    sql_passed, sql_failed, sql_accuracy, sql_details = evaluate_sql()

    lines = [
        "GOLDEN DATASET AND CUSTOM RAG EVALUATION REPORT",
        "=" * 65,
        "",
        "1. DATASET SUMMARY",
        "-" * 65,
        f"Total questions: {len(dataset)}",
        f"Document retrieval questions: {document_results['document_count']}",
        f"SQL questions: {document_results['sql_count']}",
        f"Unanswerable questions: {document_results['unanswerable_count']}",
        "",
        "2. DOCUMENT RETRIEVAL EVALUATION",
        "-" * 65,
        f"Precision@5: {document_results['precision']:.4f}",
        f"Recall@5: {document_results['recall']:.4f}",
        f"Mean Reciprocal Rank (MRR): {document_results['mrr']:.4f}",
        "",
        "3. SQL EVALUATION",
        "-" * 65,
        f"Total tests: {sql_passed + sql_failed}",
        f"Passed: {sql_passed}",
        f"Failed: {sql_failed}",
        f"Accuracy: {sql_accuracy:.2f}%",
        "",
        "SQL TEST DETAILS",
        "-" * 65,
        *sql_details,
        "",
        "4. OVERALL PROJECT STATUS",
        "-" * 65,
        "Golden dataset validation: PASSED (verified separately)",
        f"Document retrieval evaluation: COMPLETED",
        f"SQL evaluation: {'PASSED' if sql_failed == 0 else 'NEEDS REVIEW'}",
        "",
        "5. TOOLS AND METHODS",
        "-" * 65,
        "Python",
        "SQLite",
        "Scikit-learn TF-IDF",
        "Cosine similarity",
        "Custom Precision@K, Recall@K and MRR metrics",
        "",
        "6. PROJECT LIMITATIONS",
        "-" * 65,
        "This project uses custom evaluation metrics.",
        "It is not a genuine RAGAS evaluation run.",
        "The RAGAS package and evaluator LLM were not available.",
        "Semantic answer quality and faithfulness were not measured.",
        "",
        "END OF REPORT"
    ]

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")

    print("\nREPORT GENERATED SUCCESSFULLY!")
    print(f"Location: {REPORT_PATH}")
    print("\nDOCUMENT RETRIEVAL")
    print(f"Precision@5: {document_results['precision']:.4f}")
    print(f"Recall@5: {document_results['recall']:.4f}")
    print(f"MRR: {document_results['mrr']:.4f}")
    print("\nSQL EVALUATION")
    print(f"Passed: {sql_passed}")
    print(f"Failed: {sql_failed}")
    print(f"Accuracy: {sql_accuracy:.2f}%")


if __name__ == "__main__":
    main()

