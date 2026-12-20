# Prepare an assignment and assess the return

First decide whether to stop, plan or assign work. If a discussion or an adequate note answers the question, keep the conclusion and its limits. If the next contribution is still open, [plan it from the evidence and intended use](plan_research_work.md). Assign a chosen contribution when someone can help answer an open question or make a supported change you are authorized to request. You can request that change even when the evidence is already available. Use the [argument guide](develop_and_document_a_research_argument.md) for discussion and note development. Start with [how to find the effective local rule](../../capabilities/governance/contracts/authority_and_scope.md). Prepare the assignment [with an assistant](ask_an_assistant_to_prepare_a_task.md) or [manually](write_a_prompt_manually.md), then use the [same validation procedure](validate_a_prompt_before_execution.md). The [worked handoff](../../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment) shows the text to issue.

| Step | What to record |
| --- | --- |
| Prepare an assignment | State the question and the decision it serves. Identify the input and revision, assumptions, allowed effects, prohibited effects, expected result and evidence, and the condition that stops work. Name who can decide what follows. |
| Return the work | [Report what was done](complete_and_report_assigned_work.md), with the inputs and their versions. Identify the result and evidence. State which checks were performed, what was outside their coverage, and what remains open or could not be observed. |
| Review the return | [Compare what actually reached the recipient](review_returned_evidence.md) with the original return, evidence and permitted effects. Judge what advice is usable and which requested answers remain due. For an authorized requested change, reopen the designated changed version and compare before and after. Check any reported unexpected effect. Keep independent results usable and say what would change the judgment. |
| Decide | The person with the assigned authority records what they accept and what further work, if any, they authorize. |

A preparation assignment can succeed by identifying inputs and laying out a comparison. That evidence supports a judgment about the preparation. An executed comparison needs its own permitted effects, inputs, results and review.

Supported advice completes the consultation when it answers the whole request. An authorized request to edit an identified note also requires the actual edit and a before/after comparison. Reopen the designated version after an interruption before repeating any effect.

```mermaid
flowchart TD
 Q{"Would more work serve the question?"}
 Q -->|"Existing answer suffices"| S["Use the existing evidence and retain its limits"]
 Q -->|"Contribution undecided"| P["Use the planning guide"]
 Q -->|"Contribution chosen and assignment useful"| A["Prepare, validate and issue a bounded request"]
 A -->|"Return actual work and evidence"| R["Review against what arrived and which effects were permitted"]
 R -->|"Advise on usable evidence and remaining obligations"| D["Assigned person decides what to accept or authorize"]
```

The arrows represent handoffs. A successful reply or favorable review does not confer acceptance.
