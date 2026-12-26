# Prepare an assignment and assess the return

First decide whether to stop, plan or assign work. If a discussion or an adequate note answers the question, keep the conclusion and its limits. If the next contribution is still open, [plan it from the evidence and intended use](plan_research_work.md). Assign a chosen contribution when someone can help answer an open question or make a supported change you are authorized to request. You can request that change even when the evidence is already available. Use the [argument guide](develop_and_document_a_research_argument.md) for discussion and note development. Start with [how to find the effective local rule](../../capabilities/governance/contracts/authority_and_scope.md). Prepare the assignment [with an assistant](ask_an_assistant_to_prepare_a_task.md) or [manually](write_a_prompt_manually.md), then use the [same validation procedure](validate_a_prompt_before_execution.md). Choose the [note consultation](../../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment) for advice, the [bounded-change example](../../capabilities/governance/templates/bounded_change_prompt.template.md#issued-assignment) for an entrusted edit, or the [read-only continuation](../../capabilities/governance/templates/continuation_prompt.template.md#prepare-the-seminar-continuation) for a comparison after interruption. The note consultation includes the choices the analyst may face before returning advice, including when to suspend the whole assignment.

| Step | What to record |
| --- | --- |
| Prepare an assignment | State the question and the decision it serves. Identify the input and revision, scientific requirements, design, resources and permitted effects. State the expected evidence and stops. Retain useful suggestions and reasons while leaving the choice of adequate means open. Name who can decide what follows. |
| Return the work | [Report what was done](complete_and_report_assigned_work.md), with the inputs and their versions. Identify the result and evidence. After a setback, pursue useful and proportionate permitted checks, then report the decisive recovery or precise stop. Stop the entire assignment for an alternative to the agreed architecture or fundamental design. Preserve evidence and await the responsible decision. State which checks were performed, what was outside their coverage, and what remains open or could not be observed. |
| Review the return | [Compare what actually reached the recipient](review_returned_evidence.md) with the original return, evidence and permitted effects. Check whether supported advice answers the request. When the assignment requests and authorizes an edit, reopen the designated version and compare the full before and after copies. The [worked edit review](../../capabilities/research-documentation/templates/review_report.md#worked-bounded-change-review) shows how the same answer can accompany four different effects. A proposed sentence can answer a request for advice. An assigned edit stays open until the change is verified. In either case, check any reported unexpected effect. Judge choices against what the recipient could reasonably know, access and was allowed to do. Use the [argument guide](develop_and_document_a_research_argument.md#challenge-the-conclusion-and-complete-the-requested-work) to find where a missing answer was lost. Keep independent results usable and say what would change the judgment. |
| [Decide](record_decisions_and_supersessions.md) | The person with the assigned authority records what they accept and what further work, if any, they authorize. |

A preparation assignment can succeed by identifying inputs and laying out a comparison. That evidence supports a judgment about the preparation. An executed comparison needs its own permitted effects, inputs, results and review.

Open the original materials when a return appears incomplete. The review row gives the check for a missing answer, and the [completion procedure](complete_and_report_assigned_work.md) gives the check after an interruption. Reopen the designated version and the evidence for that attempt before considering a repeat. Practice this distinction with the [separate read-only handoff](../../capabilities/governance/templates/bounded_change_prompt.template.md#interrupted-handoff-for-a-read-only-colleague) when confirmation is missing.

When the current remit permits comparison, a read-only continuation can establish what was visible and what evidence the next decision needs. Start from the actual handoff and distinguish the copy at each reading from the earlier attempt and its possible effects. The example takes the same bounded request through manual and assisted preparation, a supplied comparison, and separate judgments about the evidence and the work due. [Seminar draft continuation, revision 3](../../capabilities/governance/templates/continuation_prompt.template.md)

```mermaid
flowchart TD
  Q{"Would more work serve the question?"}
  Q -->|"Existing answer suffices"| S["Use the existing evidence and retain its limits"]
  Q -->|"Contribution undecided"| P["Use the planning guide"]
  Q -->|"Contribution chosen and assignment useful"| A["Prepare, validate and issue a bounded request"]
  A -->|"Ordinary advice or a dependent gap"| B["Check supported advice and any gap against the received request"]
  A -->|"Authorized change requested"| E["Compare the complete original and resulting copies on the designated target"]
  A -->|"Read-only continuation requested"| O["Compare supplied observations and keep the earlier attempt and remaining decision distinct"]
  A -->|"Recipient identifies a new fundamental design alternative"| H["Suspend the entire assignment immediately and preserve verified work"]
  B --> R["Review evidence, obligations, choices and any reported unexpected effects"]
  E --> R
  O --> R
  H -->|"Return the choice through the authorized route"| K["Discuss and await the competent decision"]
  R -->|"Advise on usable evidence and remaining obligations"| D["Assigned person decides what to accept or authorize"]
```

The arrows represent handoffs. A successful reply or favorable review does not confer acceptance.

For a software assignment, [compare the entrusted change with the code actually used](develop_and_review_research_software.md#check-the-received-edition).
