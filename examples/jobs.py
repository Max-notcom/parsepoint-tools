"""Get open engineering jobs from company career sites (pip install apify-client)."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("parsepoint/career-site-jobs-scraper").call(run_input={
    "companies": ["greenhouse:airbnb", "lever:palantir", "ashby:openai"],
    "keywords": ["engineer"],
    "remoteOnly": False,
    "maxJobsPerCompany": 20,
})
for job in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(job["companyName"], "|", job["title"], "|", job["location"], "|", job.get("salaryText"))
