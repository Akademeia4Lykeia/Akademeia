# Documentation contributions and their qualifications

Use this reference to recover the originals behind Akademeia's documentation and decide what their review supports. The first contribution was integrated through PR #8. The subsequent research-argument sources received a separate static review and owner acceptance. Changes made to prepare these sources for distribution have their own review boundary.

```mermaid
flowchart TD
 A["Accepted first contribution"] --> M["PR 8 integration"]
 M --> S["Research-argument sources accepted after static review"]
 S --> C["Distribution candidate has a separate decision"]
```

## First documentation contribution

Andrea accepted the first contribution at commit `d5cafcfb5731548d61f29d9c33619f1b70613005`. [PR #8](https://github.com/Akademeia4Lykeia/Akademeia/pull/8) integrated it separately at `d95e2e4e739aa79da733488f161aec0d346ba900`. The seven changed historical documents were statically read back at the accepted revision, including 17 relative links, with the documented blank-at-end-of-file exception in architecture. This is dated historical qualification, not a repeated check or evidence for this candidate's new text. The earlier synthetic calibration case qualified preparation, not an executed calibration comparison. Its product teaching path is retired in this candidate, while the historical commits remain.

```mermaid
flowchart TD
 F["First contribution: seven-document static readback"] --> Q["Preparation qualified within historical scope"]
 Q --> L["No executed calibration comparison or general release"]
```

The arrows limit the historical claim. The current worked cases have their own evidence below.

## Research-argument documentation

The [argument guide](../../../docs/how_to/develop_and_document_a_research_argument.md) shows how to develop a research question, compare explanations, and preserve the reasoning for a later reader. The [decision method](../../../capabilities/governance/decision_method.md) explains how to choose a check by comparing what the alternatives predict. Start from the [manual](../../../docs/index.md) to find a guide or use the [documentation capability](../../../capabilities/research-documentation/README.md) to match an optional template to an example. The [maintenance guide](../../../docs/how_to/maintain_workbook_and_playbook.md) explains when to update a qualification and when to change a procedure route.

The two worked examples let a reader reconstruct a bounded conclusion from its premises. The [simulation note](../../../examples/drell-yan/README.md) interprets saved Coffea outputs. The [domain note](../../../examples/minimum-and-domain/README.md) distinguishes the infimum from attainment after zero is excluded. The static source review covered the argument, template and reference routes, including the two worked examples. Andrea accepted that source revision. Reuse depends on preserving the relevant premise, evidence and reader route. The review establishes neither new scientific execution nor observed learning or productivity.

For a hosted release, Andrea deferred the visual check to GitHub's web interface. At the selected revision, follow the affected links and inspect diagrams, mathematical glyphs, the histogram and table at narrow and wide widths, and both inline proofs in the domain note. Static source review and locally exported views leave that check open. Distribution and acceptance of this edited reference remain separate owner decisions.

The Akademeia documentation maintainer can request the source review, version comparison and limited rendering observations from the coordination project's evidence custodian. Identify this contribution, the source or revision in use, and the claim that needs checking. The custodian confirms access and supplies the relevant original record with its scope. The guides and examples can be read directly in Akademeia.

The source for the simulation is Coffea v2026.11.0, commit `916a378e727d54b878da3a3696e2b89d0b54d0fd`: [notebook](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/binder/nanoevents.ipynb), cells 1, 29, 30, 32, 34–36, [Develop](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/docs/source/getting_started/develop.md), lines 7 and 149–151, and [BSD license](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/LICENSE). This reference locates the external originals without replacing their native ownership or duplicating the numerical table.

[Documentation design](../notes/documentation_design.md) explains the editorial alternatives. [Governance design](../notes/governance_design.md) explains how a shared decision method leaves permissions and acceptance with the responsible people.
