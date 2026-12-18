# Akademeia workbook

Use this index to recover internal knowledge and qualified references. The entries identify scope and status rather than making every linked revision current.

| Need | Actual destination |
| --- | --- |
| Contribution history and external originals | [Documentation contributions](references/documentation_contributions.md) |
| Editorial choices, alternatives and qualified design lesson | [Documentation design](notes/documentation_design.md) |
| Common method versus local authority | [Governance design](notes/governance_design.md) |
| Maintain or develop an argument | [Hestia playbook](../playbook/README.md) |

```mermaid
flowchart TD
 I["Workbook index"] --> R["Contribution reference: revision and status"]
 I --> N["Internal notes: reasons and conditions"]
 I --> P["Playbook: procedure routes"]
```

The arrows mean navigation. Open the relevant complete note and source to judge its conclusion.

## First documentation contribution

The [qualified contribution reference](references/documentation_contributions.md#first-documentation-contribution) traces the first accepted commit through PR #8 integration and the subsequent research-argument source acceptance. The historical calibration example qualified preparation and its teaching route has been retired. The candidate has a separate distribution decision and a GitHub visual check still open.

```mermaid
flowchart TD
 A["Accepted first commit"] --> M["Separate PR 8 merge"]
 M --> S["Research-argument sources accepted after static review"]
 S --> C["Distribution decision and GitHub visual check open"]
```
