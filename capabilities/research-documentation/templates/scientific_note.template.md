# Scientific note — optional annotated template

Use these prompts to check an existing adequate record or draft a needed one. Adapt its form to the reader, and remove commentary after filling it. Five templates do not require five records per discussion. The [filled counterpart](../../../examples/drell-yan/README.md) shows the elements in context.
The same elements also map to the [two moments of the domain note](../../../examples/minimum-and-domain/README.md): scope and domain, proof, conclusion, changed premise and revised state. Both examples reuse this core.

## Question, scope and originals

Name the empirical, theoretical or technical question, source editions, access, actual status and intended use. Compare the simulation question and source edition with the domain note’s identified Q_min revisions.

```mermaid
flowchart TD
 Q["Question and intended use"] --> S["Scope, domain and original editions"]
 S --> A["Actual access and decision status"]
```

Edition, domain and status constrain the question the note answers.

## Assumptions and method

Define objects, domain, quantities, units, selection, identity and multiplicity. Derive the relation or describe a check capable of distinguishing alternatives. Compare selection and four-vector derivation, the [event/pair output contract](../../../examples/drell-yan/README.md#a-technical-variant-events-or-pairs), and the interval assumptions used in the proof.

```mermaid
flowchart TD
 O["Objects, units and identity"] --> M["Method under explicit assumptions"]
 M --> C["Comparison with a stated alternative"]
```

Define what is compared before using a method to distinguish alternatives.

## Evidence and comparison

Connect observations to the inference. Include contrary evidence and objections. State executed versus documentary work and uncertainty where applicable. Compare saved observations and the matched-parent inference with the proof step x/2, retaining the documentary versus analytic distinction.

```mermaid
flowchart TD
 O["Actual observations or proof"] --> I["Inference under assumptions"]
 X["Contrary evidence and objections"] --> I
 I --> L["Scope and uncertainty of support"]
```

Supporting and contrary evidence together qualify the inference.

## Conclusion, limits and revision

Give the qualified result, decision within remit, follow-up if needed, and what changed from the prior version. When a premise or source changes, check each dependent claim. Revise only what that check invalidates and carry the result to affected summaries. Retain claims that survive. Compare unchanged masses and infimum with the affected parent attribution or minimum, and the separate proposed status of revision B.

```mermaid
flowchart TD
 P["Prior qualified result"] --> D["Changed premise or source"]
 D --> T{"Does the dependent claim survive the check?"}
 T -->|"No"| C["Revise only invalidated claims and affected summaries"]
 T -->|"Yes"| S["Retain surviving claim within checked conditions"]
 P --> K["Retain unaffected evidence and conditions"]
 C --> N["Competent decision and remaining question"]
 S --> N
 N -->|"Further contribution undecided"| W["Planning guide"]
 N -->|"Chosen contribution needs assignment"| A["Short assignment guide"]
```

A changed premise requires checking the dependent claim. Change only invalidated claims and their affected summaries. A conclusion can survive the check, as the infimum and six reconstructed masses do in the linked examples. Preserve earlier scope as history. Use the conclusion directly for a settled question. When the intended use changes or the next contribution is unclear, [plan the remaining work](../../../docs/how_to/plan_research_work.md). If a contribution is already chosen and needs an assignment, use the [short guide](../../../docs/how_to/prepare_and_review_research_work.md).
