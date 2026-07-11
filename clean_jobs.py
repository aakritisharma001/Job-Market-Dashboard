import pandas as pd
import re

# ---------- 1. Load raw data ----------
df = pd.read_csv("raw_jobs.csv")
print(f"Loaded {len(df)} rows")

# ---------- 2. Select & rename relevant columns ----------
cols_map = {
    "id": "job_id",
    "title": "job_title",
    "company.display_name": "company_name",
    "location.display_name": "location_name",
    "location.area": "location_area",
    "category.label": "category",
    "created": "date_posted",
    "salary_min": "salary_min",
    "salary_max": "salary_max",
    "contract_time": "contract_time",
    "description": "description",
    "search_query": "search_query",
    "redirect_url": "job_url"
}

existing_cols = {k: v for k, v in cols_map.items() if k in df.columns}
df = df[list(existing_cols.keys())].rename(columns=existing_cols)

# ---------- 3. Parse dates ----------
df["date_posted"] = pd.to_datetime(df["date_posted"], errors="coerce")

# ---------- 4. Handle missing salary data ----------
df["has_salary_data"] = df["salary_min"].notna() & (df["salary_max"] > 0)
df["salary_avg"] = df[["salary_min", "salary_max"]].mean(axis=1)

# ---------- 5. Deduplicate ----------
before = len(df)
df = df.drop_duplicates(subset=["job_id"])
print(f"Removed {before - len(df)} duplicate postings")

# ---------- 6. Extract skills from description text ----------
SKILLS = [
    "Python", "SQL", "Power BI", "Excel", "Tableau", "R programming",
    "Java", "AWS", "Azure", "Machine Learning", "Deep Learning",
    "Spark", "Hadoop", "MongoDB", "MySQL", "PostgreSQL", "Git",
    "Docker", "Kubernetes", "C++", "JavaScript", "React", "Node.js",
    "Statistics", "A/B Testing", "ETL", "Data Visualization"
]


def find_skills(text):
    if pd.isna(text):
        return []
    text_lower = text.lower()
    found = []
    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text_lower):
            found.append(skill)
    return found


df["skills_found"] = df["description"].apply(find_skills)

# ---------- 7. Build skills bridge table ----------
skills_rows = []
for _, row in df.iterrows():
    for skill in row["skills_found"]:
        skills_rows.append({"job_id": row["job_id"], "skill": skill})

skills_bridge = pd.DataFrame(skills_rows)
print(
    f"Extracted {len(skills_bridge)} skill mentions across {df['skills_found'].apply(len).gt(0).sum()} postings")

# ---------- 8. Save outputs ----------
fact_cols = [
    "job_id", "job_title", "company_name", "location_name", "location_area",
    "category", "date_posted", "salary_min", "salary_max", "salary_avg",
    "has_salary_data", "contract_time", "search_query", "job_url"
]
fact_cols = [c for c in fact_cols if c in df.columns]

df[fact_cols].to_csv("fact_jobs.csv", index=False)
skills_bridge.to_csv("bridge_job_skills.csv", index=False)

print("\nSaved fact_jobs.csv and bridge_job_skills.csv")
print(f"Fact table: {df[fact_cols].shape}")
print(f"Skills bridge table: {skills_bridge.shape}")
