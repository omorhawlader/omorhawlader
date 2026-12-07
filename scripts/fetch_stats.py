"""Reads the live "contributions last year" number from GitHub and saves it in data.json.

Needs GH_TOKEN and PROFILE_USER in the environment. Changes nothing when GitHub cannot be reached.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data.json"
QUERY = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}"


def main():
    token, user = os.environ.get("GH_TOKEN"), os.environ.get("PROFILE_USER")
    if not token or not user:
        sys.exit("GH_TOKEN and PROFILE_USER are required")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": user}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    total = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    data = json.loads(DATA.read_text())
    old = data["stats"]["contributions_last_year"]
    if total <= 0:
        sys.exit(f"GitHub returned {total}; keeping {old}")
    data["stats"]["contributions_last_year"] = total
    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"contributions_last_year: {old} -> {total}")


if __name__ == "__main__":
    main()
