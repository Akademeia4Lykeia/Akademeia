# Coordinate internal research work

Use the story to explain intended outcome and beneficiaries, context and sources,
established results, missing contributions, responsibilities and dependencies,
evaluation, and the next useful step. Keep the full argument in its scientific or
technical document. Contributions have one parent story; other stories may link
to them. A pull request does not infer a research phase or acceptance.

## Installation state and qualification

The public development home is Akademeia4Lykeia/Akademeia, repository ID
1476187320. Organization [Project 1](https://github.com/orgs/Akademeia4Lykeia/projects/1)
remains private. On November 29, 2026, the owner merged
[PR #3](https://github.com/Akademeia4Lykeia/Akademeia/pull/3) at 20:51:13 UTC,
producing main commit `7cc1a4add77d630586b7ebd8564bb3cd0b859f4a`.
Its workflow, reconciler, and tests match reviewed head
`78ffe0c1a074b477c932d5cc36dc729ea9b36b0e`. The earlier receiving review
reproduced the prior fourth-write failure and replicated all 23 focused tests.
Those local results are reused; they do not qualify live synchronization.

The November 29 API readback confirms these existing objects:

- Organization Research status: `50601119`, single-select, Restricted
  (REST reports `organization_members_only`), with all seven adopted options,
  descriptions, and colors. Its Project binding is
  `PVTSSF_lADOFZsTT84Btpf_zhr3kIk`, with `isIssueField=true`.
- Research story type: `954567025`, applied to
  [story #1](https://github.com/Akademeia4Lykeia/Akademeia/issues/1).
  [Contribution #2](https://github.com/Akademeia4Lykeia/Akademeia/issues/2)
  retains that single parent; both are Project members.
- Native issue statuses and system Status contain the six mapped options.
  Both real issues are open in native Backlog, with no authoritative Research
  status, Priority, Effort, dates, or assignees set. Backlog does not establish
  a research phase. The responsible person must determine the missing values.
- View 1 displays the organization Research status alongside the preserved
  historical `Project Research status`. Its Effort column remains Project-local.
  Kanban still needs the authoritative field, seven groups, and required
  Priority/Effort presentation. Historical values remain recoverable.
- The saved Roadmap repository filter is confirmed by API. The maintainer's
  earlier November 29 UI readback confirmed Start date (`50572512`) and Target
  date (`50572513`) as saved axes after reload, showing only issues #1 and #2.
  That axis qualification is attributed evidence, not a new UI observation.

Priority (`50572511`) still has Urgent/High/Medium/Low; organization Effort
(`50572514`) still has High/Medium/Low. The bounded consumer inventory found one
organization repository and one Project, with no assigned values of these
catalogs on the real issue pair or other observed bindings. Updating Priority
was rejected with an explicit `admin:org` requirement; readback confirms both
catalogs unchanged. The current credential can read these catalogs, but cannot
complete the organization update. No authentication change is part of setup.

The workflow is already reported active after merge. Both nonsecret Actions
binding variables are absent, so configured writes are prevented. Repository
Actions are enabled; actual runner-token access has not been qualified.
The configuration gate is incomplete, so activation changes, fixture creation,
and the live matrix were not started in this attempt. Native Sync is not
exposed by the available API; its last attributed UI observation was Off.
No authenticated browser was available for a fresh setting or interface check.

| Capability | Observed qualification |
| --- | --- |
| Authoritative field, story type, parent, membership, native catalogs | Configured and read back through API. |
| Table/board and Priority/Effort setup | Partial; organization catalog update and UI work remain. |
| Ordinary field events and actual payload parser paths | Not live-qualified. No event latency measured. |
| Issue/Project divergence correction and reopening | Not live-qualified. |
| Manual recovery and scheduled correction | Not live-qualified; configured schedule is not recovery evidence. |
| Restricted-field access by the workflow token | Not tested; maintainer credential access is separate. |

The historical TOP issues remain open and in the Project until the replacement
is usable and live-qualified. Their retirement, subsequent Roadmap recheck,
receiving review, and owner acceptance remain separate boundaries. Neither the
merge nor this documentation completes contribution #2.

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

1. Reuse the existing Research story type and organization Research status Issue
   Field identified above. Before activation, read back their identities, the
   seven option IDs, colors, and descriptions. The historical Project-local
   field is a different object.
   Preserve its current values before hiding/replacing its visible column.
2. Preserve compatible catalogs. Use Priority: Fundamental, Nice-to-have,
   Explorative; Effort: Demanding, Standard, Effortless. The observed organization
   defaults use different options. Check all consumers before changing a shared
   catalog; do not create duplicate fields to avoid that check. Leave values,
   assignees, and dates unset until responsible people determine them.
3. Show the organization Issue Field in the table and Kanban, group the board by
   its seven options, and retain Auto-add sub-issues. The existing pair's child
   auto-add is already qualified; reuse that evidence. Preserve other items and
   views. Hide the historical research column only after verifying the new
   binding; keep its container and values recoverable.
4. Reuse the saved Roadmap of the same issues, using Start date for planned
   beginning and Target date for expected completion. Preserve an external deadline's source
   and consequence separately. Contributors update forecasts; the coordinator
   reconciles dependencies and significant changes. Do not infer dates from
   Effort, or change Research status automatically from dates.
5. Recheck system Status: Backlog, Todo, In progress, In review, Done,
   Not planned. Enable Sync with issue status only after checking issue and
   Project values. It is bidirectional: a Project change can alter issue state.
   The reconciler restores the research projection without reversing authority.
   An aligned issue with empty Project Status may need one explicit item
   initialization, recorded separately from later propagation evidence.
6. After the configuration gate is satisfied, verify trusted main against the
   integrated implementation. Set nonsecret repository Actions variables
   RESEARCH_STATUS_REPOSITORY_ID to 1476187320 and RESEARCH_STATUS_FIELD_ID to
   50601119 only if that organization binding is still confirmed. A Project
   field ID is invalid. Preserve all other variables.
   Use the built-in GITHUB_TOKEN with issues: write and contents: read. The
   integrated logic needs no personal token, new secret/app, external receiver,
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

## Remaining maintainer interface work

Complete these checks with existing authorized organization access. Save each
change, reload the same object, and retain the before/after readback.

1. In organization settings, update existing Priority `50572511` from
   Urgent/High/Medium/Low to Fundamental/Nice-to-have/Explorative, and existing
   Effort `50572514` from High/Medium/Low to Demanding/Standard/Effortless.
   Refresh the bounded consumer/value inventory first; stop if another consumer
   or assigned value would be reinterpreted. Preserve the field IDs and visibility.
2. In Project 1 View 1, expose the authoritative organization field, required
   Priority and organization Effort, parent/references, and relevant dates.
   Distinguish the historical Project-local Effort field. In Kanban, replace
   the historical research grouping with the same organization Research status
   and verify all seven options. Keep the old field containers and values.
   Reload both saved views; API presence alone does not prove the UI entry points.
3. After those prerequisites pass, open Project 1 → Workflows → Statuses →
   Sync with issue status. The last UI evidence was Off; read the current value,
   turn it On, and reload to confirm. Turning it on does not initialize existing
   items. Preserve Auto-add sub-issues and the other disabled workflows.
4. Obtain the responsible person's actual missing phase/classifications for
   real work. If a real issue is aligned but its Project Status is empty,
   initialize only its matching derived value and record that separately.
5. Perform the single-fixture matrix above under the bounded activation mandate.
   Capture both interface edits, real event payloads, three separate surfaces,
   and discriminating manual/scheduled recovery. An already aligned run is a
   no-op. Do not change parser, frequency, credentials, or architecture to pass.
6. Only after the replacement is qualified, retire the two historical TOP items
   administratively with reciprocal links. Reload the existing Roadmap and
   confirm its repository filter, expected items, and saved Start/Target axes.
   Leave undetermined dates unset.

## Reconciliation and recovery

The workflow invokes tools/reconcile_research_status.py from trusted main for
all three entries. Issue text is never executed. Native IDs/categories come from
the live repository planning catalog; PATCH sends the documented status name
after validating its ID. Category or state_reason alone is insufficient:
In progress and In review share a category. REST API version is 2026-03-10.

Executions share one concurrency group without canceling running work. GitHub
may coalesce pending runs. Each reconciliation rereads current authority before
writing and reads back afterward; payload ordering does not select the value.
At most four writes are allowed per reconciliation. A final read of the issue
and authoritative field follows the fourth allowed write, applying the same
validity and alignment checks without permitting a fifth write. Failure remains
visible if convergence is not reached; later guard recovery needs observation.
A human edit and native write are not an atomic transaction, so short divergence is possible. An ambiguous transport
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
