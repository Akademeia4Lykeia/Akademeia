# Ask an assistant to prepare an assignment

Give the assistant the effective plan, local rule, sources and recipient conditions. Ask it what important question the proposed text could lose, what would distinguish an incomplete answer, and where the recipient might infer permission to do more. Review the proposed wording against the agreed contribution. The researcher settles changes to the question or effects and issues the agreed version.

```mermaid
flowchart TD
  P["Researcher's agreed contribution"] -->|"Provide source, constraints and intended use"| A["Assistant challenges the proposed request"]
  A -->|"Proposed wording and open choices"| H["Researcher checks the source and chooses"]
  H -->|"Only after validation"| I["Complete text issued to the recipient"]
```

## Prepare the seminar assignment

Give the assistant the [preparation request](../../capabilities/governance/templates/research_task_request.md#example-request-to-the-authoring-assistant). The illustrative dialogue uses the same analyst expertise, note revision, access, scientific options and read-only effects as [manual preparation](write_a_prompt_manually.md#prepare-the-same-seminar-assignment).

| Assistant's question or objection | Researcher's decision |
| --- | --- |
| “Does the seminar replace the feasibility comparison? A short request might ask only why the mass is low.” | Keep both uses. The [plan's Return](plan_research_work.md#read-only-contribution-assess-association-availability) calls for possible records and who could supply them. Keep both questions even if the slide needs only the explanation for position 6. |
| “The note names the notebook and the charge-based procedure. Should I ask the analyst to open them or contact a producer?” | Decline the extra inspection and contact. Ask for qualified advice from the note, identifying where evidence might come from. |
| “A reader might mistake the fraction for the note's conclusion. I can quote D1 separately. Would a brief explanation of what could change the interpretation also help?” | Quote D1 as the claim under review. The explanation of a possible change is welcome in the return. Require the full comparison, including the records and who might supply them. The Scientific Leader retains the counting decisions. |

The researcher compares the proposal with the plan's Decision, Material and Return. They adopt the separate D1 quotation, include the applicable seminar rule, and require the analyst to stop after cited advice. Then they use the [shared validation procedure](validate_a_prompt_before_execution.md). The complete text the recipient gets is [Worked assignment](../../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment), from its revision line through the diagram. The note accompanies it at the specified edition. This is the same final text and material as the manual derivation.

```mermaid
flowchart TD
  Q["AI identifies an obligation at risk and asks about added work"] -->|"Researcher requires records and possible suppliers"| C["Full feasibility comparison plus seminar advice on D1"]
  C -->|"Researcher supplies the applicable rule and declines inspection and contact"| T["Worked assignment, revision 2, with supplied note"]
  T -->|"Analyst stops at cited advice"| R["Return for separate review"]
```
