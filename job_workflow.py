import concurrent.futures
import random
from datetime import datetime

def fetch_jobs_from_web():
    # Replace with actual web_search call in Vibe
    import time
    time.sleep(1)  # Simulate delay
    job_titles = ["Software Engineer", "Data Analyst", "Product Manager", "DevOps Engineer", "UX Designer"]
    locations = ["Geneva", "Zurich", "Lausanne", "Basel", "Remote"]
    return [
        {
            "title": random.choice(job_titles),
            "salary": random.randint(80000, 150000),
            "location": random.choice(locations),
            "remote": random.choice([True, False]),
            "date_posted": datetime.now().strftime("%Y-%m-%d")
        }
        for _ in range(20)
    ]

def filter_jobs(jobs, min_salary=100000, target_location="Geneva", remote_required=True):
    return [
        job for job in jobs
        if job["salary"] >= min_salary
        and job["location"] == target_location
        and job["remote"] == remote_required
    ]

def select_top_jobs(filtered_jobs, top_n=5):
    return sorted(filtered_jobs, key=lambda x: x["salary"], reverse=True)[:top_n]

def run_workflow():
    with concurrent.futures.ThreadPoolExecutor() as executor:
        future_fetch = executor.submit(fetch_jobs_from_web)
        jobs = future_fetch.result()
        future_filter = executor.submit(filter_jobs, jobs)
        future_select = executor.submit(select_top_jobs, future_filter.result())
        top_jobs = future_select.result()
    return top_jobs

if __name__ == "__main__":
    top_jobs = run_workflow()
    print("Top Jobs Matching Criteria:")
    for job in top_jobs:
        print(f"{job['title']} | {job['salary']} CHF | {job['location']} | Remote: {job['remote']}")