# Hestia procedure routes

Use this playbook for Akademeia documentation development. Each route identifies a need, recipient and maintained procedure, with actual access and authorization still required. A Lykeion may use the guides directly without adopting Hestia.

| Need and recipient | Inputs and conditions | Maintained procedure | Result and limit |
| --- | --- | --- | --- |
| Author or reviewer develops a research argument | Question or adequate native note, source versions, actual access, assigned effects and decision makers | [Develop and document an argument](../../docs/how_to/develop_and_document_a_research_argument.md) | Supported conclusion or precise open question. Advice and requested edits have different completion conditions. |
| Researcher chooses or revises a next contribution | Intended use, effective plan or note, actual access, evidence and the change that matters | [Plan and revise research work](../../docs/how_to/plan_research_work.md) | A useful contribution, a usable current result, or a precise stop with conditions. |
| Author prepares a chosen contribution, or reviewer assesses a return | To prepare, use the chosen contribution, effective rule and usable sources. To review, open the assignment actually received, original return and evidence. Confirm access and permitted effects where they matter. | [Prepare an assignment and assess the return](../../docs/how_to/prepare_and_review_research_work.md) | A bounded request ready for issuance, or a judgment of supported use and work completed for the assigned decision maker. |
| Maintainer records reusable knowledge or resumes an update | Actual result and decisions, complete note, prior versions and current routes, authority for each affected record | [Maintain workbook and playbook](../../docs/how_to/maintain_workbook_and_playbook.md) | Reopened reference, conditions and route. It does not accept the newest draft automatically. |

```mermaid
flowchart TD
 N["Need to develop an argument"] --> A["Argument guide"]
 P["Need to choose or revise a contribution"] --> G["Planning guide"]
 G --> C["Bounded contribution or reason to stop"]
 J["Chosen contribution, applicable rule and usable sources"] -->|"Prepare if an assignment would help"| T["Assignment and review guide"]
 U["Actual received assignment, original return and evidence"] -->|"Review the work and its effects"| T
 T -->|"Use the entry that matches the work"| E["Prepared request or evidence for the assigned decision"]
 K["Need to retain or resume knowledge"] --> M["Maintenance guide"]
 A --> V["Reasoned answer or precise open question, note only if needed"]
 M --> R["Maintained and checked reference, or verified no change"]
```

Arrows show separate procedure destinations. Argument work can end with a reasoned answer or precise open question, while maintenance can end with a checked reference. Neither exit universally requires a completed note. These entries do not duplicate the procedures or authorize execution. Read the [workbook reference](../workbook/references/documentation_contributions.md) for actual contribution status and original sources.
