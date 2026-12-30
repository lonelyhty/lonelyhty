"""Offline regression tests. Run with python3 -m unittest discover -s .github/scripts."""

import tempfile
import unittest
from datetime import date
from pathlib import Path

from update_profile import FILES, ROOT, STARDIVE, Profile, collect, render, update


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
    def test_stardive_milestone_survives_later_refreshes(self):
        first = node(STARDIVE, 813, "MERGED", 900)
        current = profile(first)
        more = [first, node(STARDIVE, 999, "MERGED", 1200)]
        later = Profile(*collect(lambda _: page(more)), date(2028, 1, 1))
        for name, milestone, count in (
            ("README.md", "Became a top 10 contributor in December 2026", "2 merged PRs"),
            ("README.zh-CN.md", "2026 年 12 月进入贡献者前十", "2 个 PR 已合并"),
        ):
            text = render((ROOT / name).read_text(encoding="utf-8"), current.sections(name))
            self.assertEqual(text.count(milestone), 1)
            text = render(text, later.sections(name))
            self.assertEqual(text.count(milestone), 1)
            self.assertIn(count, text)
            self.assertIn("1,200 stars", text)
            self.assertNotIn("/contributors?per_page=", text)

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
