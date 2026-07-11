# Job Market Analytics Dashboard — India

An end-to-end data pipeline and Power BI dashboard analyzing job market trends across India — skill demand, salary transparency, and posting activity by role, location, and category.

Built from raw API data through Python ETL into a star-schema Power BI model, this project focuses on answering one core question: **what does the current tech/analytics job market in India actually look like, and what skills does it demand?**

---

## 🔗 Live Files
- Power BI file: [`job-market-analytics.pbix`](./job-market-analytics.pbix)
- Sample cleaned data: [`data/sample_fact_jobs.csv`](./data/sample_fact_jobs.csv)

---

## 📊 Dashboard Overview

### Page 1 — Overview
![Overview](./screenshots/overview.png)

KPI summary (total postings, % with salary disclosed, average salary), a posting-volume trend over time, and a breakdown of postings by job category.

### Page 2 — Skills Analysis
![Skills Analysis](./screenshots/skills_analysis.png)

Top in-demand skills extracted from job descriptions, with an interactive role slicer (Data Analyst / Data Scientist / Business Analyst / Software Engineer) that lets viewers filter skill demand by specific role.

### Page 3 — Salary & Location
![Salary and Location](./screenshots/salary_location.png)

Salary trends by location and category, with a button-driven bookmark toggle to switch between "Salary View" and "Postings Volume View" for the same location chart — since the highest-paying locations aren't always the ones with the most postings.

---

## 🗂️ Data Model

![Data Model](./screenshots/data_model.png)

Built as a star schema rather than a single flat table:

- **`fact_jobs`** — one row per job posting (title, company, location, category, dates, salary range)
- **`dim_date`** — calendar table enabling time-intelligence measures (month-over-month trends, rolling windows)
- **`bridge_job_skills`** — many-to-many bridge table linking each posting to the skills detected in its description

This structure keeps the model normalized and lets skill-level and time-level analysis scale independently of the fact table.

---

## ⚙️ Pipeline & Tech Stack

```
Adzuna Jobs API (raw JSON)
        ↓
Python (requests, pandas) — extraction
        ↓
Python (pandas, re) — cleaning, deduplication, skill extraction via keyword matching
        ↓
Star schema CSVs (fact + dimension + bridge tables)
        ↓
Power BI — data model, DAX measures, report
```

**Tools used:** Python (requests, pandas, python-dotenv), Adzuna Jobs API, Power BI Desktop, DAX

**Key DAX measures:**
- Time-intelligence rolling postings count (`DATESINPERIOD`)
- Dynamic skill demand % (`DISTINCTCOUNT` over the bridge table, filter-context aware)
- Salary metrics conditioned on disclosure (`CALCULATE` with boolean filters)

---

## 💡 Key Insights

*(Fill in exact figures from your dashboard once finalized — draft numbers below based on the build)*

- Across 1,195 unique postings pulled for Data Analyst, Business Analyst, Data Scientist, and Software Engineer roles, only **~24% disclosed a salary range** — most Indian job listings omit compensation data entirely.
- **SQL, Python, and Excel** are the most frequently mentioned skills across postings, ahead of specialized tools like Power BI or cloud platforms (AWS/Azure).
- **IT Jobs** dominate the category breakdown by a wide margin over Consultancy, Sales, or Engineering listings.
- The highest-paying locations and the locations with the most postings aren't the same — a handful of cities show high posting volume without correspondingly high disclosed salaries.

---

## ⚠️ Limitations

- Skill extraction is based on keyword matching against a fixed list of ~27 technical terms, not NLP-based entity recognition — this undercounts skills mentioned in non-standard phrasing.
- Only ~16% of postings (194 of 1,195) had at least one skill match, likely due to short or templated job descriptions in the API response. Skill-demand percentages are calculated against this smaller subset, not the full dataset — the dashboard makes this explicit via a "postings analyzed" indicator on the Skills page.
- Data reflects postings retrievable through Adzuna's free-tier API at time of collection and is not a complete census of the Indian job market.

---

## 🚀 How to Run This Yourself

1. Clone this repo
2. Get a free Adzuna API key at [developer.adzuna.com](https://developer.adzuna.com/)
3. Create a `.env` file:
   ```
   ADZUNA_APP_ID=your_app_id
   ADZUNA_APP_KEY=your_app_key
   ```
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Run the pipeline:
   ```
   python fetch_jobs.py
   python clean_jobs.py
   ```
6. Open `job-market-analytics.pbix` in Power BI Desktop and refresh data sources to point at your local CSVs

---

## 📁 Repo Structure

```
job-market-dashboard/
├── README.md
├── .gitignore
├── fetch_jobs.py
├── clean_jobs.py
├── requirements.txt
├── job-market-analytics.pbix
├── data/
│   └── sample_fact_jobs.csv
└── screenshots/
    ├── overview.png
    ├── skills_analysis.png
    ├── salary_location.png
    └── data_model.png
```

---

## 👤 Author

Aakriti Sharma
[GitHub](https://github.com/aakritisharma001) 
