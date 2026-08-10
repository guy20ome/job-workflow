# Job Workflow Automation

## Description
A Python workflow to fetch, filter, and select job offers based on custom criteria.

## Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script:
   ```bash
   python job_workflow.py
   ```

## Customization
- Adjust criteria in `filter_jobs()` (e.g., `min_salary`, `target_location`).
- Replace `fetch_jobs_from_web()` with actual `web_search` calls in Vibe.

## Scheduling
Use `cron` or Zapier to run `job_workflow.py` daily.