"""Copy the course project board to a student and add their course issues."""

import json
import os
import sys
import time
import urllib.error
import urllib.request
from typing import Any

API = "https://api.github.com"


class GraphQLError(Exception):
    pass


def request(method: str, path: str, data: dict[str, Any] | None = None) -> Any:
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(API + path, data=body, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Authorization", f"Bearer {os.environ['PROJECT_TOKEN']}")
    with urllib.request.urlopen(req) as response:
        text = response.read()
    return json.loads(text) if text else None


def graphql(query: str, **variables: Any) -> Any:
    result = request("POST", "/graphql", {"query": query, "variables": variables})
    if result.get("errors"):
        raise GraphQLError("; ".join(error["message"] for error in result["errors"]))
    return result["data"]


def list_issues(repository: str) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    page = 1
    while True:
        batch = request(
            "GET", f"/repos/{repository}/issues?state=all&per_page=100&page={page}"
        )
        issues.extend(issue for issue in batch if "pull_request" not in issue)
        if len(batch) < 100:
            return sorted(issues, key=lambda issue: issue["number"])
        page += 1


def find_or_copy_project(
    owner: str, name: str, source_owner: str, source_number: int
) -> tuple[str, str]:
    data = graphql(
        """
        query($owner: String!, $name: String!, $source: String!, $number: Int!) {
          repository(owner: $owner, name: $name) { id }
          user(login: $owner) {
            id
            projectsV2(first: 100) { nodes { id title url } }
          }
          template: user(login: $source) {
            projectV2(number: $number) { id title }
          }
        }
        """,
        owner=owner,
        name=name,
        source=source_owner,
        number=source_number,
    )
    template = data["template"]["projectV2"]
    for project in data["user"]["projectsV2"]["nodes"]:
        if project["title"] == template["title"]:
            print(f"Using your existing board: {project['url']}")
            return project["id"], data["repository"]["id"]
    copied = graphql(
        """
        mutation($project: ID!, $owner: ID!, $title: String!) {
          copyProjectV2(input: {
            projectId: $project, ownerId: $owner, title: $title,
            includeDraftIssues: false
          }) { projectV2 { id url } }
        }
        """,
        project=template["id"],
        owner=data["user"]["id"],
        title=template["title"],
    )["copyProjectV2"]["projectV2"]
    print(f"Copied the course board: {copied['url']}")
    return copied["id"], data["repository"]["id"]


def link_repository(project: str, repository: str) -> None:
    try:
        graphql(
            """
            mutation($project: ID!, $repository: ID!) {
              linkProjectV2ToRepository(input: {
                projectId: $project, repositoryId: $repository
              }) { repository { id } }
            }
            """,
            project=project,
            repository=repository,
        )
    except GraphQLError as error:
        print(f"Skipped linking the board to the repository: {error}")


def board_state(project: str) -> tuple[set[str], dict[str, Any] | None]:
    added: set[str] = set()
    status = None
    cursor = None
    while True:
        node = graphql(
            """
            query($project: ID!, $cursor: String) {
              node(id: $project) {
                ... on ProjectV2 {
                  field(name: "Status") {
                    ... on ProjectV2SingleSelectField { id options { id name } }
                  }
                  items(first: 100, after: $cursor) {
                    nodes { content { ... on Issue { id } } }
                    pageInfo { hasNextPage endCursor }
                  }
                }
              }
            }
            """,
            project=project,
            cursor=cursor,
        )["node"]
        status = node["field"]
        for item in node["items"]["nodes"]:
            if item["content"]:
                added.add(item["content"]["id"])
        if not node["items"]["pageInfo"]["hasNextPage"]:
            return added, status
        cursor = node["items"]["pageInfo"]["endCursor"]


def add_issues(project: str, repository: str) -> None:
    added, status = board_state(project)
    options = {
        option["name"]: option["id"] for option in (status or {}).get("options", [])
    }
    for issue in list_issues(repository):
        if issue["node_id"] in added:
            continue
        item = graphql(
            """
            mutation($project: ID!, $content: ID!) {
              addProjectV2ItemById(input: {projectId: $project, contentId: $content}) {
                item { id }
              }
            }
            """,
            project=project,
            content=issue["node_id"],
        )["addProjectV2ItemById"]["item"]["id"]
        column = "Done" if issue["state"] == "closed" else "Backlog"
        if status and column in options:
            graphql(
                """
                mutation($project: ID!, $item: ID!, $field: ID!, $option: String!) {
                  updateProjectV2ItemFieldValue(input: {
                    projectId: $project, itemId: $item, fieldId: $field,
                    value: {singleSelectOptionId: $option}
                  }) { projectV2Item { id } }
                }
                """,
                project=project,
                item=item,
                field=status["id"],
                option=options[column],
            )
        print(f"Added #{issue['number']}: {issue['title']}")
        time.sleep(0.5)


def main() -> int:
    repository = os.environ["GITHUB_REPOSITORY"]
    owner, name = repository.split("/")
    try:
        project, repository_id = find_or_copy_project(
            owner,
            name,
            os.environ["SOURCE_OWNER"],
            int(os.environ["SOURCE_PROJECT"]),
        )
        link_repository(project, repository_id)
        add_issues(project, repository)
    except (GraphQLError, urllib.error.HTTPError) as error:
        detail = (
            error.read().decode()
            if isinstance(error, urllib.error.HTTPError)
            else error
        )
        print(f"Board setup failed: {detail}")
        print("Check that PROJECT_TOKEN is saved and has the repo and project scopes.")
        return 1
    print("Board setup finished.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
