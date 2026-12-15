import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "bin/get-gitlab-issues"
cli = runpy.run_path(str(SCRIPT))


class QueryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.orca = root / "bin/orca"
        self.client = root / "app.asar.unpacked/out/cli/runtime/client.js"
        self.client.parent.mkdir(parents=True)
        self.glab = []

    def query(self, endpoint="issues", history=False, detail_error=False):
        def run(command):
            if command[0] != "glab":
                return cli["run"](command)
            self.glab.append(command[-1])
            if "--paginate" in command:
                return '[{"iid": 99, "state": "opened"}]'
            if detail_error:
                raise RuntimeError("pipeline unavailable")
            iid = int(command[-1].split("/")[-1])
            return json.dumps({"iid": iid, "state": "opened", "head_pipeline": {"status": "success"}})

        with patch.dict(cli["fetch_items"].__globals__, run=run):
            return cli["fetch_items"](str(self.orca), "abc", "git.test", "g/p", endpoint, history)

    def test_rpc_pages_and_detail_routes(self):
        self.client.write_text("""
exports.RuntimeClient = class {
  async call(method, {repo, page, state, limit, perPage}) {
    const issues = method === 'gitlab.listIssues'
    if (repo !== 'id:abc' || state !== 'opened' || (issues ? limit : perPage) !== 100)
      throw Error('Invalid list query')
    const route = issues ? 'work_items' : 'merge_requests'
    const url = 'https://git.test/g/p/-/' + route + '/' + page
    return {ok: true, result: {items: [{number: page, url}], totalPages: 2}}
  }
}
""")
        for endpoint in ("issues", "merge_requests"):
            self.glab.clear()
            items = self.query(endpoint)
            self.assertEqual([item["iid"] for item in items], [1, 2])
            self.assertEqual(self.glab, [f"projects/g%2Fp/{endpoint}/{n}" for n in (1, 2)])

    def test_failed_second_page_discards_partial_list(self):
        self.client.write_text("""
exports.RuntimeClient = class {
  async call(method, {page}) {
    const item = {number: 1, url: 'https://git.test/g/p/-/issues/1'}
    if (page === 1) return {ok: true, result: {items: [item], totalPages: 2}}
    return {ok: true, result: {items: [], totalPages: 0, error: {message: 'not found'}}}
  }
}
""")
        self.assertEqual([item["iid"] for item in self.query()], [99])
        self.assertEqual(self.glab, ["projects/g%2Fp/issues?state=opened&per_page=100"])

    def test_wrong_project_falls_back(self):
        self.client.write_text("""
exports.RuntimeClient = class {
  async call() {
    const item = {number: 1, url: 'https://git.test/other/p/-/issues/1'}
    return {ok: true, result: {items: [item], totalPages: 1}}
  }
}
""")
        self.assertEqual(self.query()[0]["iid"], 99)

    def test_history_includes_pipeline_for_open_mr(self):
        items = self.query("merge_requests", history=True)
        self.assertIn("state=all", self.glab[0])
        self.assertEqual(items[0]["head_pipeline"]["status"], "success")

    def test_pipeline_error_keeps_open_mr(self):
        items = self.query("merge_requests", detail_error=True)
        self.assertEqual(items[0]["iid"], 99)
        self.assertIn("pipeline unavailable", items[0]["pipeline_error"])
