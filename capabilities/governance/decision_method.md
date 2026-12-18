# A decision method for research work

When several explanations fit an observation, ask whether choosing among them would change what you conclude or do. If so, identify what evidence could favor one explanation over another.

To decide whether a proposed check can settle the question, consider two cases in which the evidence would warrant different answers. What would the check report in each case? If the check gives the same result in both cases, that result alone cannot settle the question. What information would you need to tell the cases apart? If the only difference lies in which observations belong together, the check must retain enough information to distinguish those associations.

A colleague reviewing your choice needs to know why the check can answer the question. An existing note can suffice for direct review if it records the evidence and your reasoning. When you delegate a check to an AI agent, Akademeia provides a method for comparing the returned evidence with the original source and recording how it answers your question. Your research group adapts that method in its own research environment, a Lykeion, by choosing sources, assigning responsibilities, and specifying what each participant may do. The common method supplies no local authority.

The [research foundations](../../docs/foundations/research_method.md) explain why a check must preserve the relationship the inference needs, starting with configuration, effective use and a selected output.

## Choose a check that can answer the question

State the question and whether the requested result is advice or a change to an identified draft. Establish the material premises before drawing an inference: the object and version, available evidence, actual access, and authority for each requested action. Access to a source, permission to report a finding and permission to edit are distinct premises.

Use **Socratic questioning** to challenge each feasible explanation. What observation would rule it out? What would merely weaken it? Even if a check distinguishes two cases, another explanation may still fit the evidence. Repeat the comparison for each alternative that would change your conclusion or action. For each relationship you need to preserve, identify the objects it connects, the conditions under which it holds, and what you could no longer infer if it changed.

The **Foundational Abstraction Principle** carries those testable relationships and their conditions into the general method. Preserve the relationship that distinguishes the alternatives when simplifying a check or applying the method in another field. Agreement between outputs cannot establish a relationship that neither output records. If no feasible check distinguishes the explanations, state what follows under all remaining explanations and which missing evidence would resolve the difference.

Only then compare the costs of adequate checks. **Occam's razor** favors the least costly alternative that preserves the needed distinction and guarantees. Consider source inspection and reuse of a qualified review before new work. Give direct review and delegated work the same inputs, expertise, permissions and reuse, including preparation, review, maintenance and recovery costs. Extra work needs a necessary guarantee the simpler alternative lacks or a lower overall cost. No measured savings follow from this method.

## Act on the result within authority

Perform the adequate checks and requested edits already authorized within scope. If an edit is requested and authorized, a reasoned opinion alone leaves the request incomplete. Compare the designated draft before and after the edit. An independent reviewer, when required, checks the actual changed text against the request and original evidence. Review does not confer acceptance.

Evaluate support and authority separately. With the same supported finding and reporting authority, removing only edit permission leaves the finding reportable and the draft unchanged. Identify the person who may authorize that edit. More evidence cannot supply permission. A new scientific choice belongs to the competent scientific authority, and task acceptance remains a separate decision by the assigned accepter.

A change in evidence can instead change the conclusion. Credible contrary evidence for the same object and version requires reconsidering the disputed interpretation and dependent correction while preserving unaffected observations. A readable source silent on the decisive relationship leaves that relationship unestablished. It does not contradict it. Losing access after a valid review preserves the qualified attribution to that review, but cannot support a claim of fresh inspection. Ask the custodian for access when a dependent action needs direct verification.

If a premise is missing, stop only the action or conclusion that needs it. State the missing information or permission, who can resolve it, what would allow resumption and which independent conclusions remain usable. Preserve the question, source and version, check, result, reasoning, limits and remaining decision in the maintained note or qualified reference so another colleague can recover the basis for action.

## Recover the complete reasoning path

Read rows 3 and 4 together. Which alternatives would change what you conclude or do? Which relationships would a check have to preserve to tell those alternatives apart? Use both answers to assess each proposed check in row 5. If none can settle the question, identify which actions remain possible in row 6 and which conclusions still hold in row 7. The conclusion is supported only within the premises actually checked, and a requested effect is complete only when its authorized result has been verified.

| Element | What the reader must establish |
| --- | --- |
| 1. Question | The decision and whether advice or an identified draft change is requested. |
| 2. Material premises | Object, version, evidence, access and the authority needed for the requested action. |
| 3. Relations and conditions | Objects connected, conditions of the relationship and the inference lost if it changes. |
| 4. Feasible alternatives | Competing explanations and the possibility of insufficient evidence. |
| 5. Adequate check | The least costly feasible check that preserves the decisive relationship and discriminates before new work. |
| 6. Bounded autonomy | The checks and requested edits already authorized, with actual effects verified. |
| 7. Conclusion or stop | The supported conclusion, or only the dependent stop with a named resolver and resumption evidence. |
| 8. Usable reasons | Source, version, result, limits and remaining decision in the maintained destination. |

The flowchart combines two questions: whether the evidence supports the conclusion and whether authority permits the requested effect. Its evidence gate concerns support for the conclusion. Its authority gate concerns permission for the requested effect, even when that conclusion is supported.

```mermaid
flowchart TD
 Q["Question and requested action"] --> P["Premises, relationships and alternatives"]
 P --> T["Least costly adequate check"]
 T --> G{"Evidence and authority sufficient?"}
 G -->|"Yes"| A["Act within scope and retain reasons"]
 G -->|"No"| O["Name missing premise and resolver"]
 O --> K["Keep conclusions that do not depend on it"]
```

Arrows show reasoning and conditional action. “Yes” requires both support and permission. “No” can mean missing evidence, resolved by its custodian or competent scientific authority, or missing permission, resolved by the person who can grant the effect. Stop only the dependent inference or action. A supported finding remains reportable within reporting authority when edit permission is absent. Neither branch grants acceptance.

Use the [practical guide](../../docs/how_to/develop_and_document_a_research_argument.md) to record and revise the argument. In the [worked case](../../examples/drell-yan/README.md), practice distinguishing agreement between calculations from evidence for an interpretation, then determine which conclusion survives a changed premise.
