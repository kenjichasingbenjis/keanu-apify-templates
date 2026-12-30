"""Minimal quickstart for konceptkreation/ats-jobs-api-mcp.

Set APIFY_TOKEN in your environment before running:
  pip install apify-client
  python python/quickstart_ats_jobs.py
"""

from __future__ import annotations

import os
import sys

from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Missing APIFY_TOKEN environment variable.")

    client = ApifyClient(token)
    run = client.actor("konceptkreation/ats-jobs-api-mcp").call(
        run_input={
            "ats": ["greenhouse", "lever", "ashby"],
            "postedWithinHours": 24,
            "remoteOnly": True,
            "keywords": ["typescript", "ai"],
            "maxBoards": 12,
            "maxJobs": 10,
            "includeDescription": False,
        },
        memory_mbytes=512,
    )
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(f"Fetched {len(items)} fresh remote jobs:")
    for job in items:
        sal = (
            f"{job.get('compensationMin')}-{job.get('compensationMax')} {job.get('currency')}"
            if job.get("compensationMin") is not None
            else "n/a"
        )
        print(f"- [{job['source']}] {job['company']} | {job['title']} | {sal} | {job['url']}")


if __name__ == "__main__":
    main()
