import json
from pathlib import Path
from collections import Counter

DATASET_FILE = Path("data/golden_30.jsonl")

def validate_dataset():
    records = []

    with DATASET_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    required_fields = {"question", "ground_truth", "source", "page"}

    errors = []

    for index, record in enumerate(records, start=1):
        missing = required_fields - record.keys()

        if missing:
            errors.append(f"Record {index}: Missing {missing}")

        for field in required_fields:
            if field in record and not record[field]:
                errors.append(f"Record {index}: Empty {field}")

    unanswerable = [
        record for record in records
        if record.get("ground_truth", "").strip().lower() == "i don't know"
    ]

    print("GOLDEN DATASET VALIDATION")
    print("-" * 40)
    print("Total questions:", len(records))
    print("Unanswerable questions:", len(unanswerable))
    print("Answerable questions:", len(records) - len(unanswerable))
    print("Source distribution:", dict(Counter(
        record.get("source") for record in records
    )))

    if len(records) != 30:
        errors.append("Expected exactly 30 questions")

    if len(unanswerable) != 5:
        errors.append("Expected exactly 5 unanswerable questions")

    if errors:
        print("\nVALIDATION FAILED")
        for error in errors:
            print("-", error)
    else:
        print("\nVALIDATION PASSED!")

if __name__ == "__main__":
    validate_dataset()

