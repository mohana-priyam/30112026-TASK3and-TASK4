Golden Dataset and Custom RAG Evaluation Project
1. Project Overview
This project creates a golden question-answer dataset from company documents and evaluates document retrieval and SQL query accuracy.

The project uses TF-IDF and cosine similarity for document retrieval, along with custom evaluation metrics.

Note: This is a custom RAG evaluation implementation, not an execution of the RAGAS framework.

2. Project Objectives
Extract and prepare company source data.

Create a SQLite database.

Generate a golden dataset containing 30 questions.

Identify answerable and unanswerable questions.

Implement document retrieval using TF-IDF.

Evaluate retrieval using Precision@5, Recall@5, and MRR.

Evaluate SQL query accuracy.

Generate a final evaluation report.

3. Technologies Used
Python

SQLite

Pandas

Scikit-learn

TF-IDF Vectorization

Cosine Similarity

JSON and JSONL

4. Project Structure
golden_dataset_ragas_project/
│
├── config/
├── data/
│   ├── chunks.json
│   ├── employees.csv
│   ├── leaves.csv
│   ├── company.db
│   └── golden_30.jsonl
│
├── dataset/
│   ├── prepare_source_data.py
│   ├── sql_tools.py
│   ├── create_golden_dataset.py
│   └── validate_golden_dataset.py
│
├── evaluation/
│   ├── retrieval_metrics.py
│   ├── run_evaluation.py
│   ├── sql_evaluator.py
│   └── generate_report.py
│
├── pipeline/
│   └── retriever.py
│
├── reports/
│   └── final_evaluation_report.txt
│
├── tests/
├── main.py
├── README.md
└── requirements.txt
5. Golden Dataset
The dataset contains 30 questions:

Category	Count
Document retrieval	20
SQL questions	5
Unanswerable questions	5
Total	30
Unanswerable questions use the expected answer I don't know.

6. Document Retrieval Evaluation
The retrieval pipeline uses TF-IDF vectorization and cosine similarity to rank relevant document chunks.

Evaluation metrics:

Precision@5

Recall@5

Mean Reciprocal Rank (MRR)

Results
Metric	Score
Precision@5	0.2000
Recall@5	1.0000
MRR	0.9500
7. SQL Evaluation
Five SQL test cases validate:

IT department employee count.

HR department employee count.

Total employee salary.

Average employee salary.

Arun's January net salary.

Results
Metric	Result
Total tests	5
Passed	5
Failed	0
Accuracy	100%
8. Execution Instructions
Run the following commands from the project root directory.

Prepare source data
python -m dataset.prepare_source_data
Create database
python -m dataset.sql_tools
Generate golden dataset
python -m dataset.create_golden_dataset
Validate golden dataset
python -m dataset.validate_golden_dataset
Run document retrieval evaluation
python -m evaluation.run_evaluation
Run SQL evaluation
python -m evaluation.sql_evaluator
Generate final report
python -m evaluation.generate_report
9. Final Evaluation Summary
Golden dataset validation: PASSED

Document retrieval evaluation: COMPLETED

SQL evaluation: PASSED

SQL accuracy: 100%

Final report: GENERATED

10. Limitations
The project uses custom retrieval metrics and does not execute the RAGAS framework.

RAGAS and an evaluator LLM were unavailable in the current environment.

Semantic answer quality, faithfulness, and context relevance were not evaluated.

TF-IDF retrieval is based on lexical similarity and may not capture deeper semantic meaning.

11. Future Improvements
Integrate the actual RAGAS framework when the required environment is available.

Add an LLM-based answer generation pipeline.

Evaluate faithfulness and answer relevance.

Introduce semantic embeddings and reranking.

Add more golden dataset test cases.

12. Conclusion
The project successfully generated and validated a 30-question golden dataset, implemented document retrieval evaluation, tested SQL query accuracy, and generated a final evaluation report.

All five SQL test cases passed, achieving 100% SQL accuracy.