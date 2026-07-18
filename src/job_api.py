import os
import requests
from dotenv import load_dotenv

# Load .env
load_dotenv()

SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")
if not SERPAPI_API_KEY or SERPAPI_API_KEY.strip() == "":
    raise ValueError("SERPAPI_API_KEY not found in .env")


def fetch_linkedin_jobs(search_query, location="India", rows=20):

    params = {
        "engine": "google_jobs",
        "q": search_query,
        "location": location,
        "api_key": SERPAPI_API_KEY
    }

    response = requests.get(
        "https://serpapi.com/search.json",
        params=params
    )

    data = response.json()

    jobs = []

    for job in data.get("jobs_results", [])[:rows]:

        jobs.append({
            "title": job.get("title"),
            "company": job.get("company_name"),
            "location": job.get("location"),
            "description": job.get("description"),
            "link": job.get("related_links", [{}])[0].get("link")
        })

    return jobs


def fetch_naukri_jobs(search_query, location="India", rows=20):

    params = {
        "engine": "google_jobs",
        "q": search_query,
        "location": location,
        "api_key": SERPAPI_API_KEY
    }

    response = requests.get(
        "https://serpapi.com/search.json",
        params=params
    )

    data = response.json()

    jobs = []

    for job in data.get("jobs_results", [])[:rows]:

        jobs.append({
            "title": job.get("title"),
            "company": job.get("company_name"),
            "location": job.get("location"),
            "description": job.get("description"),
            "link": job.get("related_links", [{}])[0].get("link")
        })

    return jobs