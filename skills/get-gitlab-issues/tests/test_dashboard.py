import runpy
import unittest
from pathlib import Path

cli = runpy.run_path(str(Path(__file__).resolve().parents[1] / "bin/get-gitlab-issues"))


class DashboardTest(unittest.TestCase):
    def parse(self, body):
        item = {"title": "Dependency Dashboard", "description": body}
        return cli["classify_item"]("issue", item, "renovate")[1]

    def test_sections_and_controls(self):
        data = self.parse("""
## Pending Approval
 - [ ] <!-- approve-branch=renovate/node-26.x -->Update node
 - [ ] <!-- approve-all-pending-prs -->Create all
## Rate-Limited
 - [ ] <!-- unlimit-branch=renovate/@scope/pkg -->Update @scope/pkg
 - [ ] <!-- unlimit-all -->Create all
## MR Edited (Blocked)
 - [x] <!-- rebase-branch=renovate/sentry-nextjs -->Update sentry
## Pending Status Checks
 - [ ] <!-- unpend-branch=renovate/pnpm-10.x -->Update pnpm
## Open
 - [ ] <!-- rebase-branch=renovate/other -->[Other](!2)
## Detected Dependencies
 - [ ] <!-- approve-branch=renovate/ignore -->Ignore
""".replace("\n", "\r\n"))
        self.assertEqual([x["branch"] for x in data["pending_approval"]], ["renovate/node-26.x"])
        self.assertEqual([x["branch"] for x in data["rate_limited"]], ["renovate/@scope/pkg"])
        self.assertEqual(data["blocked"], [
            {"branch": "renovate/sentry-nextjs", "title": "Update sentry", "checked": True}
        ])
        self.assertEqual(data["pending_status_checks"][0]["title"], "Update pnpm")
        self.assertFalse(data["pending_status_checks"][0]["checked"])

    def test_tables_and_existing_problems(self):
        data = self.parse("""
## Repository Problems
* Example problem
## Abandoned Dependencies
<details>
| Datasource | Package | Last Updated |
|-----|-----|-----|
| npm | [gifenc](https://example.org) | `2021-03-07` |
| npm | `@scope/other` | `2021-03-07` |
</details>
## Deprecations / Replacements
| Datasource | Package | Replacement MR? |
|------|------|------|
| npm | [framer-motion](https://example.org) | ![Available](https://example.org/badge) |
## Detected Dependencies
| npm | ignored | v1 |
""")
        self.assertEqual(data["abandoned_dependencies"], ["gifenc", "@scope/other"])
        self.assertEqual(data["deprecated_dependencies"], ["framer-motion"])
        self.assertEqual(data["dashboard_problems"], ["Example problem"])

    def test_empty_and_non_dashboard(self):
        data = self.parse("")
        self.assertEqual(data["blocked"], [])
        self.assertEqual(data["pending_status_checks"], [])
        self.assertTrue(all(v == [] for v in data.values()))
        self.assertEqual(cli["classify_item"]("issue", {"title": "Ordinary"}, "human"), ("issue", {}))


if __name__ == "__main__":
    unittest.main()
