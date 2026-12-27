# Why the argument stays together

**December 16 design context.** The original design note accompanies the research-argument manual later integrated via PR #9. A colleague must be able to reconstruct a conclusion and recognize an undone edit without private history. The candidate keeps each complete scientific argument in `examples/`, connects general guidance through `docs/`, and maps optional templates to populated passages. This avoids copies of the mass table and lets an adequate native note remain the operative record.

```mermaid
flowchart TD
 G["General guide and writing standard"] --> N["Complete example note"]
 T["Optional annotated forms"] --> N
 W["Workbook: version and conditions"] --> N
 P["Playbook: procedure"] --> G
```

Arrows are maintained routes, not multiple authoritative versions of the argument.

The strongest alternative is a group's adequate existing note plus direct access to the same guides and sources, with identical expertise, rights and reuse. That can preserve the same argument. Shared routes may make discovery and upkeep easier to organize, but an empirical savings claim needs comparable use through preparation, review, maintenance and resumption. Copying a note merely to demonstrate adoption would add upkeep without resolving a missing premise.

**Qualified design indication:** when a result recurs, link to the complete argument and retain only the premise the new decision needs. The source is the candidate's [one simulation table](../../../examples/drell-yan/README.md#source-selection-and-one-table) and [version/domain recovery comparison](../../../examples/minimum-and-domain/README.md#reopen-both-routes-after-an-interruption). This is an editorial rationale illustrated by the documents, not an observed productivity lesson or a new governance rule. Counterexample: an independent entry point loses an indispensable premise if it only points forward. Supply that premise beside its conclusion. Update this indication if a changed route or consumer makes the argument unavailable.

## Why clarify the discussion in the guides?

An earlier version of the [discussion](../../../examples/drell-yan/README.md#discussion-without-an-assignment) ended with “this sentence.” A reader could reasonably look for either a scientific observation or evidence of a completed edit. The [practical guide](../../../docs/how_to/develop_and_document_a_research_argument.md) prepares the reader for that choice. The [writing standard](../../../docs/explanation/research_oriented_writing.md#distinguish-an-observation-from-a-decision) explains it on the return trip.

The note now names both questions. A reader can check the physical explanation there and see why a requested edit needs evidence from the entrusted copy. The consultation, correction and continuation all use the note. Even a change to a single pronoun can leave every link working while the supplied file no longer matches the assigned version. When the note changes, check all three assignments and their materials together.

Local permissions and decisions have a different home, explained in [governance design](governance_design.md). The [maintenance guide](../../../docs/how_to/maintain_workbook_and_playbook.md) owns the procedure for keeping both notes and references usable.


## Why planning comes before assignment

The integrated argument and assignment guides can finish a discussion, explain an adequate note, or frame a known assignment. When the research group still needs to choose which investigation or contribution is useful, [the planning guide](../../../docs/how_to/plan_research_work.md) helps a reader recover the decision and the reasons for the order. Someone with a complete native plan can go directly to the guide they need. Use the optional aid when it helps explain a relationship the plan still leaves implicit. Allow time to fill it in and keep it current.

In the [filled revision](../../../docs/how_to/plan_research_work.md#worked-plan-one-candidate-two-recipients), the same missing demonstration affects two recipients differently. A local configuration that uses assisted discovery needs evidence for that capability. The simulated-pair transfer holds the evidence fixed and changes the intended use. Both cases let the reader test an assistant's advice against the material used to reach it.

The [read-only extract](../../../docs/how_to/plan_research_work.md#read-only-contribution-assess-association-availability) holds the requested advice fixed while access changes. Suppose the notebook becomes accessible while the request still asks for advice from the supplied note. The recipient can give the same advice about the one documented association and the missing evidence. If the group separately assigns and permits inspection, a reader with access follows the reconstructed muons to their generated matches and then to their parents, and reports the documented links and gaps. The Scientific Leader still decides the study's scope and what to count. Keep these conditions with any summary of the extract so a reader can recover what they may do next.

```mermaid
flowchart TD
 Q{"Does the existing plan resolve the next choice?"}
 Q -->|"Yes, assignment needed"| A["Use the short assignment guide"]
 A -->|"For note-based advice"| V["Reopen task, return and review together"]
 Q -->|"Yes, no assignment needed"| K["Use the existing plan"]
 Q -->|"Choice open"| P["Use the planning guide to compare evidence by use"]
 P --> B["Use the examples to challenge order and scope"]
```

The planning route serves the choice before delegation. Existing assignments and their approvals retain their scope. Observed uptake, learning, or savings would require comparative evidence. If a route or later edition changes a relationship a reader needs, the documentation maintainer reopens the claim and any affected reference. The [short guide](../../../docs/how_to/prepare_and_review_research_work.md) is the direct route for a chosen assignment.

## Why keep the issued assignment beside the review

A group can use its complete native instructions and the planning extract with the supplied note. That direct consultation can be sufficient for a single question. The contribution later integrated in PR #11 made both authoring routes, their issued wording and the review evidence recoverable for a group that needs a repeatable handoff. The [worked assignment](../../../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment) preserves the question about possible records and their suppliers. The [worked review](../../../capabilities/research-documentation/templates/review_report.md#worked-review) tests whether the resulting return lets a researcher use a sound objection even when part of the assignment remains open.

The documentation maintainer owns these links and the [contribution reference](../references/documentation_contributions.md#research-assignments-and-review). The integrated contribution extended the short guide's outline with a complete assignment, return and review. The earlier local autonomy candidate used the same plan and note. Accepted consultation revision 4 gives the reason for suggesting the in-place link and allows immediate use of a verified supplied copy. Revision 6, now accepted for local documentary use, keeps that choice and makes the immediate whole-assignment stop visible in the issue when the analyst identifies a new fundamental design alternative. For a local pause, the return tells the next colleague where verification stopped. A verified direct copy remains adequate under equivalent access and rights. Static comparisons can establish which route was usable in a controlled copy. Judging recovery in an actual attempt requires evidence of the recipient's choice. The maintainer can reopen the Markdown and supplied note directly under equivalent access and permissions. Hosted navigation, assisted discovery and measured use remain separate checks.

```mermaid
flowchart TD
  P["Plan and note remain the source"] -->|"Chosen consultation needs handoff"| T["Complete issued assignment"]
  T -->|"Compare the issued obligations with the return and note"| R["Review support, obligations and reported recovery"]
  P -->|"Adequate direct consultation"| D["Use the existing material"]
```

## When the reader changes

A complete note can already explain why a result holds. Copying it into another form adds a second version to maintain. Yet the [supplier example](../../../capabilities/research-documentation/templates/review_report.md#if-the-answer-about-suppliers-is-missing) shows why a colleague's account matters. The same explanation survives whether a summary dropped the answer or the analyst never supplied it. Only comparison with the received question and original response tells us whom to ask.

In the [mixed handoff](../../../capabilities/research-documentation/templates/handoff.template.md#mixed-response), a reader who loses access can still cite a qualified earlier check. If nobody ever established the association, there is no such finding to cite. Keep the original and request the smallest missing comparison. The documentation maintainer should revisit this lesson if the examples or access conditions change.

## Why separate the language examples?

A colleague investigating a divisor can check every observation without a compiler. A colleague checking units can challenge both display choices without an interpreter. Sharing a data file would make each result harder to isolate and would require a separate agreement on transfer.

| Keep together | Keep separate |
| --- | --- |
| [Common criteria](../../../capabilities/governance/software_quality.md) and the reasons for requiring evidence at the receiver | [Independent exercises](../../../capabilities/governance/examples/software_quality/README.md) and the observations for each source edition |

The documentation maintainer should revisit this split if the intended use changes. The [contribution record](../references/documentation_contributions.md#research-software) identifies the current limits.

## Why match by request?

A reader can [reverse the rows](../../../capabilities/governance/examples/contribution_lifecycle/README.md#match-the-observations) without changing either answer. Swapping the populations instead keeps the same totals and loses both answers. Keep the population with its variance and check the requested quantity at display.

| Available evidence | Remaining limit |
| --- | --- |
| Separate runs with matching quantities | A recipient still needs evidence of the actual connection. |

This choice preserves independent exercises. Revisit the [reference](../references/documentation_contributions.md#contribution-review-and-integration) if the programs begin exchanging records.

A developer can stop after checking the population calculation. An integrator needs to know what the selected reader displays. The [handoff in the development guide](../../../docs/how_to/develop_and_review_research_software.md#check-the-received-edition) leads to that check and keeps the derivation beside the alternative prediction. Linking back from the exercise lets a maintainer revise the assumptions in one place.

In the [Lab exercise](../../../capabilities/governance/examples/contribution_lifecycle/README.md#two-repositories), the reader can predict the display as soon as the transcription rule is clear. Asking then keeps recovery instructions out of the first comparison. If an assignment needs a line found only in an answer, a colleague cannot reconstruct the starting copy independently. When the example changes, the documentation maintainer should check each packet with the answers removed.

## Why follow both links?

In the [Harbor exercise](../../../capabilities/adoption/examples/existing-repositories.md), both index links open before the edit. The repeated path already reveals the duplicate. Following each index shows which action a colleague can actually carry out. Keeping the broken page among labeled inputs lets a colleague reproduce the fault. The [shared guide](../../../capabilities/adoption/guide.md) defines the repair method for both readers and agents. When the skill changes, compare its instructions with the guide to detect any divergence. The documentation maintainer should revisit this choice if the layout, edition or agent delivery changes. See the [edition record](../references/documentation_contributions.md#connecting-a-lykeion).
