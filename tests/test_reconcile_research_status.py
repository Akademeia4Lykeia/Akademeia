"""Focused, network-free behavioral fixtures; not live GitHub propagation proof."""
import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "reconcile", Path(__file__).parents[1] / "tools/reconcile_research_status.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
CATALOG_ROWS = [
    {"id": 2, "name": "Backlog", "category": "backlog"},
    {"id": 3, "name": "Todo", "category": "planned"},
    {"id": 4, "name": "In progress", "category": "started"},
    {"id": 8, "name": "In review", "category": "started"},
    {"id": 5, "name": "Done", "category": "completed"},
    {"id": 6, "name": "Not planned", "category": "not_planned"},
]
CATALOG = m.status_catalog(CATALOG_ROWS)
ENV = {"GITHUB_REPOSITORY": m.REPOSITORY,
       "RESEARCH_STATUS_REPOSITORY_ID": str(m.REPOSITORY_ID),
       "RESEARCH_STATUS_FIELD_ID": "100", "GITHUB_EVENT_NAME": "workflow_dispatch"}


def field(value):
    return [{"issue_field_id": 100, "issue_field_name": "Research status",
             "data_type": "single_select", "value": 200,
             "single_select_option": {"id": 200, "name": value}}]


def issue(number=17):
    return {"id": 1234, "number": number,
            "repository_url": m.API_ROOT + "/repos/" + m.REPOSITORY,
            "status": {"id": 2, "category": "backlog"}, "state": "open",
            "state_reason": None}


class Fake:
    def __init__(self, value="ongoing"):
        self.current = issue()
        self.value = value
        self.writes = []
        self.field_reads = 0
        self.change_on_read = {}
        self.listed = [self.current]
        self.requests = []

    def issue(self, number):
        result = copy.deepcopy(self.current)
        result["number"] = number
        return result

    def fields(self, number):
        self.field_reads += 1
        self.value = self.change_on_read.get(self.field_reads, self.value)
        return [] if self.value is None else field(self.value)

    def set_status(self, number, name):
        self.writes.append((number, name))
        native = next(row for row in CATALOG_ROWS if row["name"] == name)
        previous_state = self.current["state"]
        previous_reason = self.current["state_reason"]
        self.current["status"] = copy.deepcopy(native)
        self.current["state"] = "closed" if name in ("Done", "Not planned") else "open"
        if self.current["state"] == "closed":
            self.current["state_reason"] = {"Done": "completed", "Not planned": "not_planned"}[name]
        else:
            self.current["state_reason"] = (
                "reopened" if previous_state == "closed" or previous_reason == "reopened" else None)

    def request(self, method, path, body=None):
        self.requests.append((method, path, body))
        if path.endswith("/planning-statuses"):
            return CATALOG_ROWS
        return {"id": m.REPOSITORY_ID, "full_name": m.REPOSITORY}

    def pages(self, path):
        return iter(copy.deepcopy(self.listed))


class FinalReadbackFake(Fake):
    """Change authority after the first three writes to consume the write budget."""
    def __init__(self, after_final_write=None):
        super().__init__()
        self.trace = []
        self.after_final_write = after_final_write

    def issue(self, number):
        self.trace.append(("issue", number))
        return super().issue(number)

    def fields(self, number):
        self.trace.append(("fields", number))
        return super().fields(number)

    def set_status(self, number, name):
        self.trace.append(("write", name))
        super().set_status(number, name)
        if len(self.writes) < 4:
            self.value = ("auditable", "integrated", "dropped")[len(self.writes) - 1]
        elif self.after_final_write is not None:
            self.after_final_write(self)


class ReconciliationTests(unittest.TestCase):
    def check(self, api, pertinent=True):
        m.reconcile(api, 17, 100, CATALOG, pertinent=pertinent)

    def test_fourth_write_converges_after_reading_issue_and_authority(self):
        from contextlib import redirect_stdout
        import io
        import json
        api = FinalReadbackFake()
        output = io.StringIO()
        with redirect_stdout(output):
            self.check(api)
        self.assertEqual(api.writes, [(17, "In progress"), (17, "In review"),
                                      (17, "Done"), (17, "Not planned")])
        self.assertEqual(api.trace[-3:], [("write", "Not planned"),
                                         ("issue", 17), ("fields", 17)])
        self.assertEqual(api.field_reads, 9)
        self.assertEqual(json.loads(output.getvalue().splitlines()[-1]),
                         {"condition": "aligned", "number": 17,
                          "research_status": "dropped", "wrote": True})

    def test_final_authority_change_still_divergent_does_not_write_fifth_time(self):
        api = FinalReadbackFake(lambda api: setattr(api, "value", "ready"))
        with self.assertRaisesRegex(RuntimeError, "did not converge"):
            self.check(api)
        self.assertEqual(len(api.writes), 4)
        self.assertEqual(api.value, "ready")
        self.assertEqual(api.trace[-2:], [("issue", 17), ("fields", 17)])

    def test_final_read_requires_exact_status_state_and_reason(self):
        changes = ({"status": {"id": 5, "category": "not_planned"}},
                   {"status": {"id": 6, "category": "completed"}},
                   {"state": "open"}, {"state_reason": "completed"})
        for change in changes:
            with self.subTest(change=change):
                api = FinalReadbackFake(lambda api: api.current.update(change))
                with self.assertRaisesRegex(RuntimeError, "did not converge"):
                    self.check(api)
                self.assertEqual(len(api.writes), 4)
                self.assertEqual(api.trace[-2:], [("issue", 17), ("fields", 17)])

    def test_final_read_excludes_ineligible_issue(self):
        from contextlib import redirect_stdout
        import io
        import json
        for change in ({"pull_request": {}}, {"repository_url": "foreign"}, {"id": None}):
            with self.subTest(change=change):
                api = FinalReadbackFake(lambda api: api.current.update(change))
                output = io.StringIO()
                with redirect_stdout(output):
                    self.check(api)
                self.assertEqual(json.loads(output.getvalue().splitlines()[-1]),
                                 {"condition": "excluded_issue", "number": 17})
                self.assertEqual(api.trace[-1], ("issue", 17))
                self.assertEqual(api.field_reads, 8)
                self.assertEqual(len(api.writes), 4)

    def test_final_read_uses_missing_or_unrecognized_authority(self):
        from contextlib import redirect_stdout
        import io
        import json
        for value in (None, "unrecognized"):
            with self.subTest(value=value):
                api = FinalReadbackFake(lambda api: setattr(api, "value", value))
                output = io.StringIO()
                with redirect_stdout(output):
                    self.check(api, pertinent=False)
                self.assertEqual(json.loads(output.getvalue().splitlines()[-1]),
                                 {"condition": "missing_or_unrecognized_field",
                                  "number": 17, "value": value})
                self.assertEqual(api.trace[-2:], [("issue", 17), ("fields", 17)])
                self.assertEqual(len(api.writes), 4)

    def test_final_read_validates_authoritative_field_metadata(self):
        from contextlib import redirect_stdout
        from unittest.mock import patch
        import io
        import json
        api = FinalReadbackFake()
        original_fields = api.fields
        def fields(number):
            values = original_fields(number)
            if api.field_reads == 9:
                values[0]["value"] = 999
            return values
        output = io.StringIO()
        with patch.object(api, "fields", side_effect=fields), redirect_stdout(output):
            self.check(api)
        self.assertEqual(json.loads(output.getvalue().splitlines()[-1]),
                         {"condition": "missing_or_unrecognized_field",
                          "number": 17, "value": "invalid"})
        self.assertEqual(len(api.writes), 4)

    def test_all_mappings_closure_reasons_and_idempotence(self):
        expected = {"triage": ("Backlog", "open", None),
                    "ready": ("Todo", "open", None),
                    "ongoing": ("In progress", "open", None),
                    "waiting": ("In progress", "open", None),
                    "auditable": ("In review", "open", None),
                    "integrated": ("Done", "closed", "completed"),
                    "dropped": ("Not planned", "closed", "not_planned")}
        for value, result in expected.items():
            with self.subTest(value=value):
                api = Fake(value)
                self.check(api)
                self.assertEqual((next(r["name"] for r in CATALOG_ROWS
                                      if r["id"] == api.current["status"]["id"]),
                                  api.current["state"], api.current["state_reason"]), result)
                before = list(api.writes)
                self.check(api)
                self.assertEqual(api.writes, before)
                self.assertEqual(api.value, value)

    def test_reopen_and_change_close_reason(self):
        api = Fake("integrated")
        self.check(api)
        api.value = "dropped"
        self.check(api)
        self.assertEqual(api.current["state_reason"], "not_planned")
        api.value = "waiting"
        self.check(api)
        self.assertEqual((api.current["state"], api.current["state_reason"]), ("open", "reopened"))

    def test_already_reopened_issue_is_an_idempotent_noop(self):
        for value in ("triage", "ready", "ongoing", "waiting", "auditable"):
            with self.subTest(value=value):
                api = Fake(value)
                api.current["status"] = copy.deepcopy(next(
                    row for row in CATALOG_ROWS if row["name"] == m.MAPPING[value][0]))
                api.current["state_reason"] = "reopened"
                self.check(api)
                self.assertEqual(api.writes, [])
                self.assertEqual(api.current["state_reason"], "reopened")

    def test_both_terminal_states_reopen_once_for_every_open_phase(self):
        for terminal in ("integrated", "dropped"):
            for value in ("triage", "ready", "ongoing", "waiting", "auditable"):
                with self.subTest(terminal=terminal, value=value):
                    api = Fake(terminal)
                    self.check(api)
                    api.writes.clear()
                    api.value = value
                    self.check(api)
                    self.assertEqual(api.writes, [(17, m.MAPPING[value][0])])
                    self.assertEqual((api.current["state"], api.current["state_reason"]),
                                     ("open", "reopened"))
                    self.assertEqual(api.value, value)
                    self.check(api)
                    self.assertEqual(api.writes, [(17, m.MAPPING[value][0])])

    def test_reopened_reason_does_not_hide_native_status_divergence(self):
        api = Fake("auditable")
        api.current["status"] = copy.deepcopy(next(
            row for row in CATALOG_ROWS if row["name"] == "In progress"))
        api.current["state_reason"] = "reopened"
        self.check(api)
        self.assertEqual(api.writes, [(17, "In review")])
        self.assertEqual(api.current["state_reason"], "reopened")

    def test_reason_relaxation_excludes_closed_and_unrecognized_reasons(self):
        for value in ("integrated", "dropped"):
            api = Fake(value)
            self.check(api)
            self.assertTrue(m.aligned(api.current, m.MAPPING[value], CATALOG))
            for reason in (None, "reopened", "invalid",
                           "not_planned" if value == "integrated" else "completed"):
                self.assertFalse(m.aligned({**api.current, "state_reason": reason},
                                           m.MAPPING[value], CATALOG))
        api = Fake("ongoing")
        self.check(api)
        for reason in ("completed", "not_planned", "invalid"):
            self.assertFalse(m.aligned({**api.current, "state_reason": reason},
                                       m.MAPPING["ongoing"], CATALOG))

    def test_started_category_does_not_hide_review_divergence(self):
        api = Fake("auditable")
        api.set_status(17, "In progress")
        api.writes.clear()
        self.check(api)
        self.assertEqual(api.writes, [(17, "In review")])

    def test_missing_invalid_and_other_field_do_not_write(self):
        for value in (None, "unrecognized"):
            api = Fake(value)
            self.check(api)
            self.assertEqual(api.writes, [])
        self.assertIsNone(m.research_value([{"issue_field_id": 101}], 100))
        self.assertEqual(m.research_value(field("ready") * 2, 100), "invalid")
        malformed = field("ready")
        malformed[0]["value"] = 201
        self.assertEqual(m.research_value(malformed, 100), "invalid")

    def test_latest_field_before_and_after_write_wins(self):
        api = Fake("integrated")
        api.change_on_read = {2: "waiting", 5: "auditable"}
        self.check(api)
        self.assertEqual(api.writes, [(17, "In progress"), (17, "In review")])
        self.assertEqual(api.value, "auditable")

    def test_field_removed_before_write(self):
        api = Fake("integrated")
        api.change_on_read = {2: None}
        self.check(api)
        self.assertEqual(api.writes, [])

    def test_nonconvergence_fails_visibly(self):
        api = Fake()
        api.set_status = lambda number, name: None
        with self.assertRaises(RuntimeError):
            self.check(api)

    def test_pr_foreign_repo_and_draft_exclusion(self):
        for change in ({"pull_request": {}}, {"repository_url": "https://api.github.com/repos/foreign/repo"},
                       {"id": None}):
            api = Fake("integrated")
            api.current.update(change)
            self.check(api)
            self.assertEqual(api.writes, [])

    def test_absent_bindings_prevent_all_api_access(self):
        for change in ({"RESEARCH_STATUS_FIELD_ID": ""},
                       {"RESEARCH_STATUS_FIELD_ID": "PVTSSF_example"},
                       {"RESEARCH_STATUS_REPOSITORY_ID": "0"},
                       {"GITHUB_REPOSITORY": "other/repo"}):
            api = Fake()
            with self.assertRaises(ValueError):
                m.run(api, {**ENV, **change}, {})
            self.assertEqual(api.requests, [])

    def test_catalog_missing_duplicate_or_wrong_category_fails(self):
        for rows in (CATALOG_ROWS[:-1], CATALOG_ROWS + [CATALOG_ROWS[0]],
                     [{**r, "category": "wrong"} for r in CATALOG_ROWS]):
            with self.assertRaises(ValueError):
                m.status_catalog(rows)

    def test_event_uses_exact_repo_field_and_current_value(self):
        payload = {"action": "field_added", "repository": {"id": m.REPOSITORY_ID,
                   "full_name": m.REPOSITORY}, "issue": {"number": 17},
                   "issue_field": {"id": 100}, "value": "integrated"}
        api = Fake("waiting")
        m.run(api, {**ENV, "GITHUB_EVENT_NAME": "issues"}, payload)
        self.assertEqual(api.writes, [(17, "In progress")])
        for alteration in ({"issue_field": {"id": 101}}, {"issue_field": {}},
                           {"action": "opened"}, {"issue": {"number": 17, "pull_request": {}}},
                           {"repository": {"id": 0, "full_name": m.REPOSITORY}}):
            api = Fake("integrated")
            m.run(api, {**ENV, "GITHUB_EVENT_NAME": "issues"}, {**payload, **alteration})
            self.assertEqual(api.requests, [])
            self.assertEqual(api.writes, [])

    def test_status_event_ignores_stale_native_payload(self):
        api = Fake("waiting")
        payload = {"action": "status_changed", "repository": {"id": m.REPOSITORY_ID,
                   "full_name": m.REPOSITORY}, "issue": {"number": 17,
                   "status": {"id": 5}}}
        m.run(api, {**ENV, "GITHUB_EVENT_NAME": "issues"}, payload)
        self.assertEqual(api.writes, [(17, "In progress")])
        self.assertEqual(api.value, "waiting")

    def test_manual_and_schedule_share_logic_and_exclude_prs(self):
        for entry in ("schedule", "workflow_dispatch"):
            api = Fake("integrated")
            api.listed += [{**issue(18), "pull_request": {}},
                           {**issue(19), "repository_url": "foreign"}]
            m.run(api, {**ENV, "GITHUB_EVENT_NAME": entry}, {})
            self.assertEqual(api.writes, [(17, "Done")])

    def test_routine_scan_is_quiet_for_absent_fields(self):
        from contextlib import redirect_stdout
        import io
        api = Fake(None)
        output = io.StringIO()
        with redirect_stdout(output):
            m.run(api, ENV, {})
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(api.writes, [])

    def test_removed_field_event_does_not_close_or_reopen(self):
        api = Fake(None)
        payload = {"action": "field_removed", "repository": {"id": m.REPOSITORY_ID,
                   "full_name": m.REPOSITORY}, "issue": {"number": 17},
                   "field": {"id": 100}}
        m.run(api, {**ENV, "GITHUB_EVENT_NAME": "issues"}, payload)
        self.assertEqual(api.writes, [])

    def test_wire_write_uses_native_status_only_and_refuses_redirect(self):
        from unittest.mock import patch, MagicMock
        response = MagicMock()
        response.__enter__.return_value.read.return_value = b"{}"
        opener = MagicMock()
        opener.open.return_value = response
        with patch.object(m.urllib.request, "build_opener", return_value=opener):
            m.GitHub("test-token").set_status(17, "In review")
        request = opener.open.call_args.args[0]
        self.assertEqual(request.method, "PATCH")
        self.assertEqual(request.full_url, m.API_ROOT + "/repos/" + m.REPOSITORY + "/issues/17")
        self.assertEqual(m.json.loads(request.data), {"status": "In review"})
        with self.assertRaises(ValueError):
            m.NoRedirect().redirect_request(None, None, 301, "Moved", {}, "https://example.org")

    def test_pagination_keeps_closed_issues_and_all_pages(self):
        api = m.GitHub("test-token")
        paths = []
        def request(method, path, body=None):
            paths.append(path)
            return [issue(i + 1) for i in range(100)] if path.endswith("&page=1") else [issue(101)]
        api.request = request
        self.assertEqual(len(list(api.pages(f"/repos/{m.REPOSITORY}/issues?state=all"))), 101)
        self.assertTrue(all("state=all" in path for path in paths))


if __name__ == "__main__":
    unittest.main()
