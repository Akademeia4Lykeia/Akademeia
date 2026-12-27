# Akademeia

Akademeia is a modular framework for scientific work with people, [research actors, and AI agents](docs/explanation/roles_and_authority.md). It supplies shared methods and material that a person or group adapts into a **Lykeion**, its own research environment. This repository is the development home.

[Set up or update your Lykeion](capabilities/adoption/README.md) from a note, existing repositories or AI tools. Try the manual route or supply the integration skill directly.

Start with a question or an adequate existing note. The [manual](docs/index.md) leads to a method for checking claims, developing an argument, and keeping the conclusion recoverable. The [practical guide](docs/how_to/develop_and_document_a_research_argument.md) starts with the difference between asking for advice and requesting and authorizing an edit. Both can use the same evidence and require different completed work. Use the [planning guide](docs/how_to/plan_research_work.md) when you still need to choose what to do next. If the contribution is chosen, the [short assignment guide](docs/how_to/prepare_and_review_research_work.md) leads to worked examples of advice, a bounded edit, and a read-only comparison after interruption. Each shows what to verify before judging a return.

```mermaid
flowchart TD
 Q["Question or existing note"] --> M["Manual: choose a useful route"]
 M --> G["Develop and challenge the argument"]
 M -->|"A further contribution may be needed"| P["Plan or revise the next contribution"]
 M -->|"Contribution chosen and assignment useful"| A["Prepare and review an assignment"]
 A -->|"Advice, verified change, recovery or precise stop"| R
 P --> R
 G --> R["Retain conclusion, version and limits"]
```

The arrows show a reading route. They grant no effects or scientific authority.

Read the [vision and architecture](docs/architecture.md) for scope, roles, local adoption and release commitments. The [internal coordination guide](docs/internal/research-coordination.md) concerns Akademeia development. [Hestia](hestia/README.md) holds its own knowledge and procedure routes.

The research-argument manual, two documentary examples and optional templates were integrated with the license through PR #9. PR #7 integrated the pull request template. General release, executed lessons, provider demonstrations, software development, adoption tools and delegated execution each need evidence specific to the activity. A group can use the supplied files directly without adopting a board, skill, Prompt Desk or Hestia. No productivity or independent learning benefit has been measured here.

## License

Copyright (c) 2026, Andrea Piccinelli.

The [BSD 3-Clause License](LICENSE) covers Akademeia’s original code,
documentation, templates, prompts, skills, and examples unless otherwise
stated. Third-party materials retain their respective notices and terms.
See the [Coffea notice](examples/drell-yan/README.md#provenance-and-license)
for the material used in the Drell–Yan example.
