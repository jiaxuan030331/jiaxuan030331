"""Rewrite the block between the activity markers in README.md with the
most recent public PRs and issues opened in other people's repositories."""
import json
import subprocess
import sys

USER = "jiaxuan030331"
LIMIT = 10
START = "<!-- activity:start -->"
END = "<!-- activity:end -->"


def fetch():
    query = f"author:{USER} is:public -user:{USER}"
    out = subprocess.run(
        [
            "gh", "api", "-X", "GET", "search/issues",
            "-f", f"q={query}", "-f", "sort=created", "-f", "order=desc",
            "-F", f"per_page={LIMIT}",
        ],
        check=True, capture_output=True, text=True,
    ).stdout
    return json.loads(out)["items"]


def line(item):
    repo = item["repository_url"].split("/repos/")[1]
    pr = item.get("pull_request")
    if pr:
        state = "merged" if pr.get("merged_at") else item["state"]
        kind = "PR"
    else:
        state = item["state"]
        kind = "issue"
    title = item["title"].replace("|", "\\|").strip()
    return f"- {kind} · {state} · [{repo}#{item['number']}]({item['html_url']}) — {title}"


def main(path):
    # Drop pull requests that were closed without being merged.
    items = [
        i for i in fetch()
        if not (i.get("pull_request") and i["state"] == "closed"
                and not i["pull_request"].get("merged_at"))
    ]
    body = "\n".join(line(i) for i in items) or "- (nothing yet)"
    text = open(path, encoding="utf-8").read()
    a, b = text.index(START) + len(START), text.index(END)
    new = text[:a] + "\n" + body + "\n" + text[b:]
    if new != text:
        open(path, "w", encoding="utf-8").write(new)
        print("updated")
    else:
        print("unchanged")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "README.md")
