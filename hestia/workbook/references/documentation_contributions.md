# Documentation contributions and their qualifications

Use this reference to recover the originals behind Akademeia's documentation and decide what their review supports. The first contribution was integrated through PR #8. The subsequent research-argument sources received a separate static review and owner acceptance. The manual and its license were integrated through PR #9, and the pull request template through PR #7. The planning addition has its own review boundary.

```mermaid
flowchart TD
 A["Accepted first contribution"] --> M["PR 8 integration"]
 M --> S["Research-argument sources accepted after static review"]
 S --> C["PR 9: manual and license integrated"]
 T["PR 7: pull request template integrated"] --> B["Integrated planning baseline"]
 C --> B
 B --> P["Planning addition: text accepted, visual review open"]
```

## First documentation contribution

Andrea accepted the first contribution at commit `d5cafcfb5731548d61f29d9c33619f1b70613005`. [PR #8](https://github.com/Akademeia4Lykeia/Akademeia/pull/8) integrated it separately at `d95e2e4e739aa79da733488f161aec0d346ba900`. The seven changed historical documents were statically read back at the accepted revision, including 17 relative links, with the documented blank-at-end-of-file exception in architecture. This is dated historical qualification, not a repeated check or evidence for this candidate's new text. The earlier synthetic calibration case qualified preparation, not an executed calibration comparison. Its teaching path is retired in the integrated manual, while the historical commits remain.

```mermaid
flowchart TD
 F["First contribution: seven-document static readback"] --> Q["Preparation qualified within historical scope"]
 Q --> L["No executed calibration comparison or general release"]
```

The arrows limit the historical claim. The current worked cases have their own evidence below.

## Research-argument documentation

The [argument guide](../../../docs/how_to/develop_and_document_a_research_argument.md) shows how to develop a research question, compare explanations, and preserve the reasoning for a later reader. The [decision method](../../../capabilities/governance/decision_method.md) explains how to choose a check by comparing what the alternatives predict. Start from the [manual](../../../docs/index.md) to find a guide or use the [documentation capability](../../../capabilities/research-documentation/README.md) to match an optional template to an example. The [maintenance guide](../../../docs/how_to/maintain_workbook_and_playbook.md) explains when to update a qualification and when to change a procedure route.

The two worked examples let a reader reconstruct a bounded conclusion from its premises. The [simulation note](../../../examples/drell-yan/README.md) interprets saved Coffea outputs. The [domain note](../../../examples/minimum-and-domain/README.md) distinguishes the infimum from attainment after zero is excluded. The static source review covered the argument, template and reference routes, including the two worked examples. Andrea accepted that source revision. Reuse depends on preserving the relevant premise, evidence and reader route. The review establishes neither new scientific execution nor observed learning or productivity.

For a hosted release, Andrea deferred the visual check to GitHub's web interface. At the selected revision, follow the affected links and inspect diagrams, mathematical glyphs, the histogram and table at narrow and wide widths, and both inline proofs in the domain note. Static source review and locally exported views leave that check open. The hosted check remains deferred after PR #9 integration of the manual and license. The PR #7 template integration is a separate effect. A general release still needs its own evidence and decision.

The Akademeia documentation maintainer can request the source review, version comparison and limited rendering observations from the coordination project's evidence custodian. Identify this contribution, the source or revision in use, and the claim that needs checking. The custodian confirms access and supplies the relevant original record with its scope. The guides and examples can be read directly in Akademeia.

```mermaid
flowchart TD
 S["Static research-argument source review"] --> A["Qualified source acceptance"]
 A --> I["Manual and license integrated via PR 9"]
 I --> V["Hosted rendering still to verify"]
 T["PR 7 integrated the pull request template"] --> B["Selected planning base includes both integrations"]
 I --> B
```

The source for the simulation is Coffea v2026.11.0, commit `916a378e727d54b878da3a3696e2b89d0b54d0fd`: [notebook](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/binder/nanoevents.ipynb), cells 1, 29, 30, 32, 34–36, [Develop](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/docs/source/getting_started/develop.md), lines 7 and 149–151, and [BSD license](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/LICENSE). This reference locates the external originals without replacing their native ownership or duplicating the numerical table.

[Documentation design](../notes/documentation_design.md) explains the editorial alternatives. [Governance design](../notes/governance_design.md) explains how a shared decision method leaves permissions and acceptance with the responsible people.


## Research planning

**Edition and disposition.** The planning contribution builds on the integrated manual at commit `211f75bac576e007ad6d62dacce44686214978d6`. Andrea accepted the text of the guide and the optional aid after editorial review. Reopen the [planning guide](../../../docs/how_to/plan_research_work.md), [optional aid](../../../capabilities/governance/templates/research_work_plan.template.md), [filled revision](../../../docs/how_to/plan_research_work.md#worked-plan-one-candidate-two-recipients), and [isolated extract](../../../docs/how_to/plan_research_work.md#read-only-contribution-assess-association-availability). The guide and aid show how to challenge AI advice when choosing, ordering, entrusting, or revising work. A research note remains sufficient when it records the decision and its evidence.

The source review covered the guide and aid in reading order, their separate entry points, and the relationships in their Markdown figures and tables. The extract distinguishes advice from inspection. Inspecting original records requires a separate assignment, permission, and access. The reader then traces each reconstructed muon to its generated match and parent and reports the links and gaps. Reading the supplied note supports feasibility advice under the original request, even if the notebook later becomes accessible. The guide separates the two reconstructed mass calculations from the evidence for the origin of the pair, and gives the ordering and assignment decisions before the examples. The optional aid asks what was observed and which procedure, if any, applies to the inputs. Compare the change in local configuration in the filled plan with the change in intended use in the simulation example. The latter concerns one saved association and leaves the scope and coverage of a frequency study open.

```mermaid
flowchart TD
 B["Integrated manual"] --> G["Planning guide and optional aid"]
 G --> R["Text accepted after source review"]
 R --> V["Visual review remains open"]
```

The Akademeia documentation maintainer owns the guide, Hestia reference, and follow-up. The maintainer can request the corresponding local review evidence from the coordination project's evidence custodian by edition and claim. Rendering at 390 and 1200 CSS pixels, hosted visual qualification, observed learning, realized savings, and scientific execution require separate evidence. Check the pull request for integration status. See the [design note](../notes/documentation_design.md#why-planning-comes-before-assignment) for the rationale and the [playbook](../../playbook/README.md) for the use route.

## Research assignments and review

**Integrated baseline and accepted local advice edition.** The earlier contribution built on the planning edition at `a9870ba6b211f2fdade18dfec914a5d211e3c448` and entered main through [PR #11](https://github.com/Akademeia4Lykeia/Akademeia/pull/11) at `3cb3095230530bc48ccc3da7e6cfdfa57f6a87ea`, with illustrative governance edition 1 and consultation revision 2. The first local candidate introduced governance edition 2 and consultation revision 3. Andrea accepted local commit `bd60bf28b10160a413303224259837299dad7cd5`, governance edition 2 and consultation revision 4, after the scoped source and delivery review. That local edition keeps the integrated plan, note and source evidence. The earlier candidate's prospective-audit gap remains part of its historical record.

Reopen the [governance example](../../../capabilities/governance/templates/project_governance.template.md#filled-example-seminar-group-governance), [short guide](../../../docs/how_to/prepare_and_review_research_work.md), [proposed consultation, revision 7](../../../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment), [return](../../../capabilities/research-documentation/templates/work_report.template.md#worked-return) and [review](../../../capabilities/research-documentation/templates/review_report.md#worked-review) together. Each preparation preserves the plan's questions about records and possible suppliers. Check that fit before comparing the two outputs. The issued text explains why the in-place link is convenient and permits immediate use of a verified copy. Like revision 6, revision 7 preserves edition 2 and distinguishes an unresolved premise from a new fundamental design alternative that requires immediate suspension. For a local pause, the assignment requires the analyst to say where verification stopped. The illustrative return compares feasibility independently of the D1 judgment. The review shows why the seminar recommendation can survive a missing supplier answer and why a usable route alone cannot establish which path a recipient chose.

Andrea subsequently accepted *Seminar consultation, revision 6* at `cda9bd529841a65dee8990820fc7d66857b2dfac` for local documentary use. It replaces revision 4 for that exercise. Revision 5 remains private and unaccepted. The record leaves open whether the review of the cost discussion route preceded its drafting in revision 5.

An adequate native rule with the same note and authorized direct handoff can serve the same decision. The documentation maintainer and the coordination evidence custodian can supply the scoped source assessment by contribution and edition. The [playbook](../../playbook/README.md) leads to the maintained guide for preparation or review and identifies the inputs each requires. The [documentation rationale](../notes/documentation_design.md#why-keep-the-issued-assignment-beside-the-review) and [governance rationale](../notes/governance_design.md#one-effective-edition-for-both-readers) explain the conditions for reuse.

The documentation maintainer owns the candidate reference, access follow-up and source revision. Observing use by actual recipients, discovery in an assisted environment, rendered navigation and views at 390 and 1200 CSS pixels, scientific execution, and learning or savings all require their own evidence. Integration of the accepted local advice edition remains a separate decision.

The following history ends with the locally accepted exercises that used the earlier note.

```mermaid
flowchart TD
  B["Integrated planning edition and note"] -->|"Prior accepted assignment through PR 11"| I["Integrated baseline: edition 1 rule and revision 2 consultation"]
  I -->|"Same plan and note"| C["Accepted local edition 2 rule and revision 4 consultation"]
  C -->|"Carry forward note, scope and immediate verified routes"| N["Locally accepted revision 6 covers local pause reports and the immediate design stop"]
  N -->|"Reopen the issue, return and review"| R["Local reference for the documentation maintainer"]
  R -->|"Separate claims"| P["Integration and hosted qualification remain open"]
  C -->|"Same note, new grant and proof"| E["Revision 1: local change trace and separate interrupted handoff"]
  E -->|"Develop the design stop and qualify the new edition"| F["Revision 2: accepted for local use, branch disposition separate"]
  F -->|"Reuse the separate interrupted handoff under a current read-only remit"| D["Continuation revision 2: accepted for static local use"]
```

### Bounded change editions

Start from the [authorized change choice in the short guide](../../../docs/how_to/prepare_and_review_research_work.md). *Seminar draft correction, revision 1* at local commit `0c497c329f3bf71cdb0598e18dff9112791e6257` reused the note and its saved association evidence with a separate grant for a particular draft. Its local review supports the content and controlled comparisons. The historical records leave the complete order of the pre-edit review unestablished.

The proposed [*Seminar draft correction, revision 3* and supplied materials](../../../capabilities/governance/templates/bounded_change_prompt.template.md#issued-assignment) give the general design stop in the issued prose so a recipient can apply it beyond the example. Use its separate interrupted package for the proposed continuation. Revision 1 remains the source for the earlier observations. The new edition carries the same scientific decision, grant and full [before](../../../capabilities/governance/templates/bounded_change_prompt.template.md#supplied-pre-action-materials) and [after](../../../capabilities/research-documentation/templates/work_report.template.md#d2-full-resulting-copy) copies to the [worked return](../../../capabilities/research-documentation/templates/work_report.template.md#worked-bounded-change-return) and [review](../../../capabilities/research-documentation/templates/review_report.md#worked-bounded-change-review).

Andrea accepted revision 2 on December 23, 2026, for local documentary use after the receiving review. The edition is local commit `5d4f3c8c8d5029e4e0271515848c523797694a82`. Its prospective record qualifies that edition. The revision 1 process gap remains historical. Andrea retains the branch disposition and integration decision.

| Use | What to recover and verify |
| --- | --- |
| Prepare from the decision | Check each route against the scientific premise, scope, sources and required return before comparing the packages. From the issued prose alone, try a permitted change of means and a new design alternative while the original edit remains feasible. The first can proceed under the existing grant. The second suspends the whole assignment pending discussion and decision. |
| Judge the effect | Compare the full entrusted copy and the permitted difference. An unchanged target leaves report-only advice and a wrong-copy effect indistinguishable without the relevant other-copy evidence. |
| Preserve an interrupted handoff | Use the separate [read-only materials](../../../capabilities/governance/templates/bounded_change_prompt.template.md#interrupted-handoff-for-a-read-only-colleague). A visible D1 leaves attribution, pending action, and intervening history open. A further lesson and any new assignment need their own decision. |

The Akademeia documentation maintainer owns the trace and this reference. Ask the coordination project's evidence custodian for the scoped comparisons by working edition and intended use, including the earlier receiving review or the prospective record for revision 2. Verify the exact sources and recipient materials before reuse. These are documentary comparisons. Hosted navigation and rendering at 390 and 1200 CSS pixels and actual recipient behavior require separate evidence. Andrea retains acceptance, integration and release.

### Read-only continuation

Andrea accepted *Seminar draft continuation, revision 2*, on December 23, 2026, for static local documentary use at commit `09b7afd3684bda6fb93382abba7d587620faa80b`. The edition begins with the interrupted S6-C1 handoff. It shows how a colleague working under a current comparison remit can compare the supplied copies, retain D1 at its observed reading, and specify the evidence needed for attribution, pending activity, and intervening history. In the proposed revision 3, compare the two preparations, the bounded issue and its materials, the return, and the review. The practice cases let a reader vary the effective permission while keeping the materials and comparison method available. Even a correctly supplied D2 leaves the latest observation open if the two readings cannot be ordered. The completed edit illustration uses S6-C1 for its own D2 result. For the interrupted attempt, begin with its own packet and require a terminal record tied to that dispatch to judge its outcome. [Revision 3 and supplied materials](../../../capabilities/governance/templates/continuation_prompt.template.md) · [Worked return](../../../capabilities/research-documentation/templates/work_report.template.md#worked-continuation-return) · [Worked review](../../../capabilities/research-documentation/templates/review_report.md#worked-continuation-review)

Use the local source and verified material at the stated edition. The documentation maintainer owns the trace and its Hestia reference. The custodian and designated research roles retain their responsibilities inside the illustration. The acceptance of revision 2 covers static comparisons under the supplied conditions. The available record leaves the order of completion of the final language reading and the start of independent review uncertain. Andrea's acceptance applies to that local edition. Branch disposition, integration, hosted rendering, studies of recipient use, and release need their own evidence and decisions.

## Testing a research argument across reading routes

The December 25, 2026 teaching contribution applies *Writing research documents that explain how and why*, revision 3 (December 13), and the shared December 16 editorial method, revision 2, including the December 18 check of logical connections. Start at the [manual](../../../docs/index.md). Compare the [practical test](../../../docs/how_to/develop_and_document_a_research_argument.md#find-the-first-unsupported-step), [writing standard](../../../docs/explanation/research_oriented_writing.md), [choice of form](../../../docs/explanation/documentation_approach.md) and [design rationale](../notes/documentation_design.md#why-clarify-the-discussion-in-the-guides).

For the exact six files, including this reference, ask the coordination evidence custodian for the December 25 teaching comparison against the revision 6 commit above. The documentation maintainer owns these routes and any follow-up. The comparison concerns what a reader can check in the source, including the two readings of “this sentence” in the unchanged dialogue. In that edition the isolated note left the referent open. Recheck a route if the source edition, access or intended use changes. The earlier assignments and their qualifications stand. This contribution leaves acceptance, integration, hosted appearance, agent behavior, discovery, learning and savings open.

## From review to resumption

On December 25, 2026, Andrea accepted the preceding teaching revision at `228b149620f0815c94dc798dc1e3d127883cb117` for local documentary use after review of the argument and its reading routes. Acceptance covered that edition alone, with the isolated wording and earlier review limits intact.

The December 25 continuity candidate, iteration 3, started from that commit. For the current exercises, use the [decision guide](../../../docs/how_to/record_decisions_and_supersessions.md) and [handoff guide](../../../docs/how_to/prepare_a_checkpoint_or_handoff.md) to compare the [recipient responses](../../../capabilities/research-documentation/templates/handoff.template.md) with the original assignments, reports and reviews. Ask the coordination evidence custodian for the iteration 3 comparison and exact edition. The documentation maintainer owns these routes and should recheck affected claims when editions, permissions or uses change. The candidate replaces no exercise decision. Andrea retains acceptance, integration and release. Each Lykeion decides whether to adopt or adapt the method locally. The examples alone establish neither reader performance nor operational readiness.

## Which copies belong together?

The proposed December 25 edition pairs consultation revision 7, draft correction revision 3 and draft continuation revision 3 with the [clarified note](../../../examples/drell-yan/README.md#discussion-without-an-assignment) at commit `cf667f232c7b79f25a61c5a5163c96b2af54a8ae`, blob `35c53ffd8bfc91479e61826a10d48d1d3cb42ccf`. Each assignment identifies the same file. Check the supplied bytes even when the link opens. The earlier note at `211f75bac576e007ad6d62dacce44686214978d6` (blob `d35035289a1f1e73ca7ef6d2c71c9aaa9f709416`) still serves questions about the earlier exercises.

The note now distinguishes the evidence for a decay from evidence of a draft edit. The saved associations and the drafts are unchanged. The returns and judgments illustrate how to use the revised materials. They record no new dispatch or decision. The earlier acceptances apply only to their respective editions. Andrea retains the decision on these copies.

## Research software

This proposed local edition extends the assignment route with [software criteria](../../../capabilities/governance/software_quality.md) and a [development guide](../../../docs/how_to/develop_and_review_research_software.md). Use the files at the same revision as this entry. The [design note](../notes/documentation_design.md#why-separate-the-language-examples) explains the split.

| Source and companion | Evidence needed for reuse |
| --- | --- |
| [Population calculation](../../../capabilities/governance/examples/software_quality/population_variance.py) and [Python reference](../../../docs/reference/python_conventions.md) | Retain the interpreter version and rows for the complete populations, repeats and invalid observations. |
| [Reporter](../../../capabilities/governance/examples/software_quality/report_variance.cpp) and [C++ reference](../../../docs/reference/cpp_conventions.md) | Retain compiler, flags, build and observed output for both uses, including invalid inputs. |

The [exercise predictions](../../../capabilities/governance/examples/software_quality/README.md) let a maintainer check a new run. Attribute a historical observation only with the corresponding original return. Recheck changed behavior, dependencies or tools for the affected use. These separate checks leave integration, adoption and release open. Earlier documentary exercises retain their scope.

## Contribution review and integration

Use the proposed local edition of December 25, 2026 containing this entry. From the [manual](../../../docs/index.md) or [governance capability](../../../capabilities/governance/README.md#review-a-contribution), open the [guide](../../../docs/how_to/develop_and_integrate_contributions.md) and [cases](../../../capabilities/governance/examples/contribution_lifecycle/README.md). The [design note](../notes/documentation_design.md#why-match-by-request) explains the comparison.

| Material | Qualification |
| --- | --- |
| Field and Lab examples and three optional assignments | Paper decisions under illustrative powers. No operational adoption. |
| Two matches with separate local software results | Compare the accompanying sources and recorded outputs by input and use. No data transfer established. |

The documentation maintainer should recheck affected uses when sources, permissions, selection or units change. Ask the coordination evidence custodian for original records by edition and claim. Prior software evidence retains its limits. Acceptance, integration and release of this addition remain open.

### From a local calculation to a selected display

Andrea accepted the software examples for local technical and documentary use and the contribution cases for local documentary use. The earlier references to pending decisions describe those earlier editions. The first review record leaves a gap in advance reading for the software work. The independent reviewer of the contribution cases could not reconstruct every preliminary step. These limits remain on record.

The local candidate containing this entry awaits Andrea’s decision. Start from the manual or governance capability above. The [development guide](../../../docs/how_to/develop_and_review_research_software.md#check-the-received-edition) explains why the two variance calculations agree and leads integrators to the selected reader. In [Lab](../../../capabilities/governance/examples/contribution_lifecycle/README.md#two-repositories), predict the display before considering recovery. Match each population and request to the separate observations. Agreement leaves actual transfer unverified. The documentation maintainer should recheck affected routes and assignments when the inputs, permissions or display contract change.

## Connecting a Lykeion

The December 27, 2026 development candidate adds the [manual route and skill source](../../../capabilities/adoption/README.md) to the edition based on the PR #13 merge at `1fcb05c62d6f03d0db1f2bc58c2c0834d5d26e87`. Use the files from the revision containing this entry together. The [design note](../notes/documentation_design.md#why-follow-both-links) explains the controlled wrong destination. The [practice inputs](../../../capabilities/adoption/examples/README.md) support local comparisons with fictional permissions. They leave installation, observed group adoption and learning open.

The documentation maintainer owns these routes and should recheck affected uses when editions, permissions or delivery change. Ask the coordination evidence custodian for the local comparison by revision and intended use. This addition replaces no earlier exercise decision. Andrea retains acceptance and integration. Each group owns its choices.

## Reviewing AI advice on a simulated sample

In the original L1 candidate based on `8945bb6d`, the [manual](../../../docs/index.md) and [documentation capability](../../../capabilities/research-documentation/README.md) lead to the [tutorial index](../../../docs/tutorials/index.md). Follow [L1](../../../docs/tutorials/l1.md) to the [case](../../../examples/drell-yan/README.md) and [teaching key](../../../docs/tutorials/l1-instructor.md). The capability also links to the [author questions](../../../capabilities/research-documentation/templates/tutorial.template.md).

In the local maintainer trial for that candidate, an isolated terminal and a fresh notebook kernel read the same verified Coffea file with one module. Each rule gave six pairs from six of 40 simulated events. The original member keys matched across rules. The artificial three-event check gave two pairs under each outer rule with no common pair. Ask the documentation maintainer for the execution record by edition and module digest. Compare the recorded rows, figures and test output before reuse. This trial leaves participant access open and does not supersede the historical note.

For reuse the documentation maintainer checks the two routes against the same module and file, including the disjoint example and rendered counts. Recheck changed imports or inputs before carrying results forward. A navigation edit needs a route check. The instructor verifies local access and observes reasoning separately. Local checks cannot establish integration, adoption or learning.

## Finding the edition an agent read

The [L2 participant page](../../../docs/tutorials/l2.md) and [instructor answers](../../../docs/tutorials/l2-instructor.md) were integrated through [PR 17](https://github.com/Akademeia4Lykeia/Akademeia/pull/17). See the [merged edition](https://github.com/Akademeia4Lykeia/Akademeia/commit/38b64b03d9f50140aafab62401b6a0badc1eb6e6). Use its [tutorial index](../../../docs/tutorials/index.md). L1 was integrated at 042e4b9febda47b0e86c87ab72b7157fe6aaa8dd. That status supersedes the earlier candidate label. The trial above retains its original scope.

In a private maintainer check, a recipient project recorded the analysis commit while its module was empty. An explicit reference reached the calculation. After authorized population, the module reached the same revision and eleven matching files. The documentation maintainer can supply the access record by containing revision. Reopen the recipient page, both origins, tree and index entries, checkouts, case files and return links when a route, edition or permission changes. Recheck loaded code and input separately for execution. The instructor must establish each reader’s access. Andrea accepted the L2 contribution and the local verification after the merge. Learning and group adoption remain open.

## Checking a change on two routes

The [L3 participant page](../../../docs/tutorials/l3.md) is available in [the merged edition](https://github.com/Akademeia4Lykeia/Akademeia/commit/077a822bd86a60f4af64700bd37c8e8dd4aa1bd4). Begin directly on paper or return from L2. Save each answer before reading the [instructor note](../../../docs/tutorials/l3-instructor.md). Return through the [index](../../../docs/tutorials/index.md).

The lesson uses the [L1 case](../../../examples/drell-yan/README.md) and simulated session records. Keep the private revision separate from that source. For practical work the instructor arranges access, permission and prepared sessions. Ask the documentation maintainer for the evidence associated with the containing revision. Check the delivered request, source loaded on each route, input, pair identities and reports again when those dependencies change. This page establishes neither participant outcomes nor access for another reader.

## Resuming work after a missing reply

The [L4 participant page](../../../docs/tutorials/l4.md) was integrated through [PR 19](https://github.com/Akademeia4Lykeia/Akademeia/pull/19) at [the merged edition](https://github.com/Akademeia4Lykeia/Akademeia/commit/516261712f4477cacc54cb1ebc8ec180d806c6a8). Learners can start alone or with a partner. The five histories adapt the [update example](../../../capabilities/adoption/examples/updating-and-resuming.md). The membership rows come from [L3](../../../docs/tutorials/l3.md). Give the recipient C first and save the reply before adding D. Someone who remembers L3 may know more than the recipient received.

**Worked answers follow the link.** Instructors can use the [L4 note](../../../docs/tutorials/l4-instructor.md) after collecting first responses. Return to the [tutorial index](../../../docs/tutorials/index.md). The documentation maintainer should recheck the affected advice when the source, window, authority, history, delivered passages or routes change. A simulated exchange leaves actual learning and downstream behavior open. Andrea accepted local verification after the merge.

## Reviewing an AI agent’s conclusion

Start with the [L5 participant page](../../../docs/tutorials/l5.md). L5 was integrated through [PR 20](https://github.com/Akademeia4Lykeia/Akademeia/pull/20). Researchers can work on paper from the recorded example and invented exchanges. Keep each message with the advice it elicited.

**Answers and source spoilers ahead.** After collecting the handoff, use the [instructor note](../../../docs/tutorials/l5-instructor.md) and the [Drell–Yan example](../../../examples/drell-yan/README.md) from the L4 merge above. The saved maintainer trial and test message support different checks. Neither establishes how an unnamed program behaved or what anyone learned. Return to the [tutorial index](../../../docs/tutorials/index.md).

The documentation maintainer should revisit affected claims when the example, received records, rules, permissions or routes change. Andrea retains acceptance and integration.

## Preserving a group decision through an update

Researchers can start with the [L6 participant page](../../../docs/tutorials/l6.md). L6 was integrated through [PR 21](https://github.com/Akademeia4Lykeia/Akademeia/pull/21). Decide on paper whether a colleague can rely on an updated page. Save each response before reading the next record.

**Answers ahead.** After collecting the handoff, open the [instructor note](../../../docs/tutorials/l6-instructor.md). Return to the [tutorial index](../../../docs/tutorials/index.md).

The exercise adapts the C7 update in `capabilities/adoption/examples/updating-and-resuming.md` at `d9bc0125ee43ccd981450e9ae7099f6935030a65`. The records are fictional. They leave live agent behavior and participant learning open. The documentation maintainer should recheck affected claims when the edition, permissions, messages, readers, histories, or routes change.
