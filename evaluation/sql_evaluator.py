import sqlite3


DB_PATH = "data/company.db"


SQL_TEST_CASES = [
    {
        "question": "How many employees are in the IT department?",
        "sql": "SELECT COUNT(*) FROM employees WHERE department = 'IT'",
        "expected": 4
    },
    {
        "question": "How many employees are in the HR department?",
        "sql": "SELECT COUNT(*) FROM employees WHERE department = 'HR'",
        "expected": 2
    },
    {
        "question": "What is the total salary of all employees?",
        "sql": "SELECT SUM(salary) FROM employees",
        "expected": 486000
    },
    {
        "question": "What is the average salary of employees?",
        "sql": "SELECT AVG(salary) FROM employees",
        "expected": 48600
    },
    {
        "question": "What is Arun's January net salary?",
        "sql": """
            SELECT p.net_salary
            FROM payslips p
            JOIN employees e ON p.emp_id = e.emp_id
            WHERE e.name = 'Arun'
            AND p.month = 'January'
        """,
        "expected": 42000
    }
]


def execute_query(connection, sql):
    cursor = connection.cursor()
    cursor.execute(sql)
    return cursor.fetchone()[0]


def run_sql_evaluation():
    connection = sqlite3.connect(DB_PATH)

    passed = 0
    failed = 0

    print("\nSQL EVALUATION")
    print("=" * 60)

    for index, test in enumerate(SQL_TEST_CASES, start=1):
        actual = execute_query(connection, test["sql"])
        expected = test["expected"]

        status = "PASS" if actual == expected else "FAIL"

        if status == "PASS":
            passed += 1
        else:
            failed += 1

        print(f"\nTest {index}: {test['question']}")
        print(f"Expected: {expected}")
        print(f"Actual: {actual}")
        print(f"Status: {status}")

    connection.close()

    total = passed + failed

    print("\n" + "=" * 60)
    print("SQL EVALUATION SUMMARY")
    print("=" * 60)
    print(f"Total tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Accuracy: {(passed / total) * 100:.2f}%")


if __name__ == "__main__":
    run_sql_evaluation()

