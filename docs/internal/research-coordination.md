# Coordinate internal research work

Use the story to explain intended outcome and beneficiaries, context and sources,
established results, missing contributions, responsibilities and dependencies,
evaluation, and the next useful step. Keep the full argument in its scientific or
technical document. Contributions have one parent story; other stories may link
to them. A pull request does not infer a research phase or acceptance.

## Installation state and qualification

November 29, 2026 observation: repository `Akademeia4Lykeia/Akademeia`
(`1476187320`) and organization Project 1 remain the installation scope.
PR #3 is integrated at `7cc1a4add77d630586b7ebd8564bb3cd0b859f4a`.
Its original 23 local tests remain qualified; merge alone did not qualify live operation.

The authoritative organization Research status Issue Field is `50601119`.
Priority `50572511` uses Fundamental, Nice-to-have and Explorative.
Effort `50572514` uses Demanding, Standard and Effortless.
Research story type `954567025`, the existing single parent relationship,
and membership of issues #1 and #2 are reused. Real phase and classification
values are chosen by their responsible people, not inferred during setup.

Saved table and Kanban views use the organization Issue Fields. The Kanban
uses all seven Research status groups. Research status, Priority and Effort
are visible on applicable issues after the field-pinning correction confirmed
by the owner. The obsolete Project-local research and effort fields were
deleted by explicit owner direction, including their values. Do not recreate
them or retain parallel local fields. Auto-add sub-issues is preserved.
Sync with issue status is On and was confirmed after reload.

Both nonsecret repository Actions variables are configured and were reread:
`RESEARCH_STATUS_REPOSITORY_ID=1476187320` and
`RESEARCH_STATUS_FIELD_ID=50601119`. No new token, secret, app or permission
was introduced. The existing workflow now receives live events.

Technical fixture #5 demonstrated field-to-native-to-Project propagation for
triage, ready, ongoing, waiting, auditable, integrated and dropped. Ongoing and
waiting preserve their distinct authoritative values while projecting to
In progress. Priority and Effort changes were ignored by the reconciler.
Removing Research status left the existing native state unchanged. A native
Todo edit under auditable was restored to In review. Manual recovery run
46322885302 aligned the real contribution #2 to its owner-selected ongoing.
Issue #1 has no selected research phase and was skipped.

Project Done divergence exposed a convergence defect: run 46322553962 restored
the open In review state, but failed after four writes because GitHub retained
`state_reason=reopened`. PR #6 accepts that reason only for open issues and
keeps completed/not_planned strict for closed ones. Its published head
`bdd9f4e4cbfa3d55d69fa344335b6a3fd0fad48d` passes 27 local tests; the
regression suite fails against the preceding implementation. Andrea merged PR #6 as cd106d6edd2837ab06c3126aa208f55d8cb5a70d.
Post-merge runs 46327958852 and 46328029307 each reopened/restored the fixture
with one write and a successful aligned readback. Run 46328145058 then completed
a manual scan without any status write. Open state_reason=reopened was read
back from the issue. The reopening defect is qualified as corrected live.

The 15-minute guard is configured (cron `7,22,37,52 * * * *`), but no scheduled
run has yet been observed in this qualification. It is not a latency guarantee.
Live field-event acceptance is observed; exact raw payload key spelling was
not retained and is not claimed as captured evidence.

The existing Roadmap uses the Akademeia repository filter and Start date
`50572512` / Target date `50572513`. Its saved axes were qualified by earlier
maintainer UI readback. Recheck the same saved view after historical TOP items
are retired. Leave undetermined dates unset. Fixture #5 was closed through integrated (run 46328293388) and removed from
the Project after its bounded checks; its issue remains identifiable. Historical
retirement, receiving review and owner acceptance remain subsequent.
ST04 and contribution #2 remain open.

### Dated clarification — November 30, 2026 closeout

The preceding November 29 open state is historical. The November 30 closeout records Andrea's acceptance of the internal coordination work. Issues #1 and #2 were integrated and verified as closed and Done. The saved Roadmap filter and selected Start date/Target date axes were reread. The scheduler qualification remains the observed automatic start and scan, without a latency guarantee or a new automation claim. Earlier pending acceptance and retirement instructions describe the prior state. This dated clarification changes no automation or settings.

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
   seven option IDs, colors, and descriptions. The historical Project-local fields were deleted by owner direction. Do not recreate them.
2. Preserve compatible catalogs. Use Priority: Fundamental, Nice-to-have,
   Explorative; Effort: Demanding, Standard, Effortless. The installation already uses these catalogs. Check all consumers before changing a shared
   catalog; do not create duplicate fields to avoid that check. Leave values,
   assignees, and dates unset until responsible people determine them.
3. Show the organization Issue Field in the table and Kanban, group the board by
   its seven options, and retain Auto-add sub-issues. The existing pair's child
   auto-add is already qualified; reuse that evidence. Preserve other items and
   views. Use the organization fields in the canonical views. Do not introduce parallel local fields.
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
   cause no writes. Correlated live field events have been accepted; raw payload bytes were not retained, so exact key spelling is not claimed. If the preview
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

## Native development links and research authority

Use the [pull request template](../../.github/pull_request_template.md) to describe
purpose and contribution, changes, verification, and remaining work. Adapt it to
the full diff: combine or omit sections that do not apply, and keep small changes
brief. The native Development link is a separate operation, described below.


Use the native Development relationship to connect an implementation or
maintenance pull request to the contribution it serves. Body references retain
the explanation and evidence; they do not replace this native relationship.
Several pull requests may contribute to one issue without each one completing
its outcome. Do not add the parent Research story as an automatic closing target.

For the owner-adopted Akademeia repository setup, open Settings → General →
Issues and disable Auto-close issues with merged linked pull requests before
creating the links. This is a repository-wide setting. Its purpose is to keep
research completion and acceptance independent of an implementation merge.
Research status remains authoritative: integrated/dropped determine closure
through the reconciler, with the applicable human decision and reasons.

From the issue's Development selector, select its responsible repository and
existing pertinent pull requests, then confirm the saved selection. Read the
relationship back from the issue and PR sides after reload. On November 29,
contribution #2 was linked to implementation PR #3, reopening correction PR #6,
and documentary PR #4. The repository auto-close setting was read back Off.
The issue stayed open with Research status ongoing and both native and Project
Status In progress.

Linking a ready PR can advance a native issue status even when auto-close is
disabled. The existing status_changed entry must reconcile this derived state
back to the current research projection. Run 46331914496 consumed main
cd106d6edd2837ab06c3126aa208f55d8cb5a70d and recorded one status write on issue #2
followed by aligned with ongoing. This qualifies this linking-induced correction;
it does not qualify an unobserved future merge or the scheduled guard.

The repository setting does not prevent the separate Research status reconciler
from closing an issue after an authorized integrated/dropped decision. This
configuration is adopted for internal Akademeia; reuse by a Lykeion requires its
own selected coordination setup, not an assumption that all repositories have
identical policies. See GitHub's [native PR links](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
and [auto-closing control](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-auto-closing-issues).

## Remaining qualification and owner decisions

The [November 30 closeout](#dated-clarification--november-30-2026-closeout) records acceptance of the internal coordination work and the scheduler qualification limits. The following body preserves the historical November 29 instructions.

1. Reuse the qualified merge and post-merge reopening/idempotence evidence
   above. Do not repeat completed checks without an invalidating change.
2. Observe the configured scheduled recovery when it runs; do not infer a
   latency service level from cron. Manual recovery is already observed.
3. Responsible people select any missing real research phase and actual
   Priority/Effort/date values. Do not invent them to make a view look complete.
4. Once the replacement is live-qualified, retire the historical TOP issues
   administratively with reciprocal links and remove their active Project
   items. Recheck the saved Roadmap. The technical fixture was already removed from active views after its bounded
   qualification; do not recreate it.
5. Integrate this documentary update through PR #4, record the exact observed
   results and limits in the workbook, then request owner acceptance of ST04.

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
