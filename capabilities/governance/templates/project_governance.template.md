# Identify the project's effective governance

Use this optional template to record the rule a person and an agent can apply to the same work. If a native document already assigns the responsibilities and powers, use its maintained source. Keep any direct extract tied to that source and edition. Fill the rows that affect this work and give a reader enough material to verify the rule without the original discussion.

| Record | Question to resolve |
| --- | --- |
| Effective source and edition | Which locally adopted text governs the material? How does someone verify it when a copy differs? |
| Responsibilities | Who frames the work, interprets science, controls access or changes, reviews, and decides whether the assignment is complete? |
| Rights and escalation | Which resources and effects may the recipient use? Which choices can they make, and what authorized route reaches the person who resolves a missing rule, source, or decision? |
| Continuity | What can the next person reuse, and which observation or edition change reopens the decision? |

```mermaid
flowchart TD
  S["Maintainer identifies effective source and edition"] --> R["Local roles and object-specific rights"]
  R -->|"Same rule for both readers"| P["Person or agent checks the actual assignment"]
  P -->|"Report dependent gap through the authorized route"| M["Maintainer resolves the applicable edition"]
```

## Repository decisions

For each repository fill in the following rows or link the effective native source. Record who maintains the entry and how contributors verify the adopted edition.

| Local decision | What the author and integrator must be able to recover |
| --- | --- |
| Identity and role | Repository, location, scientific responsibility, development line, selected stable edition and shared destination |
| Powers and policy | Who may read, change, review, accept, publish, integrate and retire each resource, by which method and under which safeguards |
| Dependencies | Producers, recipients, selected versions, compatibility evidence, update order and recovery copy |
| Routes | Contribution instructions, native checks, decision records and channel for conflicts or missing access |

A single manual can keep these rows here. In the [two-repository example](../examples/contribution_lifecycle/README.md#two-repositories), if Jo and Mei maintain different policies, move membership and relationships to `governance/repositories.md` and each repository’s rules to its own `governance/modules/<repository>.md`. Link those homes here and from the [contribution instructions](CONTRIBUTING.template.md). Keep each fact in one place. Follow the [guide](../../../docs/how_to/develop_and_integrate_contributions.md) to check the resulting selection.

## Filled example: seminar group governance

This example shows how a Lykeion can supply its rule by reference or as a direct copy. Copy from the paragraph beginning “Seminar group governance, edition 2” through the paragraph beginning “The possible custodian of saved notebook outputs” (both paragraphs included). The figure and navigation links follow the extract.

**Seminar group governance, edition 2** is the effective local rule for this example. The Research coordinator maintains the edition and settles which edition applies, with the affected role holder confirming any change in powers. If the local reference is inaccessible, verified equivalent instructions covering the applicable provisions can be supplied directly for this request. If neither is available or copies conflict, defer work that depends on the missing or disputed rule. Preserve work clearly allowed by the available instructions. Raise the discrepancy in the assigned return for the Research coordinator to resolve. The consultation permits no separate contact.

The Scientific Leader owns interpretation and the decision about any frequency study, including population, unit, denominator, coverage, and unresolved cases. The leader seeks seminar advice and a comparison of the evidence available under two selections.

The Research coordinator assigns this consultation and is expressly authorized to decide whether the assignment is complete. The coordinator can relay requests for a new effect to the appropriate authority. The coordinator's completion judgment leaves the scientific judgment with the Scientific Leader.

The draft custodian controls changes to draft D1. This consultation permits the analyst to read the supplied note and D1 sentence, challenge the sentence, and report advice with citations. Try another permitted route to the same supplied edition if a reference fails. Verify the edition and identity of the supplied copy before relying on it. The consultation permits this check and excludes edits, contact, additional source inspection, new classification, and scientific computation.

The analyst may use AI to identify objections, compare explanations, and prepare the return. A separate reviewer tests the actual return and advises the coordinator and Scientific Leader. The reviewer must be independent of authorship in this example. The analyst can challenge a review with evidence from the source, with AI assistance if useful. The reviewer can also question the analyst's inference using the source. The people named in this rule retain their decisions.

The possible custodian of saved notebook outputs and the responsible producer of Develop outputs are research contacts for a future request. The present assignment asks the analyst to identify those roles and possible records from the note. The draft custodian role supplies no evidence about who holds either set of outputs. Carry the edition, remit, note version, decisions, and limits to another agent, then confirm that agent's own access.

```mermaid
flowchart TD
  G["Seminar governance, edition 2"] -->|"Read the adopted text or a verified equivalent"| T["Note-based consultation assigned by the coordinator"]
  X["Disputed edition or unavailable rule"] -->|"Report the dependent gap in the assigned return"| C
  C -->|"Coordinator resolves the edition. Affected role holder confirms any change in powers"| G
  T -->|"Analyst returns evidence, with AI assistance if useful"| R["Distinct reviewer tests the return"]
  R -->|"Completion recommendation"| C["Coordinator"]
  R -->|"Scientific recommendation"| S["Scientific Leader"]
  G -->|"D1 change controlled separately"| D["Draft custodian"]
```

The [agent instructions example](AGENTS.template.md#filled-example-seminar-group-instructions) leads to this same rule. The [worked assignment](read_only_prompt.template.md#worked-assignment) supplies its essential instructions directly.
