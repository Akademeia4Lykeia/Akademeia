# Develop and document a research argument

A colleague asks whether a source supports a sentence in a draft. You can compare the sentence with the cited evidence yourself or ask an AI agent, software acting on instructions with actual tools and context, to help. **A reasoned opinion can complete a request for advice. If the group requests and authorizes an edit to an identified draft, that opinion leaves the edit undone.** Check the designated draft before and after the work, and preserve the separate human decision about using it.

Akademeia supplies this shared method, the [scientific writing standard](../explanation/research_oriented_writing.md), optional [documentation templates](../../capabilities/research-documentation/README.md) and a [short delegation guide](prepare_and_review_research_work.md). A **Lykeion**, plural **Lykeia**, is the research environment a person or group creates by adapting this infrastructure. The group chooses source versions, access, permissions and decision makers. This candidate provides documents and examples. Prompt preparation can organize a request, an assignment template can state its bounds, and a skill can package and help find resources in a compatible environment. None grants effects. No discovery through a skill is demonstrated here.

```mermaid
flowchart TD
 Q["Claim and requested outcome"] --> R{"Advice or edit requested?"}
 R -->|"Advice, with or without edit permission"| O["Completed advice: reasoned reply, evidence and limits"]
 R -->|"Edit requested and authorized"| E["Completed edit: inspect designated draft, change and verify"]
 R -->|"Edit requested, permission missing"| P["Report finding if permitted, identify authorizer, leave edit pending"]
 O --> H["Human evaluates within assigned authority"]
 E --> H
```

Advice is complete with a reasoned reply and its evidence and limits, whether the claim is supported, refuted or unresolved. A requested, authorized edit is complete only after the designated draft is changed and verified before and after. If that same edit lacks permission, it remains pending with the authorizer identified and findings reported only as permitted. These are two completed outcomes and one permission-pending outcome. Human acceptance remains separate.

## Start with a new question or an adequate note

Identify the reader, question and decision. Read the complete relevant note and its modules when one exists. Keep its competent location. A new discussion needs no task or template merely to be useful. Record what is observed, what is hypothesized and which contrary account remains feasible. Ask what missing premise would distinguish them. Use the [discussion](../../examples/drell-yan/README.md#discussion-without-an-assignment) to see a question conclude without delegation.

```mermaid
flowchart TD
 Q["Research question"] --> N{"Adequate existing note?"}
 N -->|"Yes"| U["Read and use the adequate note without requiring an edit"]
 N -->|"No"| D["Examine evidence in discussion, create a note only if needed"]
 U --> C["Compare claim with its evidence"]
 D --> C
```

A discussion may conclude without a draft, note or assignment. Directly supplied files suffice for inspection. A skill can help discover them, but availability or reading does not establish that discovery occurred. These alternatives hold competence, rights and reuse fixed. A good native note plus these directly supplied files may suffice. Shared packaging adds maintained routes and update responsibilities. Savings require comparable observations of preparation, review, upkeep and resumption.

## Establish usable originals and the method

Identify the actual source and edition, inspect the supporting passage and retain content or an immutable accessible locator. A link to an unread original permits attribution only to what you actually read. A readable list without the association your claim needs is insufficient evidence. The custodian can resolve access. The holder of provenance or another relevant passage can supply missing observations. A scientific decision maker can choose an assumption within remit, but cannot create an unobserved fact by authority. Compare the claim, selected object, conditions and actual passage: the source may support, refute or leave the claim unresolved. Use the [decision method](../../capabilities/governance/decision_method.md) to choose the check.

Define objects, quantities and method before interpreting results. An empirical attribution needs an association between the observation and its producer or origin. A proof needs the step where its domain or assumption is used. An output contract needs the recipient to know how many results one input produces and what is counted. An empirical note connects selection to observation and inference. A theoretical note states domain and proof. A technical note states input and output contracts, multiplicity, consumers and alternatives. The [simulation note](../../examples/drell-yan/README.md) and [domain note](../../examples/minimum-and-domain/README.md) develop those variants.

```mermaid
flowchart TD
 S["Source and edition"] --> A{"Readable and sufficient?"}
 A -->|"Not readable"| C["Ask custodian for access"]
 A -->|"Readable, missing premise"| P["Identify necessary source or scientific choice"]
 A -->|"Sufficient"| M["Apply the stated method"]
```

Only the dependent inference waits. An already reviewed result can remain attributed within its old scope while direct verification is unavailable.

## Challenge the conclusion and complete the requested work

Compare the strongest alternative with the same inputs, access, competence and permissions. In an illustrative comparison, a skill may help an agent find this guide. Giving it the same files directly still permits source review. Only an observed discovery supports the discovery claim. Now hold the evidence, draft, advice, technical access and reporting authority fixed. With advice requested, a reasoned reply can complete the request whether edit permission is absent or present. Permission alone creates no request to edit. Change only the request to an edit of this draft while retaining permission: the same reply leaves the edit undone, so inspect the designated draft before and after the authorized change. Remove only edit permission from that same request: the edit remains pending. Report the finding only within reporting authority and identify who can authorize the edit. Technical access alone grants neither editing permission nor scientific acceptance.

Suppose the material you received contains a plan or report and a downstream result is absent. Reopen the assignment actually delivered and the original return before judging who owes the proof. If the delivered request required the result, look for the original output or qualified existing proof. Ask its producer what ran or stopped and what evidence survives. If the request was for preparation, check whether the comparison was adequately prepared. Trace any lost downstream need through the assignment to the scientific note and effective plan, and ask their authors where the requirement dropped out or remains undecided. If receipt is uncertain, leave attribution open while recovering the delivered version. Use the [planning guide](plan_research_work.md#decide-what-can-be-entrusted-now) when the contribution itself needs reconsideration.

For an apparent missing edit after an interruption, match the target version and attempt to the requested effect. Inspect the actual passage and any relevant index or return. Reuse a verified change. A verified absence still requires current authority for the effect. Keep an uncertain edit paused while reconciling its state and preserve independent work.

```mermaid
flowchart TD
 Q["Disputed claim about identified object"] --> J{"What does the actual evidence warrant?"}
 J -->|"Support"| S["State supported claim and scope"]
 J -->|"Refutation"| F["Reject affected claim, retain independent observations"]
 J -->|"Unresolved"| U["Name missing premise and resolver"]
 S --> O["Challenge strongest objection, retain what survives"]
 F --> O
 U --> O
 O --> P{"What did the group request?"}
 P -->|"Advice"| R["Return reasoned opinion and limits"]
 P -->|"Edit requested and authorized"| D["Compare designated draft before and after"]
 P -->|"Edit requested, permission missing"| A["Leave edit pending, name authorizer"]
 D --> V["Verify requested effect and dependent summaries"]
 Q -->|"Expected proof absent"| B{"What did the recipient actually receive?"}
 B -->|"Result requested"| X["Recover original return or producer evidence"]
 B -->|"Preparation requested"| Y["Judge preparation and trace missing downstream need"]
 B -->|"Receipt uncertain"| Z["Recover delivery and defer attribution"]
 D -->|"Interrupted"| I["Match target and attempt, inspect actual effect"]
 I -->|"Verified present"| V
 I -->|"Verified absent"| K["Recheck authority for the remaining edit"]
 I -->|"Uncertain"| U1["Pause repetition until reconciled"]
 R --> H["Separate competent acceptance"]
 V --> H
```

For the same plot with verified provenance, a log reporting X supports attribution to X, Y as the sole sample refutes it, and no sample information leaves it open absent other evidence. Allowing edits alone leaves an advice request unchanged. If an edit is requested, removing only edit permission leaves it pending, while findings remain reportable within reporting authority.

Read the integrated note without forward pointers, then separately for American English, terminology, signs, units, formulas and links. Bring an indispensable premise forward. A null or adverse conclusion is useful when its evidence is explicit. Review by the author remains distinct from independent review.

## Preserve the conclusion and resume

Record source version, note revision, status, decisions, limits and the evidence that would reopen them. Update dependent summaries and the workbook reference together when authorized. Before resuming an interrupted edit, inspect the note, index and actual effects. Do not repeat an uncertain operation. Reconcile mismatched references without promoting the latest draft automatically. The [continuity explanation](../explanation/continuity_and_reusable_knowledge.md) and [maintenance guide](maintain_workbook_and_playbook.md) show this recovery.

```mermaid
flowchart TD
 I["Interrupted work"] --> R["Read note, version, status and index"]
 R --> T["Compare actual target passage with requested effect"]
 T --> G{"Effect established?"}
 G -->|"Present and verified"| C["Reuse completed effect, continue only remaining work"]
 G -->|"Verified absent"| B["Check current authority before remaining action"]
 G -->|"Uncertain"| U["Reconcile before repetition"]
 C --> K["Keep reasons and remaining boundary"]
 B --> K
 U --> K
```

Stop only the part needing a new scientific choice, permission or missing evidence. Keep unaffected results. Matching version and index labels can coexist with an unchanged target sentence. Compare the passage itself with the requested effect. Completion means the requested work is present and checked. Review, scientific acceptance, integration and publication remain distinguishable decisions.
