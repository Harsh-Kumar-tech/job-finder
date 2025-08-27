import requests

API_URL = "https://remotive.com/api/remote-jobs"

def fetch_jobs(query):
    try:
        response = requests.get(API_URL, params={"search": query})
        data = response.json()
        jobs = data.get("jobs", [])[:10]  # take first 10 results
        return [{
            "title": job["title"],
            "company": job["company_name"],
            "url": job["url"]
        } for job in jobs]
    except Exception as e:
        print("Error fetching jobs:", e)
        return []