# Coordinate internal research work

Use the story to explain intended outcome and beneficiaries, context and sources,
established results, missing contributions, responsibilities and dependencies,
evaluation, and the next useful step. Keep the full argument in its scientific or
technical document. Contributions have one parent story; other stories may link
to them. A pull request does not infer a research phase or acceptance.

## Installation state and qualification

The public development home is Akademeia4Lykeia/Akademeia, repository ID
1476187320. Its internal organization Project 1 remains private. Repository,
native status catalog, and access were read back during preparation.
The candidate is covered by local fixtures. Event propagation, native Project
sync, manual recovery, and schedule recovery have not been verified live.
The organization Research status Issue Field and Research story type could not
be created: the current credential lacks the admin:org scope required by GitHub.
Existing Project-local values and historical issues remain preserved.

The [new story](https://github.com/Akademeia4Lykeia/Akademeia/issues/1) and
[contribution](https://github.com/Akademeia4Lykeia/Akademeia/issues/2) are linked
with one parent. Both are Project members; the child appeared automatically.
System Status now has the six corresponding native options. A Roadmap view and
bindings to the existing organization Start date and Target date fields have
been created and read back. Roadmap start/target selection is not exposed by the
available API and remains a maintainer UI check. No dates were assigned.
The table and Kanban still use the preserved Project-local research field.
Priority/Effort organization defaults are incompatible and unchanged; adapting
them and replacing the visible research field remain pending.

A maintainer must complete the organization setup and review/merge this candidate
before activation. No field ID is invented. Missing Actions binding variables
prevent writes. A local test, enabled workflow, merge, or already aligned item
does not demonstrate live propagation. The preview field-event payload shapes
accepted by the parser still require installation readback; an unrecognized
shape is ignored and logged, leaving guard/manual recovery available.

## Authoritative research state

Research status is one organization Issue Field, single-select, with these
seven options. Native issue status and Project system Status are derived.

| Research status | Meaning and limit | Native status |
| --- | --- | --- |
| triage | Clarify relevance, outcome, responsibility, or next step. | Backlog |
| ready | Next contribution defined and practicable; grants no execution authority. | Todo |
| ongoing | Work actually advancing. | In progress |
| waiting | An identified unmet condition blocks progress; name its resolver. | In progress |
| auditable | Result and evidence available for the required review. | In review |
| integrated | Result evaluated and acquired with applicable acceptance and integration. | Done |
| dropped | Competent decision ends pursuit; preserve reasons and valid partial results. | Not planned |

Keep the full approved descriptions, green for the first five options, purple
for integrated, and gray for dropped. Waiting and ongoing retain their distinction
in the authoritative value, despite sharing a native badge. Integrated closes
as completed; dropped closes as not planned. A nonterminal value reopens through
the native status API. A negative scientific result alone does not mean dropped.

Only this repository's issues with a recognized value of the exact configured
field enter reconciliation. No number allowlist or label is needed. PRs, drafts,
other repositories, and missing/unrecognized field values are excluded.
Pertinent events record absent/invalid values without assigning a phase or
changing closure. Ordinary scans do not emit individual notices for every
out-of-scope issue.

## Complete the maintainer setup

1. Create or reuse the organization Research story type and Research status Issue
   Field. Read back its numeric ID, single-select type, seven option IDs, colors,
   and descriptions. The historical Project-local field is a different object.
   Preserve its current values before hiding/replacing its visible column.
2. Preserve compatible catalogs. Use Priority: Fundamental, Nice-to-have,
   Explorative; Effort: Demanding, Standard, Effortless. The observed organization
   defaults use different options. Check all consumers before changing a shared
   catalog; do not create duplicate fields to avoid that check. Leave values,
   assignees, and dates unset until responsible people determine them.
3. Show the organization Issue Field in the table and Kanban, group the board by
   its seven options, and retain Auto-add sub-issues. Verify a child's automatic
   appearance before any manual addition. Preserve other items and views.
4. Add a Roadmap of the same issues, using Start date for planned beginning and
   Target date for expected completion. Preserve an external deadline's source
   and consequence separately. Contributors update forecasts; the coordinator
   reconciles dependencies and significant changes. Do not infer dates from
   Effort, or change Research status automatically from dates.
5. Prepare system Status options Backlog, Todo, In progress, In review, Done,
   Not planned. Enable Sync with issue status only after checking issue and
   Project values. It is bidirectional: a Project change can alter issue state.
   The reconciler restores the research projection without reversing authority.
   An aligned issue with empty Project Status may need one explicit item
   initialization, recorded separately from later propagation evidence.
6. Review and merge the candidate onto main. Set repository Actions variables
   RESEARCH_STATUS_REPOSITORY_ID to 1476187320 and RESEARCH_STATUS_FIELD_ID to
   the verified numeric organization field ID. A Project field ID is invalid.
   Use the built-in GITHUB_TOKEN with issues: write and contents: read. The
   proposed logic needs no personal token, new secret/app, external receiver,
   runner, or private Project grant.
7. Verify the actual field_added and field_removed payload. The parser accepts
   an exact numeric ID at issue_field.id or field.id; unknown/different IDs
   cause no writes. These shapes have synthetic coverage only. If the preview
   exposes a different shape, qualify a bounded implementation change before
   claiming event support. Manual/scheduled scans read current values directly.
8. Use one declared technical fixture to verify both field entry points, then
   read the authoritative field, issue native status, and Project Status
   separately. Correlate trigger, run ID, trusted revision, and result.
   Induce both issue-side and Project-side divergence only on that fixture;
   check waiting/ongoing, integrated/dropped, reopening, field removal, and
   foreign-object exclusion. Observe manual recovery and schedule recovery as
   separate inputs. Finish the fixture through its research field with a
   technical reason; remove it from active views while preserving its history.

## Reconciliation and recovery

The workflow invokes tools/reconcile_research_status.py from trusted main for
all three entries. Issue text is never executed. Native IDs/categories come from
the live repository planning catalog; PATCH sends the documented status name
after validating its ID. Category or state_reason alone is insufficient:
In progress and In review share a category. REST API version is 2026-03-10.

Executions share one concurrency group without canceling running work. GitHub
may coalesce pending runs. Each reconciliation rereads current authority before
writing and reads back afterward; payload ordering does not select the value.
Four passes bound concurrent changes, with visible failure and later guard
recovery when convergence is not reached. A human edit and native write are not
an atomic transaction, so short divergence is possible. An ambiguous transport
outcome is not retried within that run: inspect the run and native state first.

The guard runs nominally at minutes 7, 22, 37, and 52 each hour. Fifteen minutes
is a safety cadence, not an SLA. Scheduled runs can be delayed or dropped;
public repositories can have schedule disabled after 60 days without activity.
For manual recovery, open Actions → Reconcile research status → Run workflow
on main. Read trigger, logs, authoritative value, native issue state, and Project
Status to distinguish a correction from a no-op.

Events caused by GITHUB_TOKEN generally do not start further workflow runs.
Do not assume a bot update will trigger reconciliation. The scheduled/manual
guard uses the same logic. Human-credential events still need live run evidence.

Disable Reconcile research status in Actions to stop it. Removing either
binding variable also prevents writes and produces a visible failure. Inspect
bidirectional effects before disabling native Project sync. Before reenabling,
verify repository/field IDs, catalog, native states, and trusted main revision;
restore variables, enable, run manual recovery, and read all three surfaces back.

Provider references: [Issue Fields](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-and-managing-issue-fields),
[field values API](https://docs.github.com/en/rest/issues/issue-field-values),
[planning statuses](https://docs.github.com/en/rest/repos/planning-statuses),
[issues API](https://docs.github.com/en/rest/issues/issues),
[native sync](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations),
[Actions events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows),
[token triggers](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow),
and [Roadmap](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout).
Provider documentation and local tests do not establish owner acceptance.
