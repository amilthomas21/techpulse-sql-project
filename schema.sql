-- ============================================
-- TechPulse: AI Job Market Analytics Database
-- ============================================

-- Table 1: Companies
CREATE TABLE IF NOT EXISTS companies (
    company_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name    TEXT NOT NULL UNIQUE,
    country         TEXT NOT NULL,
    industry        TEXT NOT NULL,
    size            TEXT CHECK(size IN ('startup', 'mid', 'large')),
    founded_year    INTEGER,
    remote_policy   TEXT CHECK(remote_policy IN ('remote', 'hybrid', 'onsite'))
);

-- Table 2: Locations
CREATE TABLE IF NOT EXISTS locations (
    location_id         INTEGER PRIMARY KEY AUTOINCREMENT,
    city                TEXT NOT NULL,
    country             TEXT NOT NULL,
    region              TEXT NOT NULL,
    avg_cost_of_living  REAL,
    tech_hub_rank       INTEGER
);

-- Table 3: Skills
CREATE TABLE IF NOT EXISTS skills (
    skill_id            INTEGER PRIMARY KEY AUTOINCREMENT,
    skill_name          TEXT NOT NULL UNIQUE,
    category            TEXT NOT NULL,
    skill_type          TEXT CHECK(skill_type IN ('technical', 'soft', 'tool')),
    demand_score        REAL DEFAULT 0.0,
    avg_salary_boost    REAL DEFAULT 0.0
);

-- Table 4: Job Postings (main table — links to companies + locations)
CREATE TABLE IF NOT EXISTS job_postings (
    job_id              INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id          INTEGER NOT NULL,
    location_id         INTEGER NOT NULL,
    title               TEXT NOT NULL,
    salary_min          REAL,
    salary_max          REAL,
    experience_level    TEXT CHECK(experience_level IN ('junior', 'mid', 'senior', 'lead')),
    posted_date         TEXT NOT NULL,
    is_active           INTEGER DEFAULT 1,
    views_count         INTEGER DEFAULT 0,
    FOREIGN KEY (company_id)  REFERENCES companies(company_id),
    FOREIGN KEY (location_id) REFERENCES locations(location_id)
);

-- Table 5: Job Skills (junction table — links jobs to skills, many-to-many)
CREATE TABLE IF NOT EXISTS job_skills (
    job_id              INTEGER NOT NULL,
    skill_id            INTEGER NOT NULL,
    is_required         INTEGER DEFAULT 1,
    proficiency_level   TEXT CHECK(proficiency_level IN ('beginner', 'intermediate', 'expert')),
    PRIMARY KEY (job_id, skill_id),
    FOREIGN KEY (job_id)   REFERENCES job_postings(job_id),
    FOREIGN KEY (skill_id) REFERENCES skills(skill_id)
);

-- Table 6: Applications (bonus table — tracks job applications)
CREATE TABLE IF NOT EXISTS applications (
    application_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id          INTEGER NOT NULL,
    applied_date    TEXT NOT NULL,
    status          TEXT CHECK(status IN ('applied', 'interview', 'rejected', 'offer')),
    FOREIGN KEY (job_id) REFERENCES job_postings(job_id)
);