# TechPulse — AI Job Market Analytics Platform

A end-to-end SQL + Python data analytics project that models and analyses
the European AI/tech job market using a fully normalised relational database.

---

## Project Overview

This project simulates a real-world data pipeline:
- Designed a **normalised relational database** (6 tables, SQLite)
- Generated **500+ realistic job records** across 20 European tech companies
- Wrote **8 advanced SQL queries** covering joins, CTEs, window functions, and correlated subqueries
- Built **automated charts** using Python (pandas + matplotlib)

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| SQLite | Relational database engine |
| Python 3 | Data generation and analysis |
| SQLAlchemy | Database connection layer |
| pandas | Data manipulation |
| matplotlib | Data visualisation |
| Faker | Realistic data generation |

---

## Database Schema

6 normalised tables:
```
companies ──< job_postings >── locations
                  │
              job_skills >── skills
                  │
            applications
```

- `companies` — 20 European tech companies with size and remote policy
- `locations` — 15 European cities with cost of living and tech hub rank
- `skills` — 30 technical and soft skills with demand scores
- `job_postings` — 500 job ads linking companies and locations
- `job_skills` — many-to-many junction table (jobs ↔ skills)
- `applications` — 120 tracked job applications with status

---

## SQL Concepts Demonstrated

| Query | Concept Used |
|-------|-------------|
| Top 10 in-demand skills | JOIN + GROUP BY + ORDER BY |
| Salary by country & level | GROUP BY + HAVING + AVG |
| Top hiring companies | Window function — RANK() OVER |
| Skill co-occurrence | Self-JOIN on junction table |
| Jobs above country average | Correlated subquery |
| Monthly hiring trend | STRFTIME date functions |
| Best cities by salary/cost | CTE (Common Table Expression) |
| Remote policy vs salary | Multi-table JOIN + aggregation |

---

## Charts Generated

- `outputs/q1_top_skills.png` — horizontal bar chart of top skills
- `outputs/q6_monthly_trend.png` — dual-axis hiring trend over time
- `outputs/q7_best_cities.png` — best European cities by salary-to-cost ratio

---

## How to Run
```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/techpulse-sql-project.git
cd techpulse-sql-project

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install sqlalchemy pandas faker matplotlib plotly ipykernel

# 4. Create the database schema
python -c "import sqlite3, pathlib; conn=sqlite3.connect('data/techpulse.db'); conn.executescript(pathlib.Path('schema.sql').read_text()); conn.close()"

# 5. Populate with data
python generate_data.py

# 6. Run all SQL analysis
python analysis.py
```

---

## Key Insights from the Data

- **Python and SQL** are the most in-demand skills across all job levels
- **London and Stockholm** offer the highest salaries but also the highest cost of living
- **Riga and Warsaw** have the best salary-to-cost ratio — ideal for early career
- **Remote-friendly companies** pay on average 15–20% more than onsite roles
- **ML Engineer and AI Researcher** roles show the strongest salary growth trend

---

## Project Structure
```
techpulse-sql-project/
├── data/
│   └── techpulse.db        ← SQLite database
├── outputs/
│   ├── q1_top_skills.png
│   ├── q6_monthly_trend.png
│   └── q7_best_cities.png
├── queries/                 ← (for future individual .sql files)
├── schema.sql               ← database design
├── generate_data.py         ← data generation pipeline
├── analysis.py              ← SQL queries + visualisations
└── README.md
```

---

*Built as a portfolio project to demonstrate SQL database design,
Python data pipelines, and analytical thinking for Data Analyst /
Data Engineer roles in Europe.*