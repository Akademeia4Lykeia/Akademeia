# Continue the right research argument

A colleague needs the question, complete note, original versions, decisions and limits. An index helps locate them. It cannot establish that two correct links describe the same scientific state. Read the [maintenance procedure](../how_to/maintain_workbook_and_playbook.md) before changing a reference.

| Object | What it preserves |
| --- | --- |
| Scientific note | Argument, domain, assumptions, evidence, objections and conclusion |
| External reference | Custodian's original and version, with a qualified local pointer |
| Reusable lesson | A result's indication, conditions, counterexample and supersession |
| Attempt report | Actual work, inputs, effects, checks and unresolved outcomes |
| Decision | Who decided what, when, under which remit and conditions |
| Review | What the reviewer recommends and why |
| Procedural route | Where to find the maintained method |

```mermaid
flowchart TD
 N["Versioned complete note"] --> W["Qualified workbook reference"]
 W --> P["Playbook route to procedure"]
 R["Attempt report and competent decision"] --> W
 O["External original with custodian"] --> N
```

Arrows identify evidence or navigation relationships. The workbook can host the note or point to an adequate native home. Proposed adopter notes belong under `workbook/notes/` when no adequate home exists. Akademeia's own notes are in Hestia, examples in `examples/`, and external originals stay with their custodians. A group need not adopt Hestia.

Keep the object and version fixed when evidence access changes. Losing access after a qualified check preserves the attributed earlier finding within its conditions, while a fresh inspection may need the source custodian. If a connection to the selected output was never established, ask the person holding provenance for it. With access unchanged, credible contrary evidence suspends only the affected attribution and dependent claims for competent review. Independent observations remain usable. A reference locates evidence, a report describes an attempt and a procedure route tells someone how to act. None substitutes for the primary observation.

One note can serve several purposes. If a review ends in advice, [look for the act](../how_to/record_decisions_and_supersessions.md) before relying on acceptance. To recover the last sound inference or learn what a successor understood, [prepare a checkpoint or handoff](../how_to/prepare_a_checkpoint_or_handoff.md). A new use calls for a [comparison of premises](../how_to/reuse_prior_evidence.md). Doubt about a copy calls for [verification of the evidence](../how_to/preserve_and_reopen_evidence.md). An uncertain operation calls for [reconciliation before continuing](../how_to/prepare_a_continuation.md).

## Interrupted updates and changed premises

Imagine the [domain note](../../examples/minimum-and-domain/README.md) has been revised for $(0,1]$ while the index still cites the earlier $[0,1]$ conclusion. Both links may resolve. Compare version, domain and status before deciding which conclusion answers the current question. Received means material arrived, proposed means offered for use, accepted means a competent decision covers it, and superseded means a later identified result replaces it for the specified use. Recency alone selects none of these.

```mermaid
flowchart TD
 R["Read note and both entry routes"] --> C["Compare version, domain and decision status"]
 C --> M{"Mismatch?"}
 M -->|"Yes"| P["Preserve both states and reconcile authorized references"]
 M -->|"No"| U["Reuse within qualified conditions"]
```

The mismatch blocks using the two entries as one current conclusion. It does not erase the earlier proof. For the same simulated pair at [source position 6](../../examples/drell-yan/README.md#pair-6), if access to reviewed parentage disappears, preserve the attributed simulation finding within prior scope and ask the custodian for access when direct verification is needed. If a readable mass list lacks parentage, seek the missing association, which can be another cell of the same notebook. A genuinely contrary association for the same pair would reopen interpretation and dependent text, while unchanged reconstructed masses remain valid. That conflict is hypothetical here. The scientific authority reconsiders the inference and only an authorized author edits.
