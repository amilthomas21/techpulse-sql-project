import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

DB_PATH = "data/techpulse.db"
OUT_PATH = "outputs/"

def get_conn():
    return sqlite3.connect(DB_PATH)

# ── Query 1: Top 10 most in-demand skills ─────────────────
def query1_top_skills():
    sql = """
        SELECT
            s.skill_name,
            s.category,
            COUNT(js.job_id)                        AS job_count,
            ROUND(s.demand_score, 1)                AS demand_score,
            ROUND(AVG(s.avg_salary_boost), 0)       AS avg_salary_boost
        FROM skills s
        JOIN job_skills js ON s.skill_id = js.skill_id
        GROUP BY s.skill_id
        ORDER BY job_count DESC
        LIMIT 10
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 1: Top 10 In-Demand Skills ──")
    print(df.to_string(index=False))

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(df["skill_name"], df["job_count"], color="steelblue")
    ax.bar_label(bars, padding=3)
    ax.set_xlabel("Number of Job Postings")
    ax.set_title("Top 10 Most In-Demand Skills in AI/Tech Jobs")
    ax.invert_yaxis()
    plt.tight_layout()
    plt.savefig(OUT_PATH + "q1_top_skills.png", dpi=150)
    plt.close()
    print("Chart saved: outputs/q1_top_skills.png")

# ── Query 2: Average salary by country + experience level ─
def query2_salary_by_country():
    sql = """
        SELECT
            l.country,
            jp.experience_level,
            ROUND(AVG(jp.salary_min), 0)  AS avg_salary_min,
            ROUND(AVG(jp.salary_max), 0)  AS avg_salary_max,
            COUNT(*)                       AS job_count
        FROM job_postings jp
        JOIN locations l ON jp.location_id = l.location_id
        GROUP BY l.country, jp.experience_level
        HAVING job_count >= 3
        ORDER BY avg_salary_max DESC
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 2: Avg Salary by Country & Level ──")
    print(df.to_string(index=False))

# ── Query 3: Company hiring ranking with window functions ──
def query3_company_ranking():
    sql = """
        SELECT
            c.company_name,
            c.country,
            c.size,
            COUNT(jp.job_id)                              AS total_jobs,
            RANK() OVER (ORDER BY COUNT(jp.job_id) DESC) AS hiring_rank,
            ROUND(AVG(jp.salary_max), 0)                  AS avg_max_salary
        FROM companies c
        JOIN job_postings jp ON c.company_id = jp.company_id
        GROUP BY c.company_id
        ORDER BY hiring_rank
        LIMIT 10
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 3: Top Hiring Companies (Window Function) ──")
    print(df.to_string(index=False))

# ── Query 4: Skill co-occurrence (self-join) ───────────────
def query4_skill_cooccurrence():
    sql = """
        SELECT
            s1.skill_name   AS skill_a,
            s2.skill_name   AS skill_b,
            COUNT(*)        AS times_together
        FROM job_skills js1
        JOIN job_skills js2  ON js1.job_id   = js2.job_id
                             AND js1.skill_id < js2.skill_id
        JOIN skills s1       ON js1.skill_id  = s1.skill_id
        JOIN skills s2       ON js2.skill_id  = s2.skill_id
        GROUP BY s1.skill_id, s2.skill_id
        ORDER BY times_together DESC
        LIMIT 10
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 4: Top Skill Co-occurrences (Self-Join) ──")
    print(df.to_string(index=False))

# ── Query 5: Jobs paying above country average (subquery) ──
def query5_above_avg_salary():
    sql = """
        SELECT
            jp.title,
            c.company_name,
            l.country,
            ROUND(jp.salary_max, 0)  AS salary_max,
            ROUND((
                SELECT AVG(jp2.salary_max)
                FROM job_postings jp2
                JOIN locations l2 ON jp2.location_id = l2.location_id
                WHERE l2.country = l.country
            ), 0)                    AS country_avg_salary,
            ROUND(jp.salary_max - (
                SELECT AVG(jp2.salary_max)
                FROM job_postings jp2
                JOIN locations l2 ON jp2.location_id = l2.location_id
                WHERE l2.country = l.country
            ), 0)                    AS above_avg_by
        FROM job_postings jp
        JOIN companies c  ON jp.company_id  = c.company_id
        JOIN locations l  ON jp.location_id = l.location_id
        WHERE jp.salary_max > (
            SELECT AVG(jp2.salary_max)
            FROM job_postings jp2
            JOIN locations l2 ON jp2.location_id = l2.location_id
            WHERE l2.country = l.country
        )
        ORDER BY above_avg_by DESC
        LIMIT 15
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 5: Jobs Above Country Avg Salary (Correlated Subquery) ──")
    print(df.to_string(index=False))

# ── Query 6: Monthly hiring trend ─────────────────────────
def query6_monthly_trend():
    sql = """
        SELECT
            STRFTIME('%Y-%m', posted_date)  AS month,
            COUNT(*)                         AS jobs_posted,
            ROUND(AVG(salary_max), 0)        AS avg_salary_max
        FROM job_postings
        GROUP BY month
        ORDER BY month
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 6: Monthly Hiring Trend ──")
    print(df.to_string(index=False))

    fig, ax1 = plt.subplots(figsize=(12, 5))
    ax1.bar(df["month"], df["jobs_posted"], color="steelblue", alpha=0.7, label="Jobs Posted")
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Jobs Posted", color="steelblue")
    ax1.tick_params(axis="x", rotation=45)

    ax2 = ax1.twinx()
    ax2.plot(df["month"], df["avg_salary_max"], color="tomato",
             marker="o", linewidth=2, label="Avg Max Salary")
    ax2.set_ylabel("Avg Max Salary (€)", color="tomato")

    plt.title("Monthly Hiring Trend & Salary")
    fig.tight_layout()
    plt.savefig(OUT_PATH + "q6_monthly_trend.png", dpi=150)
    plt.close()
    print("Chart saved: outputs/q6_monthly_trend.png")

# ── Query 7: CTE — underrated cities ──────────────────────
def query7_underrated_cities():
    sql = """
        WITH city_stats AS (
            SELECT
                l.city,
                l.country,
                l.tech_hub_rank,
                l.avg_cost_of_living,
                COUNT(jp.job_id)          AS total_jobs,
                ROUND(AVG(jp.salary_max), 0) AS avg_salary
            FROM locations l
            LEFT JOIN job_postings jp ON l.location_id = jp.location_id
            GROUP BY l.location_id
        ),
        ranked AS (
            SELECT *,
                ROUND(avg_salary / avg_cost_of_living, 2) AS salary_to_cost_ratio
            FROM city_stats
        )
        SELECT
            city, country, tech_hub_rank,
            avg_cost_of_living, avg_salary,
            salary_to_cost_ratio
        FROM ranked
        WHERE total_jobs > 5
        ORDER BY salary_to_cost_ratio DESC
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 7: Best Cities (Salary-to-Cost Ratio) via CTE ──")
    print(df.to_string(index=False))

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(df["city"], df["salary_to_cost_ratio"], color="mediumseagreen")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_ylabel("Salary / Cost of Living Ratio")
    ax.set_title("Best Cities for AI/Tech Jobs (Salary vs Cost of Living)")
    ax.tick_params(axis="x", rotation=35)
    plt.tight_layout()
    plt.savefig(OUT_PATH + "q7_best_cities.png", dpi=150)
    plt.close()
    print("Chart saved: outputs/q7_best_cities.png")

# ── Query 8: Remote policy vs avg salary ──────────────────
def query8_remote_vs_salary():
    sql = """
        SELECT
            c.remote_policy,
            COUNT(jp.job_id)              AS total_jobs,
            ROUND(AVG(jp.salary_min), 0)  AS avg_salary_min,
            ROUND(AVG(jp.salary_max), 0)  AS avg_salary_max
        FROM job_postings jp
        JOIN companies c ON jp.company_id = c.company_id
        GROUP BY c.remote_policy
        ORDER BY avg_salary_max DESC
    """
    df = pd.read_sql_query(sql, get_conn())
    print("\n── Query 8: Remote Policy vs Salary ──")
    print(df.to_string(index=False))

# ── Run all ────────────────────────────────────────────────
if __name__ == "__main__":
    os.makedirs(OUT_PATH, exist_ok=True)
    print("Running TechPulse SQL Analysis...\n")

    query1_top_skills()
    query2_salary_by_country()
    query3_company_ranking()
    query4_skill_cooccurrence()
    query5_above_avg_salary()
    query6_monthly_trend()
    query7_underrated_cities()
    query8_remote_vs_salary()

    print("\nAll queries done! Check the outputs/ folder for charts.")