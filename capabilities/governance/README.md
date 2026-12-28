# Governance capability

A group needs a way to decide what follows from evidence and who can act. Akademeia supplies a [decision method](decision_method.md) and a [role explanation](../../docs/explanation/roles_and_authority.md). A Lykeion adapts them to its actual responsibilities and native policies. Hestia governs only Akademeia development. A researcher choosing a next contribution can use the [planning guide](../../docs/how_to/plan_research_work.md), its [filled revision](../../docs/how_to/plan_research_work.md#worked-plan-one-candidate-two-recipients), and the [optional plan](templates/research_work_plan.template.md). If the contribution is chosen and assigning it would help, use the [method for finding the effective local rule](contracts/authority_and_scope.md) and use the [short assignment guide](../../docs/how_to/prepare_and_review_research_work.md). The [local governance example](templates/project_governance.template.md#filled-example-seminar-group-governance) and [agent instructions](templates/AGENTS.template.md#filled-example-seminar-group-instructions) point both readers to the same rule. The [optional task contract](templates/TASK.template.md) and [worked read-only text](templates/read_only_prompt.template.md#worked-assignment) are available directly.

```mermaid
flowchart TD
 C["Common method"] -->|"Basis for adaptation"| A["Local adaptation"]
 P["Native policy and assigned authority"] -->|"Local constraints"| A
 A -->|"Group adopts its own rule"| E["Effective local instructions for person and agent"]
 E -->|"When a chosen contribution needs an assignment, read with the short guide"| B["Prepare a result request with room for permitted recovery"]
 B -->|"An alternative to the agreed architecture or fundamental design emerges during the assignment"| H["Stop the entire assignment and await the responsible decision"]
 C -->|"For an undecided contribution, read the planning guide"| K["Guide and filled revision"]
 K -->|"Use the optional aid if helpful"| T["Research plan"]
```

The adaptation arrows show what a group combines to define its rule. The reading arrows point to the guides for planning or preparing an assignment. The group supplies access, permission to edit and authority to accept.

Users are researchers, coordinators, authors and agents. Inputs are the question, existing decisions, sources and permitted effects. Outputs are a reasoned decision or a bounded open question, and changes only when authorized. Read the method directly or provide its complete relevant text to the agent. No skill is required in this revision. Capability maintainers own the common explanation, while each group owns its adaptation, version selection and upkeep. Retain the adopted original to compare updates. Preserve verified work and refer any dependent conflict through an authorized route. Pause the entire assignment for an alternative to the agreed architecture or fundamental design and await the competent person's decision. No tool compatibility or external adoption is qualified here.

After a judgment, distinguish the authority to decide from the work of documenting the act. Use the [decision record and worked cases](templates/decision_record.template.md) or go directly to [recording decisions](../../docs/how_to/record_decisions_and_supersessions.md).

For a project with existing rules, [connect the selected editions](../adoption/guide.md) and check the instructions each recipient can reach.

## Select research software material

Use the [criteria](software_quality.md) and [development guide](../../docs/how_to/develop_and_review_research_software.md) together. Choose the [Python reference](../../docs/reference/python_conventions.md) with the [calculation](examples/software_quality/population_variance.py), or the [C++ reference](../../docs/reference/cpp_conventions.md) with the [reporter](examples/software_quality/report_variance.cpp). The [exercises](examples/software_quality/README.md) give separate inputs, tool requirements and predictions.

| Recipient | What to keep and check |
| --- | --- |
| Local maintainer | Record the original revision, selected files, linked contracts, local adaptations and effective native rule. Compare updates with both copies and revise affected references, exercises and checks together. |
| Developer or assigned agent | Obtain the readable edition and authorized effects. If the compiler changes, rebuild and run the reporter there before claiming compatibility. Without a suitable compiler, retain the source review and leave execution open. |
| Adopting group | Check the actual local route, permissions, tools and received outputs before relying on an adaptation. These materials confer no powers and establish no external adoption. |

## Review a contribution

Authors and integrators can use the [guide](../../docs/how_to/develop_and_integrate_contributions.md) and [worked cases](examples/contribution_lifecycle/README.md) directly. Start with the intended use, actual versions, access and local authority. Adapt the [repository decisions](templates/project_governance.template.md#repository-decisions) and [contributor instructions](templates/CONTRIBUTING.template.md) only where needed.

| Optional assignment | Return to check against the received task |
| --- | --- |
| [Impact](templates/assess_repository_impact.template.md) | Evidence and next step by recipient |
| [Conflict assessment](templates/assess_contribution_conflicts.template.md) | Read-only comparison of what survives |
| [Resolution](templates/resolve_contribution_conflicts.template.md) | Separately authorized change and evidence of preservation |

Keep the selected forms, sources and local rules available together. A diagnosis leaves the copy untouched. Check the selected result before claiming use.
