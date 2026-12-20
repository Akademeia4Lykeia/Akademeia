# Adopt a local prompt contract

A group can adapt this template as its own `TASK.md` or use equivalent native instructions. Decide which source governs assignments and how a recipient verifies its edition. A prompt tells the recipient what work to do within that authority. These six sections describe responsibilities for the contract. An individual assignment may express them in ordinary prose in the order a reader needs.

| For this concern | Open the relevant contract part |
| --- | --- |
| Who decides and what work is due | Source and authority, then the core assignment |
| How work is handed over | Conditional clauses, delivery, configuration and handoffs |
| How the result can inform a decision | Verification and return |

## Source and authority

Identify the effective local rule, its edition and the authority for the affected object. Name who can authorize the requested effects, address missing access and make remaining decisions. If different views disagree, the readable mandate interpreted under the effective local rule controls the requested work. Ask the responsible person to resolve a material conflict before the affected step.

| Basis | Use |
| --- | --- |
| Effective rule | Determines who may authorize and decide |
| Readable mandate | States the work and relevant bounds |
| Summary, diagram or technical fields | Helps a reader or a selected control apply that mandate |

## Core assignment

State what the work will help its reader decide. If the same bounded contribution serves more than one decision, describe each intended use. Identify the question, sources and revisions, allowed and prohibited effects, expected return and stopping point. Preserve the substance of the contribution when preparing the prompt manually or with assistance. Describe the decisive test for this assignment and link the [shared rules for reviewing evidence](../contracts/review_and_evidence.md).

| Carry forward | Test |
| --- | --- |
| Decision and material | A reader can identify each intended use, its source and the usable edition |
| Return and boundaries | A reader knows which evidence and effects are due, and where authority ends |

## Conditional clauses

Include repository, installation and transfer details when the assignment uses them. Apply the effective [stop rules](../contracts/autonomy_and_blocker_classification.md) to the dependent work. Where profile policy applies, an observed model mismatch, fallback or switch stops the affected attempt. Unavailable observation limits attribution unless exact profile evidence is required for the decision. Add orchestration or production requirements only when the work and local rules call for them.

| Work condition | Consequence |
| --- | --- |
| Repository or tool changes are requested | Identify the target and the permissions and current checks those effects require |
| A stop condition applies | Resolve the deciding fact or preserve the usable partial result |
| Plain direct reading is sufficient | The readable mandate can cover the whole task |

## Delivery and configuration

Identify the task and revision. Keep run configuration outside the reusable task bytes when the project uses separate configuration. A transfer, if used, identifies the delivery. An attempt identifies what happened with a recipient, actual inputs and configuration. Record the outcome from evidence after work. Keep the original received version available when delivery matters.

| Identity | Records |
| --- | --- |
| Task and revision | Work requested |
| Optional transfer | Material conveyed and receipt when observable |
| Attempt and outcome | Actual work, evidence and disposition |

## Graph and handoffs

Where a visual view helps, derive it from the assignment. Label arrows by what passes between the real activities. Preserve required joins, independent results and stop conditions. If a diagram differs from a clear mandate, follow the mandate and revise the view. A material ambiguity in the governing text needs resolution before the affected step.

```mermaid
flowchart TD
  P["Agreed contribution"] -->|"Question, material and return"| T["Readable task"]
  T -->|"Actual version conveyed"| E["Bounded attempt"]
  E -->|"Observed evidence and gaps"| R["Review for assigned decision"]
```

## Verification and return

Before work, verify the required inputs, current access and permissions. Afterward, report what happened, the original evidence, limits and remaining decisions. Where a selected control consumes essential data, put just those fields in a final **Validation fields** section and check that the consumer applies them. Hold the readable mandate fixed and vary the target revision or writable scope in a harmless comparison. If the control ignores the field or accepts a conflicting value, that test gives no enforcement credit. A field cannot broaden permission. Direct reading needs no empty technical appendix.

| Evidence | What the reader can judge |
| --- | --- |
| Actual source and observed effects | Whether work and claims fit the assignment |
| Consumer comparison where used | Whether the selected control respects the mandate |
| Review and competent decision | Which evidence and effects the responsible person accepts |

Start with the [shared pre-execution check](../../../docs/how_to/validate_a_prompt_before_execution.md) or read the [complete example](read_only_prompt.template.md#worked-assignment).
