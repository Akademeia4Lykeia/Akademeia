# Hestia procedure routes

Use this playbook for Akademeia documentation development. Each route identifies a need, recipient and maintained procedure, with actual access and authorization still required. A Lykeion may use the guides directly without adopting Hestia.

| Need and recipient | Inputs and conditions | Maintained procedure | Result and limit |
| --- | --- | --- | --- |
| Maintainer connects or updates a project | Selected editions, recipient access and object-specific permissions | [Connect a project](../../capabilities/adoption/guide.md) | Checked route or precise gap. Group decisions stay local. |
| Author or reviewer develops a research argument | Question or adequate native note, source versions, actual access, assigned effects and decision makers | [Develop and document an argument](../../docs/how_to/develop_and_document_a_research_argument.md) | Supported conclusion or precise open question. Advice and requested edits have different completion conditions. |
| Researcher chooses or revises a next contribution | Intended use, effective plan or note, actual access, evidence and the change that matters | [Plan and revise research work](../../docs/how_to/plan_research_work.md) | A useful contribution, a usable current result, or a precise stop with conditions. |
| Author prepares a chosen contribution, or reviewer assesses a return | To prepare, use the chosen contribution, effective rule and usable sources. To review, open the assignment actually received, original return and evidence. Confirm what the recipient could identify, access and do, including any permitted alternatives needed to judge recovery. | [Prepare an assignment and assess the return](../../docs/how_to/prepare_and_review_research_work.md) | A bounded request ready for issuance, or separate judgments of support, completion, choices and assignment quality for the assigned decision makers. |
| Developer or reviewer checks research software | Intended quantity, source edition, allowed effects and available toolchain | [Develop and review research software](../../docs/how_to/develop_and_review_research_software.md) | A supported local result or a precise gap, with integration evidence still required for combined use. |
| Author, reviewer or integrator checks a contribution | Intended use, target and candidate editions, local rights and recipient evidence | [Develop and integrate contributions](../../docs/how_to/develop_and_integrate_contributions.md) | Judgment by use and next permitted action. Verify selection separately. |
| Decision maker or reader checks a judgment | Question, evidence, review if any and applicable authority. Read within scope. | [Decisions](../../docs/how_to/record_decisions_and_supersessions.md) | Act or precise gap. Recording grants no power. |
| Returning researcher or successor recovers the next choice | Note, versions, decisions and current access and sharing permissions | [Checkpoint or handoff](../../docs/how_to/prepare_a_checkpoint_or_handoff.md) | Usable conclusion or reason to pause. Receipt alone transfers no authority. |
| Maintainer records reusable knowledge or resumes an update | Actual result and decisions, complete note, prior versions and current routes, authority for each affected record | [Maintain workbook and playbook](../../docs/how_to/maintain_workbook_and_playbook.md) | Reopened reference, conditions and route. It does not accept the newest draft automatically. |

```mermaid
flowchart TD
 Y["Connect a project"] --> Z["Adoption guide"]
 N["Need to develop an argument"] --> A["Argument guide"]
 P["Need to choose or revise a contribution"] --> G["Planning guide"]
 G --> C["Bounded contribution or reason to stop"]
 J["Chosen contribution, applicable rule and usable sources"] -->|"Prepare if an assignment would help"| T["Assignment and review guide"]
 U["Actual received assignment, original return and evidence"] -->|"Review what arrived, recovery and actual effects"| T
 T -->|"Use the entry that matches the work"| E["Prepared request or evidence for the assigned decision"]
 S["Check a calculation or its use"] --> W["Software guide and local evidence limits"]
 I["Check a contribution"] --> L["Integration guide and evidence by recipient"]
 D["Need the actual act"] --> B["Decision guide"]
 H["Resume or check a successor's reading"] --> F["Checkpoint or handoff guide"]
 K["Need to retain or resume knowledge"] --> M["Maintenance guide"]
 A --> V["Reasoned answer or precise open question, note only if needed"]
 M --> R["Maintained and checked reference, or verified no change"]
```

Arrows show separate procedure destinations. Argument work can end with a reasoned answer or precise open question, while maintenance can end with a checked reference. Neither exit universally requires a completed note. These entries do not duplicate the procedures or authorize execution. Read the [workbook reference](../workbook/references/documentation_contributions.md) for actual contribution status and original sources.
