# Develop a research question through evidence

A surprising difference becomes a research question when we know what agreement we expected and why. If two plots were meant to use the same sample and selection, their difference calls those premises into question. Identify the actual plots, versions and producers before choosing a repair. A filename can help locate evidence, but cannot establish what produced a figure.

An assistant can propose a plausible explanation from your description and its learned patterns without seeing the source that could test it. That explanation is a hypothesis worth discussing. Accepting it requires evidence for the important connections. A real source may be inaccessible, an accessible source may remain unread, and an inspected passage may answer a different question. Ask what was actually read, in which edition, and what it establishes. The research group needs both adequate evidence and an assignment permitting the intended action. Scientific responsibility remains with people.

To attribute an input to a selected output, verify the association between that input's effective use and that particular output. A configured value answers a question about the text. It may be ignored or overridden in processing, and one process may produce several outputs from different inputs. A record identifying the producer alone can therefore leave attribution open.

For example, a configuration contains `sample = "X"`. Reading it establishes which value that text specifies. A log reporting effective use of X adds evidence about a process. If that process produces two plots from different samples, the log alone does not identify which plot used X. Keep the configuration, log, selected plot and permission to advise fixed, then add only a verified association between effective use of X and this plot. X is now supported for this output within the checked scope. Its scientific suitability and permission to change the plot remain separate questions.

```mermaid
flowchart TD
 Q["Two plots differ from expected agreement"] --> O["Identify selected plots, versions and producers"]
 O --> C["Configuration specifies X"]
 C --> N["Narrow textual question answered"]
 C --> E["Actual-use claim needs effective-use record"]
 E --> L{"Effective use of X verified for this selected plot?"}
 L -->|"No verified input-to-output association"| U["Report inspected texts, leave plot attribution open"]
 L -->|"Verified effective-X-to-plot association"| A["Attribute X to this output within checked scope"]
```

The arrows distinguish a configured value from effective input use verified for the selected output. Identifying its producer alone does not settle which input that output used. Even a verified input-to-output association establishes neither scientific suitability nor permission to edit.

## From a source to a conclusion

Begin with the selected object and the claim you need to judge. State possible explanations and ask which observations would distinguish them. If evidence warranting different conclusions would give the same check result, that check has lost a relationship the inference needs. Repeat this comparison for all feasible alternatives that would change the conclusion or action. Distinguishing one error does not exclude all the others. An observation can be useful while leaving the main question open. Compare costs only among checks adequate for the intended question.

A source is material you can inspect. An observation states what its identified version contains. A hypothesis explains that observation. A method tests the explanation against feasible alternatives. Reading possible code paths establishes possibilities under the inspected logic. Observing which path the relevant process took requires a trace tied to that process and output. A successful command alone establishes neither the intended inputs nor the requested behavior.

Use the [decision method](../../capabilities/governance/decision_method.md) for the single rule for choosing checks and the [writing standard](../explanation/research_oriented_writing.md) to express the inference. In the [simulation note](../../examples/drell-yan/README.md), two ways of summing the same momenta agree while omitting the same decay products. Their agreement supports consistency. Attributing the origin requires associations from those same reconstructed muons to generated muons and parents. The distribution remains usable if parent information is missing.

```mermaid
flowchart TD
 S["Selected object, version and claim"] --> A["Feasible alternatives changing the answer"]
 A --> T["Check preserves decisive relationships"]
 T --> E["Inspect relevant evidence and conditions"]
 E --> I["Challenge inference against alternatives"]
 I --> L["Bounded conclusion or precise missing premise"]
```

Each inference consumes the preceding information. Fluency, agreement and successful execution cannot supply a relationship the check never observed.

## Contributions to a project

Choose the next contribution from the decision still needed, its unresolved dependency, available evidence, intended recipient and permitted effect. A discussion can end with a reasoned answer or precise open question. An adequate existing note can answer the question without an edit. A source-acquisition contribution may enable a later comparison while independent results remain usable. The [governance capability](../../capabilities/governance/README.md) explains how a Lykeion assigns local responsibilities and permissions.

Use the smallest check that addresses the failure. A wrong object or version calls for checking identity and the actual target. An unread source calls for access and inspection. A readable but insufficient passage calls for the missing evidence, which may be another passage in the same source. An unchecked assumption calls for testing the dependent inference. Method drift calls for comparing the applied method with the agreed one. Prior qualification describes its checked conditions, so observe current behavior when a new decision depends on it. Repairing an attribution applies the agreed criterion. Changing what counts as adequate evidence needs the competent person's decision.

```mermaid
flowchart TD
 Q["Decision, recipient and unresolved dependency"] --> N{"Adequate note or independent result?"}
 N -->|"Yes"| K["Reuse within its conditions, retain limits"]
 N -->|"Missing evidence"| S{"Source actually inspected?"}
 N -->|"Next contribution undecided"| P1["Plan from recipient, dependency and remaining decision"]
 S -->|"No"| C["Custodian enables access, inspect identified version"]
 S -->|"Yes, passage insufficient"| P["Evidence holder supplies missing observation or association"]
 C --> R["Reconsider only dependent conclusion"]
 P --> R
 R --> G["Competent person decides any new scientific criterion"]
```

The branches distinguish access from evidential sufficiency. Preserve independent conclusions and qualified earlier findings. An agent acts only within its assignment, and a reviewer challenges evidence without granting acceptance. Use the [planning guide](../how_to/plan_research_work.md) when deciding whether to continue or how to order work. The [argument guide](../how_to/develop_and_document_a_research_argument.md) helps a reader test the actual inference. A chosen contribution can go directly to the [short assignment guide](../how_to/prepare_and_review_research_work.md) if someone needs to carry it out.
