"""Redraws the contribution chart from GitHub's own numbers. A workflow runs this every day."""

import json
import os
import urllib.request
from datetime import date

from build import THEMES, activity

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  restrictedContributionsCount
  contributionCalendar { totalContributions weeks { contributionDays { weekday date contributionCount } } }
} } }"""

request = urllib.request.Request(
    "https://api.github.com/graphql",
    json.dumps({"query": QUERY, "variables": {"login": os.environ["LOGIN"]}}).encode(),
    {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
)
with urllib.request.urlopen(request) as response:
    found = json.load(response)["data"]["user"]["contributionsCollection"]

calendar = found["contributionCalendar"]
weeks = [
    [(d["weekday"], date.fromisoformat(d["date"]), d["contributionCount"]) for d in week["contributionDays"]]
    for week in calendar["weeks"]
]
print(f"{calendar['totalContributions']} contributions, {found['restrictedContributionsCount']} of them private")
for theme, t in THEMES.items():
    activity(theme, t, calendar["totalContributions"], weeks)
