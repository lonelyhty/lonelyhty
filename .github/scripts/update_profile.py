"""Refresh only the marked sections of the three profile documents (Python 3.10+)."""

import json
import os
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
NOTES = json.loads(Path(__file__).with_name("pr_notes.json").read_text(encoding="utf-8"))
FILES = ("README.md", "README.zh-CN.md", "OPEN_SOURCE_RESUME.md")
STARDIVE = "starixs/StarDive"
CONTRIBUTORS = f"https://api.github.com/repos/{STARDIVE}/contributors?per_page=10"
STATES = ("MERGED", "OPEN", "CLOSED")
SEARCH = "https://github.com/search?q=is%3Apr+author%3Alonelyhty+is%3Apublic"
QUERY = """
query($after: String) {
  user(login: "lonelyhty") {
    pullRequests(first: 100, after: $after, orderBy: {field: CREATED_AT, direction: ASC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        id number state title url
        repository { nameWithOwner visibility stargazerCount forkCount }
      }
    }
  }
}
"""


@dataclass(frozen=True)
class Pull:
    repo: str
    number: int
    state: str
    title: str

    @property
    def url(self):
        return f"https://github.com/{self.repo}/pull/{self.number}"

    def caption(self, zh):
        note = NOTES.get(f"{self.repo}#{self.number}")
        if note:
            return note["zh" if zh else "en"]
        # Untrusted titles must not create Markdown links, HTML, table cells or mentions.
        text = " ".join(self.title.split())
        return re.sub(r"[^\w\s.,，。！、-]|_", lambda m: f"&#{ord(m[0])};", text)


def github_json(url, data=None):
    request = Request(
        url,
        data=data,
        headers={
            "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
            "Content-Type": "application/json",
            "User-Agent": "lonelyhty-profile",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch_page(cursor):
    data = json.dumps({"query": QUERY, "variables": {"after": cursor}}).encode()
    return github_json("https://api.github.com/graphql", data)


def contributor_position():
    """Return the 1-based position in the REST list, not the co-author-inclusive Insights graph."""
    try:
        rows = github_json(CONTRIBUTORS)
    except (URLError, OSError, ValueError):
        print("Contributor data unavailable. Omitting the ranking for this refresh.")
        return None
    if not isinstance(rows, list) or len(rows) != 10:
        return None
    positions = {}
    previous = None
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            return None
        login, count = row.get("login"), row.get("contributions")
        if not isinstance(login, str) or not login or login.casefold() in positions:
            return None
        if type(count) is not int or count < 1 or (previous is not None and count > previous):
            return None
        positions[login.casefold()] = index
        previous = count
    return positions.get("lonelyhty")


def collect(fetch):
    """Read all pages of the author's PR connection, bypassing the search result cap."""
    cursor = total = None
    seen, cursors = set(), set()
    pulls, repos = {}, {}
    while True:
        response = fetch(cursor)
        if response.get("errors"):
            raise ValueError("GitHub returned GraphQL errors. Refusing a partial refresh.")
        page = response["data"]["user"]["pullRequests"]
        if total is None:
            total = page["totalCount"]
        if total != page["totalCount"]:
            raise ValueError("PR count changed during pagination.")
        for node in page["nodes"]:
            if not node or not node["id"] or node["id"] in seen:
                raise ValueError("Missing or duplicated pull request.")
            seen.add(node["id"])
            repo = node["repository"]
            if repo["visibility"] in ("PRIVATE", "INTERNAL"):
                continue
            name = repo["nameWithOwner"]
            number, state = node["number"], node["state"]
            counts = (repo["stargazerCount"], repo["forkCount"])
            if (
                repo["visibility"] != "PUBLIC"
                or not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9._-]+", name)
                or state not in STATES
                or type(number) is not int
                or number < 1
                or any(type(n) is not int or n < 0 for n in counts)
                or (name, number) in pulls
            ):
                raise ValueError("Invalid public PR or repository metadata.")
            pull = Pull(name, number, state, node["title"])
            if node["url"] != pull.url:
                raise ValueError("Inconsistent GitHub PR URL.")
            repos[name] = counts
            pulls[name, number] = pull
        info = page["pageInfo"]
        if info["hasNextPage"] is False:
            break
        cursor = info["endCursor"]
        if not cursor or cursor in cursors or not page["nodes"]:
            raise ValueError("Pagination stalled.")
        cursors.add(cursor)
    if len(seen) != total or not pulls:
        raise ValueError("Incomplete or empty public PR inventory.")
    return list(pulls.values()), repos


def search(label, state=""):
    filters = {"": "", "MERGED": "+is%3Amerged", "OPEN": "+is%3Aopen", "CLOSED": "+is%3Aclosed+is%3Aunmerged"}
    return f"[{label}]({SEARCH}{filters[state]}&type=pullrequests)"


def counted(n, singular, plural=None):
    return f"{n} {singular if n == 1 else plural or singular + 's'}"


def upstream(repo):
    return not repo.lower().startswith("lonelyhty/")


class Profile:
    def __init__(self, pulls, repos, today, *, position=None):
        self.today = today
        self.position = position
        self.repos = repos
        self.total = len(pulls)
        self.groups = {s: defaultdict(list) for s in STATES}
        for pr in sorted(pulls, key=lambda p: p.number):
            self.groups[pr.state][pr.repo].append(pr)
        self.amount = {s: sum(map(len, g.values())) for s, g in self.groups.items()}
        self.voice = {s: len(g.get(STARDIVE, [])) for s, g in self.groups.items()}
        self.merged = [repo for repo in self.groups["MERGED"] if upstream(repo)]
        self.stars = sum(self.repos[name][0] for name in self.merged)

    def project(self, zh):
        base = f"https://github.com/{STARDIVE}"
        url = f"{base}/pulls?q=is%3Apr+author%3Alonelyhty+is%3Amerged"
        n = self.voice["MERGED"]
        label = f"{n} 个 PR 已合并" if zh else counted(n, "merged PR")
        line = f'<sub>StarDive · <a href="{url}">{label}</a>'
        if self.position is not None and 1 <= self.position <= 10:
            rank = "贡献者前十（按提交数）" if zh else "Top 10 contributor by commit count"
            line += f' · <a href="{CONTRIBUTORS}">{rank}</a>'
        return line + "</sub>"

    def stardive(self):
        query = f"https://github.com/{STARDIVE}/pulls?q=is%3Apr+author%3Alonelyhty"
        return (
            f"[{counted(sum(self.voice.values()), 'pull request')}]({query}) · "
            f"[{self.voice['MERGED']} merged]({query}+is%3Amerged) · "
            f"[{self.voice['OPEN']} open]({query}+is%3Aopen) · "
            f"[{self.voice['CLOSED']} closed without merge]({query}+is%3Aclosed+is%3Aunmerged)"
        )

    def summary(self, zh, archive):
        if archive:
            total = counted(self.total, "public pull request")
            return (
                f"{search(total)} across {counted(len(self.repos), 'repository', 'repositories')} "
                f"as of {self.today:%d %B %Y}.\n\n"
                f"{search(self.amount['MERGED'], 'MERGED')} merged · "
                f"{search(self.amount['OPEN'], 'OPEN')} open · "
                f"{search(self.amount['CLOSED'], 'CLOSED')} closed without merge"
            )
        if zh:
            label = f"查看全部 {self.total} 个公开 PR"
            stamp = f"更新于 {self.today.year} 年 {self.today.month} 月 {self.today.day} 日"
        else:
            label = f"All {counted(self.total, 'public pull request')}"
            stamp = f"Updated {self.today:%d %b %Y}"
        return f"[{label}](./OPEN_SOURCE_RESUME.md) · <sub>{stamp}</sub>"

    def table(self, names, state, zh, archive):
        headers = "仓库 | 改动和 PR" if zh else "Repository | Changes and PRs"
        lines = [f"| {headers} |", "| --- | --- |"]
        for repo in names:
            label = repo if archive else repo.split("/")[1]
            stars, forks = self.repos[repo]
            stats = f"{stars:,} {'star' if stars == 1 else 'stars'}"
            if archive:
                stats += f" · {forks:,} {'fork' if forks == 1 else 'forks'}"
            details = "<br>".join(f"[#{p.number}]({p.url}) {p.caption(zh)}" for p in self.groups[state][repo])
            lines.append(f"| [{label}](https://github.com/{repo})<br><sub>{stats}</sub> | {details} |")
        return "\n".join(lines)

    def inventory(self, zh, archive):
        sections = []
        for state in STATES if archive else STATES[:2]:
            group = self.groups[state]
            names = [repo for repo in group if archive or upstream(repo)]
            if not names:
                continue
            # Keep the most active projects first, independent of their star counts.
            names.sort(key=lambda repo, g=group: (-len(g[repo]), repo.casefold()))
            count = sum(len(group[repo]) for repo in names)
            label = {"MERGED": "merged", "OPEN": "open", "CLOSED": "closed without merge"}[state]
            title = f"{count} {label} across {counted(len(names), 'repository', 'repositories')}"
            if zh:
                label = "已合并" if state == "MERGED" else "仍开放"
                title = f"{label} · {count} 个 PR，涉及 {len(names)} 个仓库"
            table = self.table(names, state, zh, archive)
            if archive:
                sections.append(f"## {title}\n\n{table}")
            else:
                sections.append(f"<details>\n<summary>{title}</summary>\n\n{table}\n\n</details>")
        return "\n\n".join(sections)

    def sections(self, filename):
        zh = filename == "README.zh-CN.md"
        archive = filename == "OPEN_SOURCE_RESUME.md"
        parts = {"summary": self.summary(zh, archive), "inventory": self.inventory(zh, archive)}
        if archive:
            parts["stardive"] = self.stardive()
            parts["stars"] = (
                "Star and fork counts belong to the repositories listed above. "
                f"The {len(self.merged)} upstream repositories that merged my PRs have "
                f"{self.stars:,} stars in total, counting each repository once."
            )
        else:
            parts["project"] = self.project(zh)
        return parts


def render(source, sections):
    """Require exactly one pair of standalone markers for every generated block."""
    for key, value in sections.items():
        start, end = f"<!-- profile:{key} -->", f"<!-- /profile:{key} -->"
        if source.count(start) != 1 or source.count(end) != 1:
            raise ValueError(f"Missing or duplicated markers for {key}")
        before, _, rest = source.partition(start)
        old, closing, after = rest.partition(end)
        if not closing or "<!-- profile:" in old or "<!-- /profile:" in old:
            raise ValueError(f"Overlapping or reversed markers for {key}")
        source = f"{before}{start}\n\n{value}\n\n{end}{after}"
    return source


def update(profile, root=ROOT):
    documents = {}
    for filename in FILES:
        path = root / filename
        source = path.read_text(encoding="utf-8")
        result = render(source, profile.sections(filename))
        if source != result:
            documents[path] = result
    # Validate all files before writing any of them. Publication is a single Git commit.
    for path, result in documents.items():
        path.write_text(result, encoding="utf-8", newline="\n")
    return len(documents)


def main():
    pulls, repos = collect(fetch_page)
    today = datetime.now(timezone(timedelta(hours=8))).date()
    profile = Profile(pulls, repos, today, position=contributor_position())
    changed = update(profile)
    print(
        f"{profile.total} public PRs, {profile.amount}, {len(profile.merged)} merged-into repos, "
        f"{profile.stars:,} stars. Updated {changed} documents."
    )


if __name__ == "__main__":
    main()
