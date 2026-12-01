import sqlite3
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "company.db"


def create_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            emp_id INTEGER PRIMARY KEY,
            name TEXT,
            department TEXT,
            designation TEXT,
            salary REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leaves (
            leave_id INTEGER PRIMARY KEY,
            emp_id INTEGER,
            employee_name TEXT,
            leave_type TEXT,
            total_leaves INTEGER,
            used_leaves INTEGER,
            balance INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payslips (
            payslip_id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id INTEGER,
            month TEXT,
            basic_salary REAL,
            deductions REAL,
            net_salary REAL
        )
    """)

    with open(DATA_DIR / "employees.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute("""
                INSERT OR REPLACE INTO employees
                VALUES (?, ?, ?, ?, ?)
            """, (
                int(row["emp_id"]),
                row["name"],
                row["department"],
                row["designation"],
                float(row["salary"])
            ))

    with open(DATA_DIR / "leaves.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute("""
                INSERT OR REPLACE INTO leaves
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                int(row["leave_id"]),
                int(row["emp_id"]),
                row["employee_name"],
                row["leave_type"],
                int(row["total_leaves"]),
                int(row["used_leaves"]),
                int(row["balance"])
            ))

    # Verified example payslip data
    cursor.execute("""
        INSERT INTO payslips
        (emp_id, month, basic_salary, deductions, net_salary)
        SELECT 101, 'January', 45000, 3000, 42000
        WHERE NOT EXISTS (
            SELECT 1 FROM payslips
            WHERE emp_id = 101 AND month = 'January'
        )
    """)

    connection.commit()

    print("Database created successfully!")

    for table in ["employees", "leaves", "payslips"]:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"{table}: {count} records")

    connection.close()


def execute_sql(query, parameters=()):
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()
    cursor.execute(query, parameters)

    results = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return results


if __name__ == "__main__":
    create_database()

    print("\nEmployee department count:")
    print(execute_sql("""
        SELECT department, COUNT(*) AS employee_count
        FROM employees
        GROUP BY department
        ORDER BY department
    """))

    print("\nArun's leave balance:")
    print(execute_sql("""
        SELECT employee_name, balance
        FROM leaves
        WHERE employee_name = ?
    """, ("Arun",)))

