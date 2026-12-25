# Return evidence for an assigned contribution

Use an existing report when it covers the work due. This optional aid records an attempt, while the complete scientific argument stays in its maintained source. Give the reviewer originals or stable locators that can be reopened under the applicable access rules.

| Include | What another colleague needs |
| --- | --- |
| Received assignment and attempt | Revision, observed material and access, permitted alternatives and who requested the work |
| Actual work and effects | What completed, what was recovered and on what evidence, what stayed open, and the before and after target when a change was requested |
| Result, premises and limits | Each claim with the passages or observations that support it and any contrary evidence |
| Next decision | Independent work usable now, last verified step and who can supply the missing evidence or authority |

## Worked return

**Illustrative note consultation.** In this ordinary-return illustration for [Seminar consultation, revision 7](../../governance/templates/read_only_prompt.template.md#worked-assignment), I received the assignment, the distinct D1 sentence and the pinned simulation note. I identified no new fundamental design alternative. The relative link failed in my delivered copy. I opened the supplied path from the declared material root, checked that its bytes matched the identified blob, and read the specified passages in `examples/drell-yan/README.md` at the assignment's Akademeia edition `cf667f232c7b79f25a61c5a5163c96b2af54a8ae`, blob `35c53ffd8bfc91479e61826a10d48d1d3cb42ccf`. I used AI to challenge whether the fraction followed from the source. The assistant suggested that seeing one positive association could depend on which pairs were examined. I checked the note's statement about coverage and retained that objection. The passages below let a reader check the reasoning. Evidence from an actual attempt would be needed to verify the access route.

**Seminar advice.** The [selection and table](../../../examples/drell-yan/README.md#source-selection-and-one-table) report six reconstructed dimuon masses for six selected events, one pair per event. The selection requires exactly two reconstructed muons and has no explicit opposite-charge requirement. The [31.6 GeV row](../../../examples/drell-yan/README.md#pair-6) is at source position 6. The [ordering and association passage](../../../examples/drell-yan/README.md#read-the-distribution-and-trace-the-unusual-pair) places the same row first in ascending mass. The source position identifies the saved row and supplies no native event ID. Cells 29 and 30 give the same displayed masses by summing the same reconstructed muons two ways. Their agreement cannot identify the pair's parents. The note reports generated codes `[-13, 13]` for the two matches in cell 32 and codes `[-15, 15]` for their tau parents in cell 34. That chain for the same pair supports the decay explanation in cell 35 for position 6 in this simulation. A credible different association for that pair would reopen the attribution while the reconstructed mass remains documented. Use the position 6 explanation at the seminar within that scope.

**Coverage and feasibility.** Even if the attribution at position 6 were certain, the note traces no parents for the other five pairs. One of six describes the coverage of the documented association in the note. The fraction in D1 assumes an answer about five unclassified pairs, so I reject the inference. The Scientific Leader separately asked whether the study would be feasible. That comparison needs evidence about which pairs each selection includes and which records could identify and trace their muons.

| Selection | Membership and identity seen in the note | Matches and parentage, and evidence still needed |
| --- | --- | --- |
| Notebook exact-two selection | Six saved rows in source order with one pair per selected event. Positions locate rows. Native event and muon IDs would need a separate record. | The note records both generated matches and their parents for position 6. Extending coverage would need identified reconstructed muons and their corresponding generated matches and parent links for the other pairs. The note leaves them open. |
| Develop opposite-charge pairing | The [Develop procedure](../../../examples/drell-yan/README.md#a-technical-variant-events-or-pairs) forms all opposite-charge pairs. With charges +, +, −, it would form two such pairs in one event. The exact-two selection excludes that event. The procedure gives a rule for membership and multiplicity. The note does not supply a selected membership list with event and pair identity. | No output associations are documented for this selection here. To compare coverage, recover identifiable selected events and pair members, then each member's generated match and corresponding parent. The proposed identity fields in the note describe what would permit that link. |

**Possible records and suppliers.** The [source passage](../../../examples/drell-yan/README.md#source-selection-and-one-table) attributes both references to Coffea v2026.11.0 at `916a378e727d54b878da3a3696e2b89d0b54d0fd`. For the notebook selection, saved `binder/nanoevents.ipynb` outputs would need to connect identifiable events and pairs to their reconstructed muons, generated matches and parents. The note attributes the saved selection and ordering to zero-based cells 29–30, the two matches to cell 32, and the corresponding parents to cell 34. Cell 35 explains the interpretation. The custodian of the saved notebook outputs could supply the supporting records. For the procedure in `docs/source/getting_started/develop.md` lines 149–151, the evidence needed is the actual selected membership with event, pair and reconstructed-member identities, plus the links to each member's generated match and parent. The responsible Develop output producer could supply those records. The note leaves the identities of those people, the availability of records outside the supplied note and their retrieval open. The D1 custodian is named for a different responsibility.

**Work and decisions still open.** Note consultation and cited advice are complete in this illustration. There was no attempt to open the original notebook or Develop outputs, edit D1, contact a supplier, classify other pairs, or compute a fraction. Actual availability of the original association records remains unobservable from the supplied material. The Scientific Leader can judge the pair explanation and retain the choices of population, counting unit, denominator, coverage and unresolved cases. The coordinator can judge completion of this advice after the distinct [review](review_report.md#worked-review).

```mermaid
flowchart TD
  A["Relative link fails in the illustrative delivery"] -->|"Verify alternate copy at the declared path"| N["Supplied note and source position 6"]
  T["Ordinary return covers seminar advice and feasibility"] --> S["Assess D1 for seminar use"]
  T --> F["Compare selections, candidate records and supplier roles"]
  N -->|"Same-pair matches and tau parents. Five other pairs lack documented ancestry"| S
  N -->|"What the note records and leaves open under each selection"| F
  S -->|"One of six is documented coverage. D1 frequency is unsupported"| H["Scientific Leader judges seminar use"]
  S --> R["Distinct reviewer checks both parts of the original return"]
  F --> R
  R -->|"Advice on fulfillment"| C["Research coordinator judges completion"]
```

## Worked bounded change return

**Illustrative return for *Seminar draft correction, revision 3*, attempt S6-C1.** I received the [issued correction and pre-action materials](../../governance/templates/bounded_change_prompt.template.md#issued-assignment). I checked the note's stated Git blob and read the table and matching passage. In **Seminar correction materials**, the custodian's `reference/d1/draft.md` matched the entire initial `entrusted/seminar/draft.md`. The original sentence occurred once. I kept the intended wording from the assignment before action. I used the suggested single-line replacement because the unique line gave me a precise match and the full copy let me check the remainder. I reopened the entrusted copy and confirmed that line 5 alone was replaced, from the sentence beginning “One of the six pairs” to the intended wording shown in D2. The supplied note and D1 original were retained. The result is D2 of draft S6 at that same entrusted path.

The [note's row and association](../../../examples/drell-yan/README.md#read-the-distribution-and-trace-the-unusual-pair) identify source position 6, 31.6 GeV, through the saved vector and link both generated matches to tau parents. The note leaves five pairs unclassified here. I used that bounded interpretation for the replacement. I did not inspect additional sources, classify other pairs or calculate a frequency.

| Evidence | Reopen and compare |
| --- | --- |
| Received text and prior intent | [Revision 3 and its intended line](../../governance/templates/bounded_change_prompt.template.md#issued-assignment) |
| Before | D1 in [supplied pre-action materials](../../governance/templates/bounded_change_prompt.template.md#supplied-pre-action-materials) |
| After | D2 below, full result at `entrusted/seminar/draft.md` |
| Attempt | S6-C1 in this illustration: full D1 observed before replacement and full D2 reopened after it. Compare all changes and establish target identity before judging completion. |
| Choice of means | The unique line and full comparison justified using the suggestion. The issued grant also allowed an adequate equivalent from the outset. |

### D2, full resulting copy

Take only the following fence content, in UTF-8 without BOM and with LF after each line including the last. Keep it apart from the original. D2 is the result observed in this completed illustration of S6-C1. The [separate interrupted handoff](../../governance/templates/bounded_change_prompt.template.md#interrupted-handoff-for-a-read-only-colleague) identifies S6-C1 with its own dispatch and shows D1 at the custodian's reading. To judge that attempt, use evidence tied to the dispatch and the entrusted copy in that handoff.

```text
# Seminar slide S6

Use the notebook selection of events with exactly two reconstructed muons.

The note documents tau parents for the pair at source position 6. The other five pairs have no documented ancestry in the note, so one of six describes association coverage and leaves the frequency of tau ancestry undetermined.

Keep the illustrated masses in GeV and identify pairs by saved source position.
```

The analyst's account explains the chosen route and its evidence. A real effect requires observations on the designated copy from its own attempt. The [worked review](review_report.md#worked-bounded-change-review) compares that obligation with controlled alternatives and explains what to check when the return reports recovery or a new design choice.

## Worked continuation return

**Illustrative analyst's return for *Seminar draft continuation, revision 3*.** I opened the [issued comparison](../../governance/templates/continuation_prompt.template.md#issued-continuation) and its [supplied materials](../../governance/templates/continuation_prompt.template.md#assemble-the-supplied-materials). The coordinator's current assignment permitted comparison of the supplied records at the listed paths. The earlier handoff records what the custodian observed on the entrusted S6 copy. The accompanying correction, revision 3, identifies the intended replacement and the old grant. I used that assignment to identify the expected difference.

| Check | Observation and limit |
| --- | --- |
| Complete copy | In **Seminar correction materials**, the supplied `entrusted/seminar/draft.md` and `reference/d1/draft.md` each contain 246 bytes and agree throughout. I derived the expected 405-byte D2 in a read-only comparison by substituting the single intended line. The supplied entrusted copy shows D1 at the handoff reading. No later reading is supplied. |
| Same-pair scientific evidence | I verified that the supplied note matched the Git blob named in the version record and opened its selection and association passages. The 31.6 GeV pair is source position 6, first in ascending mass order. For the six pairs in the exact-two selection, the note attributes the position 6 matches to zero-based cell 32, tau parents to cell 34, and the explanation to cell 35. This is one documented association among six pairs, with five unclassified. The frequency inference remains unsupported. I reviewed the note's account of these records. |
| Attempt X and history | The dispatch requests S6-C1 on the designated copy. The handoff supplies no terminal or pending-state observation for X and no complete version history. The visible D1 is compatible with no change, an effect elsewhere, or an intervening change followed by reversal. It cannot settle attribution, pending activity, or stability. |

The last verified step was the full comparison of the supplied handoff copy. No read failed in this base illustration. I used the supplied note directly and did not test an alternate access route. The original notebook, logs, and other draft copies were outside this comparison. The earlier effect cases and scientific interpretation already serve this use under their established conditions.

Through this return I ask the coordinator to route two gaps to the custodian. Obtain a terminal or pending-state observation bound to X and an ordered history for the entrusted copy from before dispatch through the handoff, including writes and reversals if recorded. They answer separate questions. If later evidence confirms a reversal, obtain the operative custodian decision before recommending a future correction. A later D2 would need verified same-copy identity and order before replacing the handoff reading as the latest observation. Pending operation and attribution would still require their own evidence.

The comparison answers what the supplied materials support. Completing it leaves the earlier correction and current working state open. The Scientific Leader retains interpretation and counting. The designated coordinator judges fulfillment after the [independent worked judgment](review_report.md#worked-continuation-review), and the custodian controls the record and any later edit decision.
