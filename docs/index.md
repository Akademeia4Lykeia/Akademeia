# Akademeia manual

[Start a tutorial](tutorials/index.md) before reading the worked examples. The optional local calculation needs a prepared session.

A researcher asks whether a source supports a claim. Akademeia offers a common method for making that judgment inspectable and preserving its limits. A Lykeion chooses its source edition, access, effects and decision makers. An adequate existing scientific note is a valid starting point. Discussion may finish with a reasoned answer or precise open question, without an assignment or a new note. Practice is optional.

| What you need | Start here | What you can recover |
| --- | --- | --- |
| Connect or update a project | [Adoption guide and cases](../capabilities/adoption/README.md) | Check a local selection and resume an interrupted change |
| Develop a question or project | [Research method](foundations/research_method.md) | Evidence, alternatives, dependencies and a bounded conclusion |
| Decide how to reason and stop | [Decision method](../capabilities/governance/decision_method.md) | Choose a permitted check, recover from a failed route or identify a stop under local authority |
| Write or revise an argument | [Practical guide](how_to/develop_and_document_a_research_argument.md) | Test the inference and the connections between passages. Distinguish advice from a verified authorized edit. |
| Check depth and choose a form | [Writing standard](explanation/research_oriented_writing.md), [documentation approach](explanation/documentation_approach.md) | Choose a form and check that the claim keeps its limits in each view. |
| Choose or revise the next contribution | [Planning guide](how_to/plan_research_work.md), [optional plan](../capabilities/governance/templates/research_work_plan.template.md), [filled revision](how_to/plan_research_work.md#worked-plan-one-candidate-two-recipients) | Which dependency matters for each intended use and what can proceed |
| Assign a chosen contribution | [Short guide](how_to/prepare_and_review_research_work.md), [note consultation](../capabilities/governance/templates/read_only_prompt.template.md#worked-assignment), [bounded edit](../capabilities/governance/templates/bounded_change_prompt.template.md#issued-assignment), [read-only continuation](../capabilities/governance/templates/continuation_prompt.template.md#prepare-the-seminar-continuation) | Local rule, received request, recovery and evidence, separate review and acceptance |
| Understand assignment and return | [Task lifecycle](explanation/task_lifecycle.md), [prompt contract reference](reference/prompt_contract.md) | How a chosen contribution becomes a task, a return and a decision |
| Develop or review software | [Development guide](how_to/develop_and_review_research_software.md), [criteria](../capabilities/governance/software_quality.md), [Python](reference/python_conventions.md), [C++](reference/cpp_conventions.md), [independent exercises](../capabilities/governance/examples/software_quality/README.md) | Trace a quantity to its use and identify the evidence still needed for integration. |
| Prepare or integrate a contribution | [Guide](how_to/develop_and_integrate_contributions.md), [cases](../capabilities/governance/examples/contribution_lifecycle/README.md), [instructions and assignment forms](../capabilities/governance/README.md#review-a-contribution) | Decide what changed, which edition reached a recipient and what can resume. |
| Practice documentary reasoning | [Drell–Yan](../examples/drell-yan/README.md), [minimum and domain](../examples/minimum-and-domain/README.md) | A simulation interpretation and a proof changed by one premise |
| Reuse a template | [Research documentation capability](../capabilities/research-documentation/README.md) | Optional annotated forms and filled counterparts |
| Recover a judgment or resume after review | [Decisions](how_to/record_decisions_and_supersessions.md), [checkpoints and handoffs](how_to/prepare_a_checkpoint_or_handoff.md) | Actual acts, remaining questions and what a successor can verify |
| Resume or maintain knowledge | [Continuity](explanation/continuity_and_reusable_knowledge.md), [maintenance guide](how_to/maintain_workbook_and_playbook.md) | Version, status, conditions and the right procedure |
| Look up authority and terms | [Roles](explanation/roles_and_authority.md), [find the effective local rule](../capabilities/governance/contracts/authority_and_scope.md), [glossary](reference/glossary.md) | Who may advise, act and decide |
| Understand scope and design | [Architecture](architecture.md), [Hestia](../hestia/README.md) | Common commitments and internal development knowledge |

```mermaid
flowchart TD
 N["Reader's need"] --> Q["Develop a question with the research method"]
 N -->|"Connect existing material"| U["Adoption guide and cases"]
 N -->|"Check a calculation or its use"| X["Software guide and independent exercises"]
 N -->|"Prepare or combine changes"| I["Contribution guide and cases"]
 N --> J["Choose a permitted check with the decision method"]
 N --> W["Test reasoning and distinguish advice from edits in the practical guide"]
 N --> S["Check form and views with the documentation approach and writing standard"]
 N -->|"Next contribution undecided"| P["Planning guide and optional plan"]
 N -->|"Contribution chosen and assignment needed"| A["Short guide and worked advice, edit or continuation"]
 A -->|"Issue an assignment and receive a return"| H["Task lifecycle and contract references"]
 N -->|"After review"| D["Find the decision or identify the gap"]
 N -->|"Resume or brief a successor"| B["Checkpoint or handoff guide"]
 N --> L["Look up: roles and terms"]
 N --> C["Continue: note, workbook and procedure"]
 Q --> E["Optional practice through the examples"]
 Q -->|"Adequate note already answers question"| C
 E --> C
```

These labeled routes are alternatives by need. The Drell–Yan and minimum examples reuse saved evidence and analytic reasoning. They supply no new scientific execution. PR #9 integrated the research-argument manual and its license, and PR #7 integrated the pull request template. [Hestia records their scope and the planning addition](../hestia/workbook/references/documentation_contributions.md), with a [separate record for the assignment contribution](../hestia/workbook/references/documentation_contributions.md#research-assignments-and-review).
