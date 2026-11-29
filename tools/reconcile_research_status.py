"""Project-scoped reconciliation from authoritative Issue Field to native status."""
import json
import os
import sys
import urllib.request
from pathlib import Path

REPOSITORY = "Akademeia4Lykeia/Akademeia"
REPOSITORY_ID = 1476187320
API_ROOT = "https://api.github.com"
MAPPING = {
    "triage": ("Backlog", "backlog", "open", None),
    "ready": ("Todo", "planned", "open", None),
    "ongoing": ("In progress", "started", "open", None),
    "waiting": ("In progress", "started", "open", None),
    "auditable": ("In review", "started", "open", None),
    "integrated": ("Done", "completed", "closed", "completed"),
    "dropped": ("Not planned", "not_planned", "closed", "not_planned"),
}


def emit(condition, **details):
    print(json.dumps({"condition": condition, **details}, sort_keys=True))


def positive_id(value):
    return type(value) is int and value > 0


def configuration(env):
    if env.get("GITHUB_REPOSITORY") != REPOSITORY:
        raise ValueError("repository binding missing or different")
    if env.get("RESEARCH_STATUS_REPOSITORY_ID") != str(REPOSITORY_ID):
        raise ValueError("repository ID binding missing or different")
    field_id = env.get("RESEARCH_STATUS_FIELD_ID", "")
    if not field_id.isascii() or not field_id.isdecimal() or int(field_id) <= 0:
        raise ValueError("positive verified issue field ID required")
    return int(field_id)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("API redirect requires fresh target verification")


class GitHub:
    def __init__(self, token):
        if not token:
            raise ValueError("GITHUB_TOKEN required")
        self.token = token

    def request(self, method, path, body=None):
        if not path.startswith(f"/repos/{REPOSITORY}"):
            raise ValueError("API path outside bound repository")
        headers = {"Accept": "application/vnd.github+json",
                   "Authorization": f"Bearer {self.token}",
                   "X-GitHub-Api-Version": "2026-03-10"}
        data = None if body is None else json.dumps(body).encode()
        if data is not None:
            headers["Content-Type"] = "application/json"
        request = urllib.request.Request(API_ROOT + path, data=data,
                                         headers=headers, method=method)
        # No blind write retry after an ambiguous transport outcome.
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
            return json.load(response)

    def pages(self, path):
        page = 1
        while True:
            separator = "&" if "?" in path else "?"
            values = self.request("GET", f"{path}{separator}per_page=100&page={page}")
            if not isinstance(values, list):
                raise ValueError("expected paginated array")
            yield from values
            if len(values) < 100:
                return
            page += 1

    def issue(self, number):
        return self.request("GET", f"/repos/{REPOSITORY}/issues/{number}")

    def fields(self, number):
        return list(self.pages(f"/repos/{REPOSITORY}/issues/{number}/issue-field-values"))

    def set_status(self, number, name):
        return self.request("PATCH", f"/repos/{REPOSITORY}/issues/{number}", {"status": name})


def research_value(values, field_id):
    matches = [v for v in values if v.get("issue_field_id") == field_id]
    if not matches:
        return None
    if len(matches) != 1:
        return "invalid"
    field = matches[0]
    option = field.get("single_select_option") or {}
    if (field.get("issue_field_name") != "Research status"
            or field.get("data_type") != "single_select"
            or not positive_id(option.get("id"))
            or field.get("value") != option["id"]):
        return "invalid"
    return option.get("name", "invalid")


def eligible_issue(issue, number):
    return (positive_id(number) and issue.get("number") == number
            and positive_id(issue.get("id")) and "pull_request" not in issue
            and issue.get("repository_url") == f"{API_ROOT}/repos/{REPOSITORY}")


def status_catalog(rows):
    by_name = {}
    for name, category, _, _ in MAPPING.values():
        matches = [v for v in rows if v.get("name") == name]
        if len(matches) != 1 or not positive_id(matches[0].get("id")):
            raise ValueError(f"native status missing or ambiguous: {name}")
        if matches[0].get("category") != category:
            raise ValueError(f"unexpected native status category: {name}")
        by_name[name] = matches[0]["id"]
    if len(set(by_name.values())) != len(by_name):
        raise ValueError("native status IDs must be distinct")
    return by_name


def aligned(issue, target, catalog):
    name, category, state, reason = target
    native = issue.get("status") or {}
    # GitHub retains this reason after reopening and later open-status edits.
    reason_matches = (issue.get("state_reason") in (None, "reopened")
                      if state == "open" else issue.get("state_reason") == reason)
    return (native.get("id") == catalog[name] and native.get("category") == category
            and issue.get("state") == state and reason_matches)


def reconcile(api, number, field_id, catalog, pertinent=False):
    wrote = False
    for attempt in range(5):
        issue = api.issue(number)
        if not eligible_issue(issue, number):
            if pertinent:
                emit("excluded_issue", number=number)
            return
        value = research_value(api.fields(number), field_id)
        if value not in MAPPING:
            if pertinent or wrote:
                emit("missing_or_unrecognized_field", number=number, value=value)
            return
        if aligned(issue, MAPPING[value], catalog):
            if pertinent or wrote:
                emit("aligned", number=number, research_status=value, wrote=wrote)
            return
        # Read back the last allowed write without permitting a fifth mutation.
        if attempt == 4:
            break
        # Reread both resources immediately before mutating native status.
        current_issue = api.issue(number)
        current_value = research_value(api.fields(number), field_id)
        if not eligible_issue(current_issue, number):
            raise ValueError("issue identity changed")
        if current_value != value or aligned(current_issue, MAPPING[value], catalog):
            continue
        api.set_status(number, MAPPING[value][0])
        wrote = True
        emit("status_written", number=number, research_status=value,
             native_status_id=catalog[MAPPING[value][0]])
    raise RuntimeError(f"issue {number}: concurrent changes/readback did not converge")


def event_number(event_name, payload, field_id):
    if event_name in ("schedule", "workflow_dispatch"):
        return None
    if event_name != "issues":
        return False
    repository = payload.get("repository") or {}
    if repository.get("id") != REPOSITORY_ID or repository.get("full_name") != REPOSITORY:
        return False
    issue = payload.get("issue") or {}
    number = issue.get("number")
    if not positive_id(number) or "pull_request" in issue:
        return False
    action = payload.get("action")
    if action in ("field_added", "field_removed"):
        # Preview shapes need installation qualification; unknown shapes do not write.
        field = payload.get("issue_field") or payload.get("field") or {}
        if field.get("id") != field_id:
            emit("ignored_other_or_unexposed_field", number=number)
            return False
    elif action != "status_changed":
        return False
    return number


def run(api, env, payload):
    field_id = configuration(env)
    number = event_number(env.get("GITHUB_EVENT_NAME"), payload, field_id)
    if number is False:
        emit("ignored_event")
        return
    repository = api.request("GET", f"/repos/{REPOSITORY}")
    if repository.get("id") != REPOSITORY_ID or repository.get("full_name") != REPOSITORY:
        raise ValueError("live repository identity mismatch")
    catalog = status_catalog(api.request("GET", f"/repos/{REPOSITORY}/planning-statuses"))
    if number is not None:
        reconcile(api, number, field_id, catalog, pertinent=True)
        return
    for issue in api.pages(f"/repos/{REPOSITORY}/issues?state=all"):
        if eligible_issue(issue, issue.get("number")):
            reconcile(api, issue["number"], field_id, catalog)


def main():
    try:
        env = os.environ
        configuration(env)
        payload = json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        run(GitHub(env.get("GITHUB_TOKEN")), env, payload)
        return 0
    except (ValueError, RuntimeError, OSError) as error:
        emit("reconciliation_failed", error_type=type(error).__name__)
        return 1


if __name__ == "__main__":
    sys.exit(main())
