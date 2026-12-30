"""Offline regression tests. Run with python3 -m unittest discover -s .github/scripts."""

import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

from update_profile import (
    FILES,
    ROOT,
    STARDIVE,
    Profile,
    collect,
    contributor_position,
    render,
    update,
)


def node(repo, number, state, stars=9, visibility="PUBLIC", title="Fix a race"):
    return {
        "id": f"{repo}#{number}",
        "url": f"https://github.com/{repo}/pull/{number}",
        "number": number,
        "state": state,
        "title": title,
        "repository": {
            "nameWithOwner": repo,
            "visibility": visibility,
            "stargazerCount": stars,
            "forkCount": 3,
        },
    }


def page(nodes, total=None, after=None):
    return {
        "data": {
            "user": {
                "pullRequests": {
                    "nodes": nodes,
                    "totalCount": len(nodes) if total is None else total,
                    "pageInfo": {"hasNextPage": after is not None, "endCursor": after},
                }
            }
        }
    }


def profile(*nodes):
    return Profile(*collect(lambda _: page(nodes)), date(2026, 12, 27))


class ProfileTests(unittest.TestCase):
    @patch("update_profile.github_json")
    def test_contributor_note_tracks_github_independently_of_pr_count(self, api):
        rows = [{"login": f"dev{i}", "contributions": 20 - i} for i in range(10)]
        pulls, repos = collect(lambda _: page([node(STARDIVE, 813, "MERGED")]))
        api.return_value = [*rows[:7], {"login": "LonelyHTY", "contributions": 13}, *rows[8:]]
        current = Profile(pulls, repos, date.today(), position=contributor_position())
        api.assert_called_once_with(f"https://api.github.com/repos/{STARDIVE}/contributors?per_page=10")
        en, zh = (current.sections(name)["project"] for name in FILES[:2])
        self.assertEqual(current.position, 8)
        self.assertIn("Top 10 contributor by commit count", en)
        self.assertNotIn("#8", en)
        self.assertIn("1 merged PR", en)
        self.assertIn("贡献者前十", zh)
        self.assertNotIn("第 8", zh)
        self.assertIn("1 个 PR 已合并", zh)
        api.return_value = [*rows[:9], {"login": "lonelyhty", "contributions": 11}]
        self.assertEqual(contributor_position(), 10)
        api.return_value = rows
        following = Profile(pulls, repos, date.today(), position=contributor_position())
        for name in FILES[:2]:
            text = render((ROOT / name).read_text(encoding="utf-8"), current.sections(name))
            self.assertIn("StarDive/contributors?per_page=10", text)
            text = render(text, following.sections(name))
            self.assertNotIn("StarDive/contributors?per_page=10", text)
            self.assertIn("StarDive/pulls?", text)

    @patch("update_profile.github_json")
    def test_omit_ranking_on_missing_or_unusable_contributor_data(self, api):
        mine = {"login": "lonelyhty", "contributions": 1}
        for data in (
            None,
            [],
            [mine],
            [mine] * 10,
            [mine] + [None] * 9,
            [mine] + [{"login": f"dev{i}", "contributions": 10 - i} for i in range(9)],
            {"message": "Unavailable"},
        ):
            with self.subTest(data=data):
                api.return_value = data
                self.assertIsNone(contributor_position())
        api.side_effect = URLError("offline")
        self.assertIsNone(contributor_position())

    def test_public_only_across_pages_and_no_double_counting(self):
        pages = {
            None: page(
                [
                    node("a/one", 1, "MERGED", 100),
                    node("a/one", 2, "OPEN", 100),
                    node("a/private", 3, "MERGED", 1000, "PRIVATE"),
                ],
                7,
                "next",
            ),
            "next": page(
                [
                    node("a/one", 4, "MERGED", 100),
                    node("b/two", 5, "OPEN", 20),
                    node("c/three", 6, "CLOSED", 300),
                    node("a/internal", 7, "OPEN", 1000, "INTERNAL"),
                ],
                7,
            ),
        }
        p = Profile(*collect(pages.__getitem__), date.today())
        self.assertEqual(p.total, 5)
        self.assertEqual(p.amount, {"MERGED": 2, "OPEN": 2, "CLOSED": 1})
        self.assertEqual(p.stars, 100)
        self.assertEqual(p.merged, ["a/one"])
        self.assertEqual(set(p.repos), {"a/one", "b/two", "c/three"})
        self.assertIn("2 merged across 1 repository", p.sections(FILES[0])["inventory"])

    def test_new_merge_moves_notes_and_recalculates_every_section(self):
        main = node("a/first", 1, "MERGED", 500)
        new = node(STARDIVE, 320, "OPEN", 2_350_000)
        old = profile(main, new)
        self.assertIn("1 open across 1 repository", old.sections(FILES[0])["inventory"])
        self.assertIn("0 merged", old.sections(FILES[2])["stardive"])
        new["state"] = "MERGED"
        p = profile(main, new)
        for filename in FILES:
            table = p.sections(filename)["inventory"]
            self.assertEqual(table.count(new["url"]), 1)
            self.assertIn("2,350,000 stars", table)
            self.assertNotIn("open across", table)
            self.assertNotIn("仍开放", table)
        self.assertIn("2 merged across 2 repositories", p.sections(FILES[0])["inventory"])
        self.assertIn("已合并 · 2 个 PR", p.sections(FILES[1])["inventory"])
        self.assertIn("取消单次录音", p.sections(FILES[1])["inventory"])
        self.assertIn("1 merged", p.sections(FILES[2])["stardive"])
        self.assertIn("2,350,500", p.sections(FILES[2])["stars"])

    def test_refresh_stars_and_keep_personal_projects_in_full_archive_only(self):
        new = node("other/new", 1, "MERGED", 1)
        before = profile(new)
        new["repository"]["stargazerCount"] = 4567
        p = profile(new, node("lonelyhty/sample", 2, "MERGED", 9999))
        for name in FILES:
            self.assertIn("1 star", before.sections(name)["inventory"])
            table = p.sections(name)["inventory"]
            self.assertIn("4,567 stars", table)
            self.assertEqual("lonelyhty/sample" in table, name == FILES[2])
        self.assertEqual(p.stars, 4567)

    def test_new_titles_cannot_break_the_table_or_insert_markup(self):
        row = node("a/demo", 42, "OPEN", title="中文 | <img> [x](url)\n@team <!-- /profile:stars -->")
        p = profile(row)
        for filename in FILES:
            table = p.sections(filename)["inventory"]
            self.assertIn("中文", table)
            self.assertIn(row["url"], table)
            for fragment in ("<img>", "[x]", "@team", "<!--", "中文 |"):
                self.assertNotIn(fragment, table)

    def test_reject_partial_inventories_and_stalled_cursors(self):
        item = node("a/demo", 1, "MERGED")
        for bad in [
            page([]),
            page([item], 2),
            page([item, item]),
            page([item], 2, "stuck"),
            {**page([item]), "errors": [{"message": "Denied"}]},
            page([node("a/demo", 2, "OPEN", None)]),
        ]:
            with self.subTest(response=bad), self.assertRaises(ValueError):
                collect(lambda _, response=bad: response)

    def test_real_markers_preserve_manual_content_and_idempotence(self):
        p = profile(node("a/demo", 9, "MERGED"))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for filename in FILES:
                text = (ROOT / filename).read_text(encoding="utf-8")
                (root / filename).write_text("Manual text\n" + text, encoding="utf-8")
            self.assertEqual(update(p, root), 3)
            self.assertEqual(update(p, root), 0)
            for filename in FILES:
                self.assertTrue((root / filename).read_text(encoding="utf-8").startswith("Manual text\n"))
            before = (root / FILES[0]).read_bytes()
            (root / FILES[-1]).write_text("missing markers", encoding="utf-8")
            with self.assertRaises(ValueError):
                update(profile(node("b/new", 7, "OPEN")), root)
            self.assertEqual((root / FILES[0]).read_bytes(), before)
        for invalid in (
            "",
            "<!-- profile:x -->" * 2 + "<!-- /profile:x -->",
            "<!-- /profile:x --><!-- profile:x -->",
        ):
            with self.assertRaises(ValueError):
                render(invalid, {"x": "changed"})
