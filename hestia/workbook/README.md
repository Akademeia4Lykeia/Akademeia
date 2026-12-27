# Akademeia workbook

Use this index to recover internal knowledge and qualified references. The entries identify scope and status rather than making every linked revision current.

| Need | Actual destination |
| --- | --- |
| Local adoption materials and limits | [Connecting a Lykeion](references/documentation_contributions.md#connecting-a-lykeion) |
| Contribution history, planning scope and external originals | [Documentation contributions](references/documentation_contributions.md) |
| Integrated assignment baseline and local advice, edit and continuation editions | [Research assignments and review](references/documentation_contributions.md#research-assignments-and-review) |
| Editorial choices, alternatives and qualified design lesson | [Documentation design](notes/documentation_design.md) |
| Common method versus local authority | [Governance design](notes/governance_design.md) |
| Maintain an argument or find the assignment route | [Hestia playbook](../playbook/README.md) |

```mermaid
flowchart TD
 I["Workbook index"] --> R["Contribution reference: revision and status"]
 I --> N["Internal notes: reasons and conditions"]
 I --> P["Playbook: procedure routes"]
 R --> C["Planning addition: accepted text and review limits"]
 R -->|"Separate qualification"| A["Assignment editions and limits for reuse"]
```

The arrows mean navigation. Open the relevant complete note and source to judge its conclusion.

## First documentation contribution

The [qualified contribution reference](references/documentation_contributions.md#first-documentation-contribution) traces the first accepted commit through PR #8 integration and the subsequent research-argument source acceptance. The historical calibration example qualified preparation and its teaching route has been retired. The research-argument manual and license are integrated via PR #9, and the pull request template via PR #7. The hosted visual check remains separate. The [research planning addition](references/documentation_contributions.md#research-planning) has editorial acceptance. Its visual review remains open.

```mermaid
flowchart TD
 A["Accepted first commit"] --> M["Separate PR 8 merge"]
 M --> S["Research-argument sources accepted after static review"]
 S --> C["Manual and license integrated in PR 9"]
 T["PR 7: pull request template integrated"] --> B["Integrated planning baseline"]
 C --> B
 B --> P["Planning addition: text accepted"]
 C --> V["Hosted visual check remains open"]
```
