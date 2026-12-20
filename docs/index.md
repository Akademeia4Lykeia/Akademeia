# Akademeia manual

A researcher asks whether a source supports a claim. Akademeia offers a common method for making that judgment inspectable and preserving its limits. A Lykeion chooses its source edition, access, effects and decision makers. An adequate existing scientific note is a valid starting point. Discussion may finish with a reasoned answer or precise open question, without an assignment or a new note. Practice is optional.

| What you need | Start here | What you can recover |
| --- | --- | --- |
| Develop a question or project | [Research method](foundations/research_method.md) | Evidence, alternatives, dependencies and a bounded conclusion |
| Decide how to reason and stop | [Decision method](../capabilities/governance/decision_method.md) | One common method with locally assigned authority |
| Write or revise an argument | [Practical guide](how_to/develop_and_document_a_research_argument.md) | Advice versus an actual authorized edit |
| Check depth and choose a form | [Writing standard](explanation/research_oriented_writing.md), [documentation approach](explanation/documentation_approach.md) | A precise claim and a form suited to its reader |
| Choose or revise the next contribution | [Planning guide](how_to/plan_research_work.md), [optional plan](../capabilities/governance/templates/research_work_plan.template.md), [filled revision](how_to/plan_research_work.md#worked-plan-one-candidate-two-recipients) | Which dependency matters for each intended use and what can proceed |
| Assign a chosen contribution | [Short guide](how_to/prepare_and_review_research_work.md), [complete read-only assignment](../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment) | Local rule, received request, actual return and separate review and acceptance |
| Understand assignment and return | [Task lifecycle](explanation/task_lifecycle.md), [prompt contract reference](reference/prompt_contract.md) | How a chosen contribution becomes a task, a return and a decision |
| Practice documentary reasoning | [Drell–Yan](../examples/drell-yan/README.md), [minimum and domain](../examples/minimum-and-domain/README.md) | A simulation interpretation and a proof changed by one premise |
| Reuse a template | [Research documentation capability](../capabilities/research-documentation/README.md) | Optional annotated forms and filled counterparts |
| Resume or maintain knowledge | [Continuity](explanation/continuity_and_reusable_knowledge.md), [maintenance guide](how_to/maintain_workbook_and_playbook.md) | Version, status, conditions and the right procedure |
| Look up authority and terms | [Roles](explanation/roles_and_authority.md), [find the effective local rule](../capabilities/governance/contracts/authority_and_scope.md), [glossary](reference/glossary.md) | Who may advise, act and decide |
| Understand scope and design | [Architecture](architecture.md), [Hestia](../hestia/README.md) | Common commitments and internal development knowledge |

```mermaid
flowchart TD
 N["Reader's need"] --> Q["Reason or write: method and guide"]
 N -->|"Next contribution undecided"| P["Planning guide and optional plan"]
 N -->|"Contribution chosen and assignment needed"| A["Short assignment guide and worked advice"]
 A -->|"Look up how a handoff works"| H["Task lifecycle and contract references"]
 N --> L["Look up: roles and terms"]
 N --> C["Continue: note, workbook and procedure"]
 Q --> E["Optional practice through the examples"]
 Q -->|"Adequate note already answers question"| C
 E --> C
```

These labeled routes are alternatives by need. The examples reuse saved evidence and analytic reasoning. They supply no new scientific execution. PR #9 integrated the research-argument manual and its license, and PR #7 integrated the pull request template. [Hestia records their scope and the planning addition](../hestia/workbook/references/documentation_contributions.md), with a [separate record for the assignment contribution](../hestia/workbook/references/documentation_contributions.md#research-assignments-and-review).
