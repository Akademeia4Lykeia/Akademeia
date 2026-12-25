# Plan and revise research work with AI

An argument explains what the evidence supports. A plan helps you choose what to investigate next, who can use the result, and which decisions depend on it. Start by asking what someone needs to decide and what evidence would let them decide it. A passage that explains one observation may leave a question about an entire population open.

Start with the objective, the best available argument or note, and the previous decisions that still apply. Use the note directly if it answers the question under the conditions that matter. A discussion can also end with a supported answer, evidence against an explanation, or a precise open question. Keep what a later reader will need. A research note can include the plan alongside the argument. Use the [optional annotated plan](../../capabilities/governance/templates/research_work_plan.template.md) if it helps you see what the note still needs to explain.

You can ask an AI assistant to propose alternatives or question the order of the work before assigning anything. Give it the relevant passages and versions, explain what it can access, and ask what observation would change its advice. Check which evidence it actually used. A research actor carries a continuing question or remit. A person may serve in several roles within it. An AI agent works on a particular request with the context, tools, and permissions available then. The [roles page](../explanation/roles_and_authority.md) and [responsibility catalog](../architecture.md#4-people-research-actors-and-ai-agents) explain who can decide, do, review, or accept work. What matters as you plan is which responsibility each decision calls for. A different title or a fresh AI session alone cannot establish independent review.

```mermaid
flowchart TD
 Q["Question, intended use, existing argument"] --> E{"Evidence sufficient for this use?"}
 E -->|"Yes"| S["Retain the answer and its conditions"]
 E -->|"Open issue worth pursuing"| P["Choose and order a useful contribution"]
 E -->|"No justified next investigation"| T["Record why work stops or what remains open"]
 P --> B{"Inputs, requested work, and permission clear?"}
 B -->|"Yes"| A["Prepare the chosen assignment if needed"]
 B -->|"Missing premise"| C["Keep the dependent action open"]
 C --> R["Revise when the premise changes"]
 A --> R
```

Each branch applies to a specified use. Discussion with an assistant is optional. Advice can sharpen a plan before anyone receives an assignment. The [manual index](../index.md) also routes to the argument guide and the short assignment guide.

## Choose an investigation worth doing

Start with what you expected, what you observed, the source and edition, and the decision you still face. Show an assistant that material and ask, “What is the strongest competing explanation, and what would we observe differently if it were right?” When two explanations predict the same observation, keep what the observation supports in common and look for evidence that distinguishes them.

Suppose a pair of muons has an unusually low invariant mass. An assistant suggests calculating the mass in two ways to find out where the muons came from. The [derivation](../../examples/drell-yan/README.md#the-observable-and-its-derivation) shows that both calculations use the same two reconstructed muons. If the muons came from tau decays, both calculations would omit the neutrinos from those decays. Agreement checks the calculation of the reconstructed mass. It cannot tell you whether the muons came from tau decays.

An incorrect pairing or a reconstruction problem could also yield a low mass. Give the assistant the simulation note and ask, “Which records trace the origin of these two muons?” In the [record for this pair](../../examples/drell-yan/README.md#read-the-distribution-and-trace-the-unusual-pair), each reconstructed muon has a generated match whose parent is a tau. Those links support the decay explanation for this pair. Other questions about reconstruction remain open.

Use the [common decision method](../../capabilities/governance/decision_method.md#choose-a-check-that-can-answer-the-question) to decide which checks can answer the question. An earlier check may already provide the evidence you need if its conditions still apply. A complete research note may do the same. Compare methods that could support the same decision, holding access, permissions, expertise, and opportunities for reuse constant. Consider dependencies, preparation and review effort, resources, elapsed time, risk, upkeep, and what it would take to recover the work. Propose a new check when it can resolve a material uncertainty or provide a usable result at an acceptable cost. The Scientific Leader judges the method and interpretation within the assigned remit. The Project Leader uses that judgment to set priorities. Keep the source, the reason for choosing or deferring a check, and the alternatives still open.

```mermaid
flowchart TD
 Q["Objective, observation and feasible rivals"] --> D{"Would the check distinguish the rivals?"}
 D -->|"Same prediction"| L["Record common conclusion and missing distinction"]
 D -->|"Distinct predictions"| C["Compare adequate checks for the same use"]
 C --> E{"Qualified evidence already sufficient?"}
 E -->|"Yes"| R["Reuse and retain conditions"]
 E -->|"No, feasible and worth it"| I["Propose the check to the responsible people"]
 E -->|"No viable check now"| O["Keep a precise open question"]
```

To claim that a method saves time, compare real uses with equivalent results and record the time and resources spent preparing, reviewing, maintaining, and resuming the work. To claim that readers learned the method, check whether they can apply it to a comparable new decision and explain what evidence would change their answer.

## Order contributions by what their recipients need

For each recipient, identify the decision, the evidence already in hand, and the work still in progress. A result needs to come first only if the next inference, action, or commitment depends on it. A delay can disrupt a schedule without changing that dependency. If a source is inaccessible, ask its custodian about access.

Give an assistant the commitments and the configuration in use. Ask it to consider two recipients who lack the same result. “What can each still decide? Which passage tells you what has to wait?” If the assistant suggests postponing all work, check the [worked plan](#worked-plan-one-candidate-two-recipients). The release maintainer needs the promised demonstration of assisted discovery. An editor who opens the files directly can check that route without it.

The Project Leader can use these dependencies to order the work. Before combining results, check that they refer to the objects, configurations, selections, and units the combined conclusion requires. Two completed checks can each be sound and still answer different questions. Separate work when it yields a result someone can use on its own, transfers responsibility, or can proceed with independent inputs and evidence. Keep internal checks with the decision they support. Record what the next recipient can do with each result and what they still need.

```mermaid
flowchart TD
 R["Set aside the same result for both recipients"] --> C{"Does this recipient need it to decide?"}
 C -->|"Yes"| W["Defer the decision and identify the evidence needed"]
 C -->|"No"| I["Continue the independent contribution"]
 I -->|"If results are combined"| J["Check that inputs and results are compatible"]
 W --> P["Retain the obligation and its owner"]
```

The branches are assessed per recipient. A local check can proceed while a promised release demonstration stays due.

## Decide what can be entrusted now

What decision will this work inform? You can ask someone to compare the available evidence and identify gaps if they have the sources and permission to do so. That comparison can help the Scientific Leader choose a method. Work that depends on the choice must wait.

Give a colleague or an AI assistant just the extract the recipient would receive. Ask, “Who needs your answer and why now? Which sources can you use? What have you been asked and authorized to do? What would your answer establish?” Compare the reply with your plan. If the reader has to guess, supply the missing information or name the person who can settle the open question.

Suppose the assistant offers to count cases from a saved list. Check whether the Scientific Leader has chosen the population and the unit of counting. In the [read-only contribution](#read-only-contribution-assess-association-availability), both choices are open. The recipient can still advise on the evidence needed for a feasibility comparison.

If you decide to assign the work, identify the sources and versions the recipient will receive. State what you are asking for and what the responsible authority permits. Access alone creates no obligation to inspect a source. Explain what evidence the recipient should return and when to stop for someone else's decision.

The Project Leader sets the priority. A Research Driver carries out assigned work, a Research Auditor advises on the evidence, and a designated Research coordinator may accept completion. Once you know what to assign, use the [short assignment and review guide](prepare_and_review_research_work.md). If expected proof is absent later, use the [argument guide's check of what was delivered](develop_and_document_a_research_argument.md#challenge-the-conclusion-and-complete-the-requested-work) to determine whether it was requested or whether the need was lost before assignment.

```mermaid
flowchart TD
 E["Recipient gets the actual extract and accessible sources"] --> Q{"Can they recover decision, scope and proof?"}
 Q -->|"Yes, within current authority"| A["Use directly or prepare the chosen assignment"]
 Q -->|"Method open, comparison possible within permission"| F["Prepare feasibility advice. The Scientific Leader still chooses the method"]
 Q -->|"A decisive premise or permission is missing"| W["Leave dependent action open and locate its owner"]
```

A reader can say which contribution is ready even when a broader implementation is premature. Review the return against the allowed action and evidence actually requested.

## Revise the plan when one premise changes

Reopen the effective plan, its supporting evidence and the current state. Give a fresh assistant those materials and the actual change. Ask, “Which alternative becomes plausible, what premise changed, and which conclusions survive?” If it repeats earlier advice about an independent local check, compare the adopted configuration with the configuration it saw. A capability used now can make its demonstration necessary for the dependent local conclusion. Earlier evidence retains its declared scope.

Record the previous conclusion, the new evidence, the reason for any change, and the first action the evidence supports. When a credible association conflicts with an interpretation of the same object, the Scientific Leader reopens that interpretation. With partial evidence, keep the independently supported conclusions and name the missing proof. When the evidence leaves a question unresolved, identify the observation or decision that could settle it. If access is lost after a qualified review, retain the historical finding at its established scope and say that direct inspection is currently unavailable. With authorization, update the maintained result and the references that depend on the revised conclusion. Keep the earlier evidence with its original version.

```mermaid
flowchart TD
 P["Effective plan and qualified evidence"] --> C["Compare the changed premise with the one used"]
 C --> K["Keep conclusions that retain support"]
 C --> R["Reopen only dependent conclusions"]
 R --> E["Record versions, results, limits, and next action with its owner"]
 K --> E
```

Give the next colleague or AI session the actual inputs and versions, the previous decision, and the reason it changed. After an interruption, check the relevant output or state before repeating an action. A missing response leaves the effect uncertain.

## Worked plan: one candidate, two recipients

This is an illustrative Akademeia project. Its promises, configurations and records are hypothetical. No environment support, deployment or release is established here.

The Project Leader wants two decisions for candidate C. A local editor needs to decide whether the supplied guide and template can be followed in a local folder. A release maintainer needs to decide whether all promised environments and modes have evidence on C. In this illustration, the adopted scope promises a local file route and an assisted discovery route in a second environment. The candidate C, source edition, user access and other sufficient demonstrations stay fixed. The link map and local files are available. The second-environment discovery demonstration is missing.

| Plan state | Local editor's effective configuration and evidence | Local decision and handoff | Release maintainer's decision and handoff |
| --- | --- | --- | --- |
| Before | Configuration A opens files directly. The promised discovery demonstration is missing. | The Project Leader proposes to defer the local route check until every demonstration arrives. | Keep the release decision open. The commitment still requires the discovery demonstration on C. |
| After confirming what A uses | The adopted configuration still opens the supplied local files directly. Both release promises still apply. | The Project Leader revises the order. The Research Driver can inspect the local route now. Give the editor C, configuration A, the accessible files and link map, and the findings once the check is complete, with their scope limited to A. | Give the maintainer C, both commitments, the evidence available, and the gap. The release decision waits for the demonstration and a check that the combined results cover the promised uses. |
| If the local configuration changes to B | Configuration B resolves the template through assisted discovery. The candidate and available evidence are the same. | The findings about A still apply to A. A conclusion about B needs evidence that discovery works on C in B. | The promised discovery demonstration is still due. Confirm candidate, configuration, and intended use before combining results. |

The Research Driver gives the assistant the commitments, the two intended uses, the missing demonstration, and configuration A. The Project Leader asks what each recipient can still decide without that demonstration. The assistant suggests inspecting the local route now and keeping the release decision open. The Project Leader checks “open the supplied local files” against the adopted configuration and checks the promise against the release commitments. The leader accepts the suggested order while continuing to use A. If the project adopts B and the assistant repeats its advice without qualification, the leader rejects it as a conclusion about B. “Resolve the template through assisted discovery” names the capability that the local evidence now needs to cover.

The Technical Leader judges whether the proof covers each configuration. The Research Driver records which route was inspected and returns a supported result, a specific failure, a partial result with the missing evidence, or an unresolved result with a way to check it. The person with release authority evaluates the combined evidence. Only the authority responsible for the promise can revise it. With C and A, the next step is to check the local route. If B is adopted, identify the missing discovery proof and ask its owner how to obtain it within the assigned permissions.

```mermaid
flowchart TD
 C["Same candidate, missing discovery demonstration, other evidence sufficient"] --> A["Existing A opens files directly"]
 C --> B["If B is adopted, local use requires discovery"]
 C --> R["Release promises discovery evidence"]
 A --> L["Local route check can proceed"]
 B --> W["Local B conclusion waits"]
 R --> S["Release decision waits for promised proof"]
```

The two local branches keep the editor's use fixed and compare configurations. The release branch shows a different use of the same evidence. Next, keep the evidence fixed and change the question a scientist asks of it.

## Worked transfer: one pair or a frequency study

The [simulation note's selection and table](../../examples/drell-yan/README.md#source-selection-and-one-table) document Coffea v2026.11.0, commit `916a378e727d54b878da3a3696e2b89d0b54d0fd`. The note reports saved outputs from `binder/nanoevents.ipynb` using zero-based cells. Cell 29 selects events with exactly two reconstructed muons and no explicit charge cut. Six events give six pairs in source order. [Position 6](../../examples/drell-yan/README.md#pair-6) displays 31.6 GeV and comes first by ascending mass. This position locates the entry in the saved vector. An event ID would require a separate record. Cells 29 and 30 agree at displayed precision because they sum the same reconstructed muons in two ways. Both omit decay neutrinos, so their agreement leaves that omission and the ancestry of the muons untested.

For a seminar about this pair, the saved association is the useful check. Cell 32 follows the matched generated muons and cell 34 follows those muons to their tau parents. Cell 35 gives the authors' explanation involving neutrinos. The [note's association passage](../../examples/drell-yan/README.md#read-the-distribution-and-trace-the-unusual-pair) says only this pair's parentage was examined. The Scientific Leader can judge the seminar explanation within that scope. If the parent record turns out to refer to another pair, the Scientific Leader should withdraw the attribution for position 6 while keeping the reconstructed values. If access alone is lost after a qualified review, cite the earlier finding at its established scope and flag that it cannot be inspected directly now.

Keep the saved evidence and change the question to how often the association occurs. One examined pair with a positive association leaves the fraction among the six pairs unknown. The Develop guide at the same Coffea edition, `docs/source/getting_started/develop.md` lines 149–151, builds all opposite-charge pairs. An illustrative event with three muons of charges +, +, − gives two such pairs and fails the exact-two selection. The Scientific Leader needs to settle the population, counting unit, denominator, required association coverage, and treatment of unresolved associations. The leader can authorize a feasibility comparison while those choices remain open. That comparison can say what evidence exists for each selection and what the study would still need.

```mermaid
flowchart TD
 E["Same saved masses and single examined association"] --> S["Seminar: explain source position 6"]
 E --> F["Frequency study: population and coverage open"]
 S --> P["Use same-pair links within their scope"]
 F --> C["If authorized, compare available evidence. The Scientific Leader still chooses what to count"]
```

The change of use changes what evidence is sufficient. The note and its cited originals are distinct sources. This worked transfer relies on the supplied note's account of saved evidence.

### Read-only contribution: assess association availability

**Decision and request.** The Scientific Leader wants to know what evidence is available for a feasibility comparison before anyone undertakes a frequency study. Read the supplied note and advise which pairs have documented links to generated muons and parents, and what evidence is still needed under each selection. Stop at qualified advice from the note. A separate request with permission and access would be needed to inspect original outputs.

**Material you receive.** Read the [simulation note](../../examples/drell-yan/README.md), Akademeia commit `cf667f232c7b79f25a61c5a5163c96b2af54a8ae`, path `examples/drell-yan/README.md`, Git blob `35c53ffd8bfc91479e61826a10d48d1d3cb42ccf`. Use its [source and selection](../../examples/drell-yan/README.md#source-selection-and-one-table), [row for source position 6](../../examples/drell-yan/README.md#pair-6), [association passage](../../examples/drell-yan/README.md#read-the-distribution-and-trace-the-unusual-pair), and [events or pairs comparison](../../examples/drell-yan/README.md#a-technical-variant-events-or-pairs). The note records six reconstructed masses and says, “No other pair's parentage is inspected here.” It reports saved outputs. The originals are Coffea v2026.11.0 at `916a378e727d54b878da3a3696e2b89d0b54d0fd`, `binder/nanoevents.ipynb` cells 29, 30, 32, 34, and 35 (zero-based), and `docs/source/getting_started/develop.md` lines 149–151. The supplied material gives access to the note.

**Return.** For the exact-two selection, the note identifies six pairs by source order and follows both muons to their generated matches and parents only for position 6. For each selection, distinguish what the note establishes about membership and event or pair identity from what it establishes about matches and parents. For the all-opposite-charge selection, the procedure describes which pairs qualify. A feasibility comparison would still need identifiable output membership, matches, and parents for that selection. Say which saved original records could link each reconstructed muon in the identified pair to its generated match and parent, and who could provide those records. An assigned inspection would report which links and coverage the originals actually document and which are missing. Cite the passages supporting the advice and name the evidence you lack. Leave the population, counting unit, denominator, required coverage, and treatment of unresolved cases to the Scientific Leader.

```mermaid
flowchart TD
 N["Supplied note records six masses"] --> P["Parentage examined only for position 6"]
 P --> A["Give advice from the note and name missing evidence"]
 A --> L["Scientific Leader decides scope and counting method"]
 P -->|"Separate inspection of original records"| G{"Does the reader have the assignment, permission, and access?"}
 G -->|"All three"| O["Trace each reconstructed muon to its generated match and then to the parent"]
 O --> E["Report the documented links and any gaps"]
 E --> L
```

“The group explained the last observation” could describe a check of just that observation or a check of all six that found one positive association. The note's sentence about parentage distinguishes those histories. If access to originals later becomes available while the request stays the same, the reader can still finish with the same advice. The Scientific Leader still owns the choices for a frequency study.
