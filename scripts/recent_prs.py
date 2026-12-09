"""Update the "Recently merged" list in README.md from GitHub.

Lists the newest pull requests by this account that were merged into other
people's repositories, and rewrites the lines between the RECENT-PRS markers.
If GitHub can't be reached, it stops with an error and leaves README.md as it is.

    GITHUB_TOKEN=... python scripts/recent_prs.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

USER = "kris072008"
LIMIT = 5
README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- RECENT-PRS:START -->", "<!-- RECENT-PRS:END -->"


def fetch() -> list[dict]:
    query = f"is:pr is:merged author:{USER} -user:{USER}"
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
        {"q": query, "sort": "updated", "order": "desc", "per_page": 100}
    )
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    items = [i for i in data.get("items", []) if (i.get("pull_request") or {}).get("merged_at")]
    items.sort(key=lambda i: i["pull_request"]["merged_at"] or "", reverse=True)
    return items[:LIMIT]


def line(item: dict) -> str:
    repo = item["repository_url"].split("/repos/", 1)[1]
    title = re.sub(r"([\\`*_{}\[\]<>()#+!|~&-])", r"\\\1", " ".join(item["title"].split()))
    day = item["pull_request"]["merged_at"][:10]
    return f"- [{title}]({item['html_url']}) in **{repo}**, {day}"


def main() -> int:
    try:
        items = fetch()
    except (OSError, ValueError) as err:  # network, HTTP and JSON errors
        print(f"could not fetch pull requests ({err}); README left unchanged", file=sys.stderr)
        return 1
    if not items:
        print("no merged pull requests found; README left unchanged", file=sys.stderr)
        return 1
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        print("markers not found in README.md", file=sys.stderr)
        return 1
    block = START + "\n" + "\n".join(line(i) for i in items) + "\n" + END
    new = pattern.sub(lambda _: block, text)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print(f"updated {len(items)} pull requests")
    else:
        print("already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
