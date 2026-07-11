import requests
import pandas as pd
import time
import os
from dotenv import load_dotenv

load_dotenv()
APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")
COUNTRY = "in"


def fetch_jobs(query="data analyst", pages=10):
    all_jobs = []
    for page in range(1, pages + 1):
        url = f"https://api.adzuna.com/v1/api/jobs/{COUNTRY}/search/{page}"
        params = {
            "app_id": APP_ID,
            "app_key": APP_KEY,
            "results_per_page": 50,
            "what": query,
            "content-type": "application/json"
        }
        resp = requests.get(url, params=params)
        if resp.status_code != 200:
            print(f"Failed on page {page}: {resp.status_code}")
            break
        data = resp.json().get("results", [])
        if not data:
            print(f"No more results after page {page - 1}")
            break
        all_jobs.extend(data)
        print(
            f"Page {page}: pulled {len(data)} jobs (total so far: {len(all_jobs)})")
        time.sleep(1)
    return all_jobs


if __name__ == "__main__":
    queries = ["data analyst", "business analyst",
               "data scientist", "software engineer"]
    all_results = []

    for q in queries:
        print(f"\nFetching: {q}")
        jobs = fetch_jobs(query=q, pages=10)
        for j in jobs:
            j["search_query"] = q  # tag which query pulled this, useful later
        all_results.extend(jobs)

    df = pd.json_normalize(all_results)
    df.to_csv("raw_jobs.csv", index=False)
    print(f"\nDone. Total rows: {len(df)}. Saved to raw_jobs.csv")
