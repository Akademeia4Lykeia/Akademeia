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

**Local candidate.** This contribution builds on the integrated planning edition at `a9870ba6b211f2fdade18dfec914a5d211e3c448`. Reopen the [governance example](../../../capabilities/governance/templates/project_governance.template.md#filled-example-seminar-group-governance), [short guide](../../../docs/how_to/prepare_and_review_research_work.md), [issued advice assignment](../../../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment), [return](../../../capabilities/research-documentation/templates/work_report.template.md#worked-return) and [review](../../../capabilities/research-documentation/templates/review_report.md#worked-review) together. The two authoring routes preserve the provided plan's questions about records and possible suppliers. Agreement between drafts leaves the comparison with the plan necessary. The worked review shows why the seminar recommendation can survive an incomplete return when the delivered supplier question goes unanswered. The local rule gives explicit bounds for a copy that preserves edition and escalation.

An adequate native rule with the same note and authorized direct handoff can serve the same decision. The local source path uses Markdown and the declared note edition. Its provenance and review records are held by the documentation maintainer and the coordination evidence custodian, who can supply the scoped source assessment by contribution and edition. The complete examples extend the short guide's outline. The [playbook](../../playbook/README.md) leads to the same maintained guide for preparation or review and identifies the inputs each requires. The integrated plan, note and prior qualifications retain their scope. See the [design rationale](../notes/documentation_design.md#why-keep-the-issued-assignment-beside-the-review) and [governance rationale](../notes/governance_design.md#one-effective-edition-for-both-readers).

The documentation maintainer owns the candidate reference, access follow-up and source revision. Observed independent reading, discovery in an assisted environment, rendered navigation and views at 390 and 1200 CSS pixels, scientific execution and learning or savings need evidence specific to those claims. Acceptance and integration require their own decisions.

```mermaid
flowchart TD
  B["Integrated planning edition and note"] -->|"Chosen consultation and common local rule"| C["Local candidate assignment, return and review"]
  C -->|"Reopen the note, issued text and illustrative return"| R["Qualified local reference for the documentation maintainer"]
  R -->|"Separate pending decisions and evidence"| P["Acceptance, integration and hosted qualification"]
```
