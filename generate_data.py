import sqlite3
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)

DB_PATH = "data/techpulse.db"

# ── Raw data ──────────────────────────────────────────────
COMPANIES = [
    ("Google DeepMind", "UK", "AI Research", "large"),
    ("Bolt", "Estonia", "Tech", "mid"),
    ("Wise", "UK", "Fintech", "large"),
    ("Pipedrive", "Estonia", "SaaS", "mid"),
    ("Taxify", "Estonia", "Tech", "mid"),
    ("Nordigen", "Latvia", "Fintech", "startup"),
    ("Accenture", "Germany", "Consulting", "large"),
    ("SAP", "Germany", "Enterprise Software", "large"),
    ("Klarna", "Sweden", "Fintech", "large"),
    ("Spotify", "Sweden", "Tech", "large"),
    ("Zalando", "Germany", "E-commerce", "large"),
    ("DataRobot", "USA", "AI/ML", "mid"),
    ("Hugging Face", "USA", "AI Research", "mid"),
    ("Mistral AI", "France", "AI Research", "startup"),
    ("OVHcloud", "France", "Cloud", "large"),
    ("Allegro", "Poland", "E-commerce", "large"),
    ("CD Projekt", "Poland", "Gaming", "mid"),
    ("UiPath", "Romania", "Automation", "large"),
    ("Skype", "Estonia", "Tech", "large"),
    ("Evolution Gaming", "Latvia", "Gaming", "large"),
]

LOCATIONS = [
    ("Riga", "Latvia", "EU-North", 1200, 8),
    ("Tallinn", "Estonia", "EU-North", 1400, 6),
    ("Berlin", "Germany", "EU-West", 2200, 3),
    ("Stockholm", "Sweden", "EU-North", 2800, 2),
    ("Warsaw", "Poland", "EU-East", 1300, 7),
    ("Paris", "France", "EU-West", 2600, 4),
    ("Amsterdam", "Netherlands", "EU-West", 2500, 5),
    ("Helsinki", "Finland", "EU-North", 2100, 9),
    ("Vilnius", "Lithuania", "EU-North", 1100, 10),
    ("Bucharest", "Romania", "EU-East", 900, 11),
    ("London", "UK", "EU-West", 3200, 1),
    ("Krakow", "Poland", "EU-East", 1100, 12),
    ("Munich", "Germany", "EU-West", 2600, 3),
    ("Gothenburg", "Sweden", "EU-North", 2400, 6),
    ("Lisbon", "Portugal", "EU-South", 1500, 8),
]

SKILLS = [
    ("Python", "Programming", "technical", 9.5, 12000),
    ("SQL", "Database", "technical", 9.2, 10000),
    ("Machine Learning", "AI/ML", "technical", 9.0, 15000),
    ("Deep Learning", "AI/ML", "technical", 8.5, 17000),
    ("Apache Spark", "Data Engineering", "tool", 8.0, 13000),
    ("dbt", "Data Engineering", "tool", 7.8, 11000),
    ("Airflow", "Data Engineering", "tool", 7.5, 11500),
    ("Docker", "DevOps", "tool", 8.2, 10000),
    ("Kubernetes", "DevOps", "tool", 7.9, 12000),
    ("Power BI", "Analytics", "tool", 7.0, 8000),
    ("Tableau", "Analytics", "tool", 7.2, 8500),
    ("R", "Programming", "technical", 6.5, 9000),
    ("Scala", "Programming", "technical", 7.0, 13000),
    ("TensorFlow", "AI/ML", "tool", 8.0, 14000),
    ("PyTorch", "AI/ML", "tool", 8.3, 15000),
    ("AWS", "Cloud", "tool", 8.6, 13000),
    ("Azure", "Cloud", "tool", 8.1, 12000),
    ("Google Cloud", "Cloud", "tool", 7.8, 11500),
    ("Kafka", "Data Engineering", "tool", 7.6, 12500),
    ("PostgreSQL", "Database", "technical", 8.0, 9500),
    ("MongoDB", "Database", "technical", 7.3, 9000),
    ("FastAPI", "Programming", "tool", 7.5, 10000),
    ("Statistics", "Analytics", "technical", 8.0, 10000),
    ("Data Visualization", "Analytics", "technical", 7.8, 8500),
    ("Communication", "Soft Skills", "soft", 8.5, 5000),
    ("Problem Solving", "Soft Skills", "soft", 9.0, 5000),
    ("Team Collaboration", "Soft Skills", "soft", 8.8, 4000),
    ("LLMs", "AI/ML", "technical", 9.1, 18000),
    ("NLP", "AI/ML", "technical", 8.4, 15000),
    ("ETL Pipelines", "Data Engineering", "technical", 8.0, 11000),
]

JOB_TITLES = [
    ("Data Analyst", "junior", 25000, 40000),
    ("Data Analyst", "mid", 40000, 60000),
    ("Data Analyst", "senior", 60000, 85000),
    ("Data Engineer", "junior", 30000, 48000),
    ("Data Engineer", "mid", 48000, 70000),
    ("Data Engineer", "senior", 70000, 100000),
    ("ML Engineer", "junior", 35000, 55000),
    ("ML Engineer", "mid", 55000, 80000),
    ("ML Engineer", "senior", 80000, 120000),
    ("AI Researcher", "senior", 90000, 140000),
    ("AI Researcher", "lead", 120000, 180000),
    ("BI Developer", "junior", 25000, 38000),
    ("BI Developer", "mid", 38000, 58000),
    ("Analytics Engineer", "mid", 45000, 68000),
    ("Analytics Engineer", "senior", 68000, 95000),
    ("Data Scientist", "junior", 32000, 50000),
    ("Data Scientist", "mid", 50000, 75000),
    ("Data Scientist", "senior", 75000, 110000),
    ("MLOps Engineer", "mid", 55000, 80000),
    ("MLOps Engineer", "senior", 80000, 115000),
]

SKILL_MAP = {
    "Data Analyst":       ["SQL", "Python", "Power BI", "Tableau", "Statistics", "Data Visualization", "Excel"],
    "Data Engineer":      ["Python", "SQL", "Apache Spark", "Airflow", "dbt", "Kafka", "ETL Pipelines", "Docker", "AWS"],
    "ML Engineer":        ["Python", "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "Docker", "Kubernetes", "AWS"],
    "AI Researcher":      ["Python", "Deep Learning", "PyTorch", "LLMs", "NLP", "Machine Learning", "Statistics"],
    "BI Developer":       ["SQL", "Power BI", "Tableau", "Data Visualization", "Statistics"],
    "Analytics Engineer": ["SQL", "dbt", "Python", "Data Visualization", "Statistics", "Airflow"],
    "Data Scientist":     ["Python", "SQL", "Machine Learning", "Statistics", "TensorFlow", "R", "Data Visualization"],
    "MLOps Engineer":     ["Python", "Docker", "Kubernetes", "AWS", "Azure", "Airflow", "Machine Learning"],
}

# ── Insert functions ───────────────────────────────────────
def insert_companies(cur):
    for i, (name, country, industry, size) in enumerate(COMPANIES):
        year = random.randint(2000, 2022)
        policy = random.choice(["remote", "hybrid", "onsite"])
        cur.execute("""
            INSERT OR IGNORE INTO companies
            (company_name, country, industry, size, founded_year, remote_policy)
            VALUES (?,?,?,?,?,?)
        """, (name, country, industry, size, year, policy))

def insert_locations(cur):
    for city, country, region, cost, rank in LOCATIONS:
        cur.execute("""
            INSERT OR IGNORE INTO locations
            (city, country, region, avg_cost_of_living, tech_hub_rank)
            VALUES (?,?,?,?,?)
        """, (city, country, region, cost, rank))

def insert_skills(cur):
    for skill_name, category, skill_type, demand, boost in SKILLS:
        cur.execute("""
            INSERT OR IGNORE INTO skills
            (skill_name, category, skill_type, demand_score, avg_salary_boost)
            VALUES (?,?,?,?,?)
        """, (skill_name, category, skill_type, demand, boost))

def insert_jobs_and_skills(cur, n=500):
    cur.execute("SELECT company_id FROM companies")
    company_ids = [r[0] for r in cur.fetchall()]

    cur.execute("SELECT location_id FROM locations")
    location_ids = [r[0] for r in cur.fetchall()]

    cur.execute("SELECT skill_id, skill_name FROM skills")
    skill_lookup = {name: sid for sid, name in cur.fetchall()}

    start_date = datetime(2024, 1, 1)

    for _ in range(n):
        title, level, sal_min, sal_max = random.choice(JOB_TITLES)
        company_id  = random.choice(company_ids)
        location_id = random.choice(location_ids)
        salary_min  = round(random.uniform(sal_min, sal_max * 0.7), 2)
        salary_max  = round(random.uniform(salary_min * 1.2, sal_max), 2)
        posted_date = (start_date + timedelta(days=random.randint(0, 450))).strftime("%Y-%m-%d")
        is_active   = random.choices([1, 0], weights=[80, 20])[0]
        views       = random.randint(50, 5000)

        cur.execute("""
            INSERT INTO job_postings
            (company_id, location_id, title, salary_min, salary_max,
             experience_level, posted_date, is_active, views_count)
            VALUES (?,?,?,?,?,?,?,?,?)
        """, (company_id, location_id, title, salary_min, salary_max,
              level, posted_date, is_active, views))

        job_id = cur.lastrowid

        # Assign relevant skills for this job title
        base_role = title  # exact match in SKILL_MAP
        relevant  = SKILL_MAP.get(base_role, list(skill_lookup.keys()))
        chosen    = random.sample(relevant, k=min(random.randint(3, 6), len(relevant)))

        for skill_name in chosen:
            sid = skill_lookup.get(skill_name)
            if sid:
                is_req  = random.choices([1, 0], weights=[75, 25])[0]
                prof    = random.choice(["beginner", "intermediate", "expert"])
                cur.execute("""
                    INSERT OR IGNORE INTO job_skills
                    (job_id, skill_id, is_required, proficiency_level)
                    VALUES (?,?,?,?)
                """, (job_id, sid, is_req, prof))

def insert_applications(cur):
    cur.execute("SELECT job_id FROM job_postings ORDER BY RANDOM() LIMIT 120")
    job_ids = [r[0] for r in cur.fetchall()]
    statuses = ["applied", "interview", "rejected", "offer"]
    weights  = [40, 30, 25, 5]
    start    = datetime(2024, 3, 1)

    for job_id in job_ids:
        date   = (start + timedelta(days=random.randint(0, 400))).strftime("%Y-%m-%d")
        status = random.choices(statuses, weights=weights)[0]
        cur.execute("""
            INSERT INTO applications (job_id, applied_date, status)
            VALUES (?,?,?)
        """, (job_id, date, status))

# ── Main ───────────────────────────────────────────────────
def main():
    conn = sqlite3.connect(DB_PATH)
    cur  = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON")

    print("Inserting companies...")
    insert_companies(cur)

    print("Inserting locations...")
    insert_locations(cur)

    print("Inserting skills...")
    insert_skills(cur)

    print("Inserting 500 job postings + skills...")
    insert_jobs_and_skills(cur, n=500)

    print("Inserting applications...")
    insert_applications(cur)

    conn.commit()
    conn.close()

    print("\nDone! Database populated successfully.")
    print("Check: data/techpulse.db")

if __name__ == "__main__":
    main()