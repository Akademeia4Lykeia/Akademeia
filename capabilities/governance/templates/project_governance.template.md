# Identify the project's effective governance

Use this optional template to record the rule a person and an agent can apply to the same work. If a native document already assigns the responsibilities and powers, use its maintained source. Keep any direct extract tied to that source and edition. Fill the rows that affect this work and give a reader enough material to verify the rule without the original discussion.

| Record | Question to resolve |
| --- | --- |
| Effective source and edition | Which locally adopted text governs the material? How does someone verify it when a copy differs? |
| Responsibilities | Who frames the work, interprets science, controls access or changes, reviews, and decides whether the assignment is complete? |
| Rights and escalation | What is permitted for this object and assignment? Who resolves a missing rule, source, or decision? |
| Continuity | What can the next person reuse, and which observation or edition change reopens the decision? |

```mermaid
flowchart TD
  S["Maintainer identifies effective source and edition"] --> R["Local roles and object-specific rights"]
  R -->|"Same rule for both readers"| P["Person or agent checks the actual assignment"]
  P -->|"Missing material rule or conflicting copy"| M["Maintainer resolves applicable edition"]
```

## Filled example: seminar group governance

This example shows how a Lykeion can supply its rule by reference or as a direct copy. Copy from the paragraph beginning “Seminar group governance, edition 1” through the paragraph beginning “The possible custodian of saved notebook outputs” (both paragraphs included). The figure and navigation links follow the extract.

**Seminar group governance, edition 1** is the effective local rule for this example. The Research coordinator maintains the edition and settles which edition applies, with the affected role holder confirming any change in powers. If the local reference is inaccessible, verified equivalent instructions covering the applicable provisions can be supplied directly for this request. If neither is available, ask the Research coordinator before relying on disputed authority.

The Scientific Leader owns interpretation and the decision about any frequency study, including population, unit, denominator, coverage, and unresolved cases. The leader seeks seminar advice and a comparison of the evidence available under two selections.

The Research coordinator assigns this consultation and is expressly authorized to decide whether the assignment is complete. The coordinator can relay requests for a new effect to the appropriate authority. The coordinator's completion judgment leaves the scientific judgment with the Scientific Leader.

The draft custodian controls changes to draft D1. This consultation permits the analyst to read the supplied note and D1 sentence, challenge the sentence, and report advice with citations. It authorizes no edit, contact, additional source inspection, new classification, or computation.

The analyst may use AI to identify objections, compare explanations, and prepare the return. A separate reviewer tests the actual return and advises the coordinator and Scientific Leader. The reviewer must be independent of authorship in this example. Both can question an inference with evidence. The people named in this rule retain their decisions.

The possible custodian of saved notebook outputs and the responsible producer of Develop outputs are research contacts for a future request. The present assignment asks the analyst to identify those roles and possible records from the note. The draft custodian role supplies no evidence about who holds either set of outputs. Carry the edition, remit, note version, decisions, and limits to another agent, then confirm that agent's own access.

```mermaid
flowchart TD
  G["Seminar governance, edition 1"] -->|"Read the adopted text or a verified equivalent"| T["Note-based consultation assigned by the coordinator"]
  X["Disputed edition or unavailable rule"] -->|"Ask the coordinator to resolve applicability"| G
  T -->|"Analyst and AI return evidence"| R["Distinct reviewer tests the return"]
  R -->|"Completion recommendation"| C["Coordinator"]
  R -->|"Scientific recommendation"| S["Scientific Leader"]
  G -->|"D1 change controlled separately"| D["Draft custodian"]
```

The [agent instructions example](AGENTS.template.md#filled-example-seminar-group-instructions) leads to this same rule. The [worked assignment](read_only_prompt.template.md#worked-assignment) supplies its essential instructions directly.
