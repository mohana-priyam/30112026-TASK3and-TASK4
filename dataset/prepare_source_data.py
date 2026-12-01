
import json
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_PATH = BASE_DIR / "data" / "chunks.json"
DATA_DIR = BASE_DIR / "data"


def prepare_source_data():
    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    employees = []
    leaves = []

    for chunk in chunks:
        source = chunk["metadata"]["source"]
        text = chunk["text"]

        if source == "employees.csv":
            fields = [
                item.strip()
                for item in text.split(".")
                if item.strip()
            ]

            record = {}
            for field in fields:
                key, value = field.split(":", 1)
                record[key.strip()] = value.strip()

            employees.append({
                "emp_id": record["Employee Id"],
                "name": record["Name"],
                "department": record["Department"],
                "designation": record["Designation"],
                "salary": record["Salary"]
            })

        elif source == "leaves.csv":
            fields = [
                item.strip()
                for item in text.split(".")
                if item.strip()
            ]

            record = {}
            for field in fields:
                key, value = field.split(":", 1)
                record[key.strip()] = value.strip()

            leaves.append({
                "leave_id": record["Leave Id"],
                "emp_id": record["Employee Id"],
                "employee_name": record["Employee Name"],
                "leave_type": record["Leave Type"],
                "total_leaves": record["Total Leaves"],
                "used_leaves": record["Used Leaves"],
                "balance": record["Balance"]
            })

    employee_fields = [
        "emp_id", "name", "department", "designation", "salary"
    ]

    leave_fields = [
        "leave_id", "emp_id", "employee_name", "leave_type",
        "total_leaves", "used_leaves", "balance"
    ]

    with open(DATA_DIR / "employees.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=employee_fields)
        writer.writeheader()
        writer.writerows(employees)

    with open(DATA_DIR / "leaves.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=leave_fields)
        writer.writeheader()
        writer.writerows(leaves)

    print("Source data prepared successfully!")
    print("Employee records:", len(employees))
    print("Leave records:", len(leaves))


if __name__ == "__main__":
    prepare_source_data()