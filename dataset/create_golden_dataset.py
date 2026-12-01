import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_PATH = DATA_DIR / "golden_30.jsonl"

GOLDEN_DATASET = [

    # ---------------- PDF QUESTIONS (15) ----------------

    {
        "question": "What should employees do when reporting to work?",
        "ground_truth": "Employees should report to work on time and record their attendance daily.",
        "source": "hr_policy.pdf",
        "page": 1
    },
    {
        "question": "Who must approve an employee's remote work?",
        "ground_truth": "Employees may work remotely with manager approval.",
        "source": "hr_policy.pdf",
        "page": 1
    },
    {
    "question": "What is the maximum number of consecutive work-from-home days allowed?",
    "ground_truth": "I don't know",
    "source": "hr_policy.pdf",
    "page": 1
},
    {
        "question": "What factors are used to evaluate employee performance?",
        "ground_truth": "Managers evaluate performance based on productivity and quality of work.",
        "source": "hr_policy.pdf",
        "page": 1
    },
    {
        "question": "How many casual leave days are employees eligible for each year?",
        "ground_truth": "Employees are eligible for 12 casual leave days per year.",
        "source": "leave_policy.pdf",
        "page": 1
    },
    {
        "question": "When can employees request sick leave?",
        "ground_truth": "Employees can request sick leave when they are unwell.",
        "source": "leave_policy.pdf",
        "page": 1
    },
    {
        "question": "What documentation may be required for extended sick leave?",
        "ground_truth": "Medical documentation may be required for extended sick leave.",
        "source": "leave_policy.pdf",
        "page": 1
    },
    {
        "question": "How many earned leave days are employees eligible for per year?",
        "ground_truth": "Employees are eligible for 15 earned leave days per year.",
        "source": "leave_policy.pdf",
        "page": 1
    },
    {
        "question": "Who approves employee leave requests?",
        "ground_truth": "Leave requests must be approved by the reporting manager.",
        "source": "leave_policy.pdf",
        "page": 1
    },
    {
        "question": "Where can employees check their remaining leave balance?",
        "ground_truth": "Employees can check their remaining leave balance through HR.",
        "source": "leave_policy.pdf",
        "page": 1
    },
    {
        "question": "How frequently are employee salaries processed?",
        "ground_truth": "Employee salaries are processed monthly.",
        "source": "salary_policy.pdf",
        "page": 1
    },
    {
        "question": "When are employee salaries normally credited?",
        "ground_truth": "Salary is normally credited on the last working day of each month.",
        "source": "salary_policy.pdf",
        "page": 1
    },
    {
        "question": "How often are salary revisions reviewed?",
        "ground_truth": "Salary revisions are reviewed annually based on performance.",
        "source": "salary_policy.pdf",
        "page": 1
    },
    {
        "question": "Where can employees access their monthly payslips?",
        "ground_truth": "Employees can access their monthly payslips through the employee portal.",
        "source": "salary_policy.pdf",
        "page": 1
    },
    {
        "question": "What is the company's exact overtime payment rate?",
        "ground_truth": "I don't know",
        "source": "hr_policy.pdf",
        "page": 1
    },

    # ---------------- CSV QUESTIONS (8) ----------------

    {
        "question": "Which department does Arun work in?",
        "ground_truth": "Arun works in the IT department.",
        "source": "employees.csv",
        "page": "row 1"
    },
    {
    "question": "What is Priya's exact date of joining?",
    "ground_truth": "I don't know",
    "source": "employees.csv",
    "page": "row 2"
},
    {
        "question": "What is Karthik's salary?",
        "ground_truth": "Karthik's salary is 38000.",
        "source": "employees.csv",
        "page": "row 3"
    },
    {
        "question": "Which department does Divya work in?",
        "ground_truth": "Divya works in the IT department.",
        "source": "employees.csv",
        "page": "row 4"
    },
    {
        "question": "What is Meena's designation?",
        "ground_truth": "Meena is an HR Manager.",
        "source": "employees.csv",
        "page": "row 6"
    },
    {
        "question": "What is the leave balance of Arun?",
        "ground_truth": "Arun has 8 leave days remaining.",
        "source": "leaves.csv",
        "page": "row 1"
    },
    {
        "question": "How many earned leave days has Divya used?",
        "ground_truth": "Divya has used 6 earned leave days.",
        "source": "leaves.csv",
        "page": "row 4"
    },
    {
        "question": "What is the leave balance of Kavya?",
        "ground_truth": "Kavya has 11 leave days remaining.",
        "source": "leaves.csv",
        "page": "row 10"
    },

    # ---------------- SQL TOOL QUESTIONS (7) ----------------

    {
        "question": "How many employees are in the IT department?",
        "ground_truth": "There are 4 employees in the IT department.",
        "source": "company.db: employees table",
        "page": "SQL: GROUP BY department"
    },
    {
        "question": "How many employees are in the HR department?",
        "ground_truth": "There are 2 employees in the HR department.",
        "source": "company.db: employees table",
        "page": "SQL: GROUP BY department"
    },
    {
        "question": "What is the total salary of all employees?",
        "ground_truth": "The total salary of all 10 employees is 480000.",
        "source": "company.db: employees table",
        "page": "SQL: SUM(salary)"
    },
    {
        "question": "What is the average salary of employees?",
        "ground_truth": "The average salary of the 10 employees is 48000.",
        "source": "company.db: employees table",
        "page": "SQL: AVG(salary)"
    },
    {
        "question": "What is Arun's January net salary?",
        "ground_truth": "Arun's January net salary is 42000.",
        "source": "company.db: payslips table",
        "page": "SQL: payslips WHERE emp_id = 101"
    },
    {
        "question": "What is the maximum overtime payment made to employees?",
        "ground_truth": "I don't know",
        "source": "company.db",
        "page": "SQL: overtime data unavailable"
    },
    {
        "question": "What was the company's total tax deduction for all employees in January?",
        "ground_truth": "I don't know",
        "source": "company.db: payslips table",
        "page": "SQL: complete January payslip data unavailable"
    }
]


def create_dataset():
    if len(GOLDEN_DATASET) != 30:
        raise ValueError("Dataset must contain exactly 30 questions.")

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        for item in GOLDEN_DATASET:
            file.write(json.dumps(item, ensure_ascii=False) + "\n")

    print("Golden dataset created successfully!")
    print("Total questions:", len(GOLDEN_DATASET))
    print("Output:", OUTPUT_PATH)


if __name__ == "__main__":
    create_dataset()

