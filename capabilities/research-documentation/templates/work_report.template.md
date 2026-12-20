# Return evidence for an assigned contribution

Use an existing report when it covers the work due. This optional aid records an attempt, while the complete scientific argument stays in its maintained source. Give the reviewer originals or stable locators that can be reopened under the applicable access rules.

| Include | What another colleague needs |
| --- | --- |
| Received assignment and attempt | Revision, observed material and access, and who requested the work |
| Actual work and effects | What completed, what began and failed or stayed open, and the before and after target when a change was requested |
| Result, premises and limits | Each claim with the passages or observations that support it and any contrary evidence |
| Next decision | Independent work usable now, last verified step and who can supply the missing evidence or authority |

## Worked return

**Illustrative note consultation.** As the analyst in [Seminar consultation, revision 2](../../governance/templates/read_only_prompt.template.md#worked-assignment), I received that text, the distinct D1 sentence and the pinned simulation note. I read the specified note passages in `examples/drell-yan/README.md` at the assignment's Akademeia edition `211f75bac576e007ad6d62dacce44686214978d6`, blob `d35035289a1f1e73ca7ef6d2c71c9aaa9f709416`. I used AI to challenge whether the fraction followed from the source. The assistant suggested that seeing one positive association could reflect which pairs were examined. I checked the note's statement about coverage and kept that objection. This example represents the note-based attempt. The passages below let a reader check its reasoning.

**Seminar advice.** The [selection and table](../../../examples/drell-yan/README.md#source-selection-and-one-table) report six reconstructed dimuon masses for six selected events, one pair per event. The selection requires exactly two reconstructed muons and has no explicit opposite-charge requirement. The [31.6 GeV row](../../../examples/drell-yan/README.md#pair-6) is at source position 6. The [ordering and association passage](../../../examples/drell-yan/README.md#read-the-distribution-and-trace-the-unusual-pair) places that same row first in ascending mass. The source position identifies the saved row within this table and ordering. It supplies no native event ID. The mass alone cannot establish the pair's parentage. The note reports generated codes `[-13, 13]` for the two matches and parent codes `[-15, 15]` for their tau parents. This same-pair chain supports the decay explanation for position 6 in the simulation. A reconstruction concern could coexist with that observation. A credible different association for position 6 would reopen the decay attribution. Use the position 6 explanation at the seminar within that scope.

**Coverage and feasibility.** Even if the attribution at position 6 were certain, the note traces no parents for the other five pairs. One of six describes the coverage of the documented association in the note. The fraction in D1 treats five unclassified pairs as if their origins were known, so I reject that inference. To assess whether a frequency study is feasible, compare which pairs each selection can include and which records could identify and trace their muons.

| Selection | Membership and identity seen in the note | Matches and parentage, and evidence still needed |
| --- | --- | --- |
| Notebook exact-two selection | Six saved rows in source order with one pair per selected event. Positions locate rows. Native event and muon IDs would need a separate record. | The note records both generated matches and their parents for position 6. Extending coverage would need identified reconstructed muons and their corresponding generated matches and parent links for the other pairs. The note leaves them open. |
| Develop opposite-charge pairing | The [procedure and variant](../../../examples/drell-yan/README.md#a-technical-variant-events-or-pairs) form all opposite-charge pairs. With +, +, − it yields two pairs in one event, which the exact-two selection excludes. The procedure gives a rule for membership and multiplicity. The note does not supply a selected membership list with event and pair identity. | No output associations are documented for this selection here. To compare coverage, recover identifiable selected events and pair members, then each member's generated match and corresponding parent. The proposed identity fields in the note describe what would permit that link. |

**Possible records and suppliers.** The [source passage](../../../examples/drell-yan/README.md#source-selection-and-one-table) attributes both references to Coffea v2026.11.0 at `916a378e727d54b878da3a3696e2b89d0b54d0fd`. The possible supplier for the notebook chain is the custodian of the saved `binder/nanoevents.ipynb` outputs. The note attributes selection and ordering to zero-based cells 29–30, the two reconstructed-to-generated matches to cell 32, and the corresponding parents to cell 34. Cell 35 explains the interpretation. The chain in the saved records supports the association beyond that explanation. For the procedure in `docs/source/getting_started/develop.md` lines 149–151, ask in a future authorized inquiry whether the responsible producer can provide identifiable selected pairs, their reconstructed members, generated matches and parent links. The note leaves the responsible person's identity, available records outside the supplied note and retrieval open. The D1 custodian is named for a different responsibility.

**Work and decisions still open.** Note consultation and cited advice are complete in this illustration. There was no attempt to open the original notebook or Develop outputs, edit D1, contact a supplier, classify other pairs, or compute a fraction. Actual availability of the original association records remains unobservable from the supplied material. The Scientific Leader can judge the pair explanation and retain the choices of population, counting unit, denominator, coverage and unresolved cases. The coordinator can judge completion of this advice after the distinct [review](review_report.md#worked-review).

```mermaid
flowchart TD
  N["Supplied note and source position 6"] -->|"Reported matches and tau parents for this pair"| S["Bounded seminar explanation"]
  N -->|"Five other pairs lack a documented chain"| B["One of six measures documented coverage"]
  B -->|"Evidence is insufficient for D1's frequency inference"| F["Compare selections, candidate records and supplier roles"]
  S -->|"Scientific use remains a decision"| H["Scientific Leader"]
  F -->|"Evidence for review of assignment completion"| C["Research coordinator"]
```
