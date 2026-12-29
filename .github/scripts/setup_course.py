"""Copy the course issues, labels and milestones into a copy of the template."""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

API = "https://api.github.com"
FOOTER = re.compile(r"\n*---\n_[^\n]*_\s*\Z")
REMOVED_LABELS = ("enhancement",)


def request(method: str, path: str, data: dict[str, Any] | None = None) -> Any:
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(API + path, data=body, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as response:
        text = response.read()
    return json.loads(text) if text else None


def list_all(path: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    page = 1
    while True:
        joiner = "&" if "?" in path else "?"
        batch = request("GET", f"{path}{joiner}per_page=100&page={page}")
        items.extend(batch)
        if len(batch) < 100:
            return items
        page += 1


def strip_footer(text: str | None) -> str:
    return FOOTER.sub("", text or "").rstrip() + "\n" if text else ""


def copy_labels(source: str, target: str, dry_run: bool) -> None:
    existing = {label["name"] for label in list_all(f"/repos/{target}/labels")}
    for label in list_all(f"/repos/{source}/labels"):
        if label["name"] in existing:
            continue
        print(f"Label: {label['name']}")
        if not dry_run:
            request(
                "POST",
                f"/repos/{target}/labels",
                {
                    "name": label["name"],
                    "color": label["color"],
                    "description": label["description"] or "",
                },
            )


def remove_labels(source: str, target: str, dry_run: bool) -> None:
    kept = {label["name"] for label in list_all(f"/repos/{source}/labels")}
    for label in list_all(f"/repos/{target}/labels"):
        if label["name"] in REMOVED_LABELS and label["name"] not in kept:
            print(f"Remove label: {label['name']}")
            if not dry_run:
                name = urllib.parse.quote(label["name"])
                request("DELETE", f"/repos/{target}/labels/{name}")


def copy_milestones(source: str, target: str, dry_run: bool) -> dict[str, int]:
    numbers = {
        milestone["title"]: milestone["number"]
        for milestone in list_all(f"/repos/{target}/milestones?state=all")
    }
    for milestone in list_all(f"/repos/{source}/milestones?state=all"):
        if milestone["title"] in numbers:
            continue
        print(f"Milestone: {milestone['title']}")
        if dry_run:
            numbers[milestone["title"]] = milestone["number"]
            continue
        created = request(
            "POST",
            f"/repos/{target}/milestones",
            {
                "title": milestone["title"],
                "description": strip_footer(milestone["description"]),
            },
        )
        numbers[milestone["title"]] = created["number"]
    return numbers


def copy_issues(
    source: str, target: str, milestones: dict[str, int], dry_run: bool
) -> None:
    existing = {
        issue["title"]
        for issue in list_all(f"/repos/{target}/issues?state=all")
        if "pull_request" not in issue
    }
    issues = [
        issue
        for issue in list_all(f"/repos/{source}/issues?state=all")
        if "pull_request" not in issue
    ]
    for issue in sorted(issues, key=lambda item: item["number"]):
        if issue["title"] in existing:
            continue
        print(f"Issue #{issue['number']}: {issue['title']}")
        if dry_run:
            continue
        data: dict[str, Any] = {
            "title": issue["title"],
            "body": strip_footer(issue["body"]),
            "labels": [label["name"] for label in issue["labels"]],
        }
        if issue["milestone"]:
            data["milestone"] = milestones[issue["milestone"]["title"]]
        created = request("POST", f"/repos/{target}/issues", data)
        if created["number"] != issue["number"]:
            print(
                f"Warning: {issue['title']} is #{created['number']} here "
                f"but #{issue['number']} in {source}, so its links may not match."
            )
        time.sleep(1)


def main() -> int:
    source = os.environ["SOURCE_REPOSITORY"]
    target = os.environ["GITHUB_REPOSITORY"]
    dry_run = os.environ.get("DRY_RUN") == "1"
    if source == target:
        print("This is the course template itself, so there is nothing to copy.")
        return 0
    try:
        copy_labels(source, target, dry_run)
        remove_labels(source, target, dry_run)
        milestones = copy_milestones(source, target, dry_run)
        copy_issues(source, target, milestones, dry_run)
    except urllib.error.HTTPError as error:
        print(f"GitHub answered {error.code}: {error.read().decode()}")
        return 1
    print("Course setup finished.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
