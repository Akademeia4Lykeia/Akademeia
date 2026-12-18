# Roles and authority

| Who | Responsibility | What fixes the scope |
| --- | --- | --- |
| Person | Frames and interprets the research, authorizes effects, and makes decisions within assigned responsibilities. | The responsibilities, permissions, and authority assigned by the project. |
| Research actor | Assists people in examining questions, interpreting evidence, preparing assignments, and reviewing returns within a durable scientific or technical scope. | The actor's identity, question or domain, responsibilities, exclusions, and continuity record. |
| AI agent | Carries out a bounded assignment with the tools and context available for that attempt. | The assignment, its permitted effects, the input revisions, and the execution identity. |

People can hold several responsibilities. The architecture sets out the [human role catalog and its two, four, and eight role configurations](../architecture.md#4-people-research-actors-and-ai-agents). A Lykeion assigns responsibilities locally. Independent review requires actual independence of the reviewer from the work being reviewed.

A research actor normally has a Greek-letter identity and can keep its scope and qualified evidence across conversations through an explicit handoff. An execution session and its context belong to the responsible actor. People can share infrastructure and transfer evidence with its qualifications.

In Akademeia, Plato and Sosipatra are the figures for the human roles of Project Leader and Knowledge Oracle. Hestia is the home of Akademeia's own governance and knowledge. The [Demiurge](../architecture.md#9-adoption-adaptation-and-the-demiurge) is the named research actor who curates the adoption bridge and its associated tools. Those tools can help compare a common version with a local adaptation. The people responsible for a Lykeion decide what to adopt there.

See the [argument guide](../how_to/develop_and_document_a_research_argument.md) for advice versus an authorized edit and the [simulation note](../../examples/drell-yan/README.md) for the scope of interpretation.

A research actor's interaction surface can change while its Greek-letter identity, questions, scope, interfaces and exclusions continue. An AI agent still has its own actual context, tools and delegated effects for an attempt. Evidence transfer and a new chat grant no authority. Reassignment requires the old scope to be explicitly closed, declared obsolete, or determined to have no viable continuation. Identities, sessions and execution contexts remain exclusive to their responsible actor. Demiurge remains the bounded adoption exception.

An assigned Research coordinator may accept task completion. The Scientific Leader decides interpretation within remit. The Research Auditor recommends. A title supplies no technical access or scientific authority, and two roles held by one person supply no independence.

```mermaid
flowchart TD
 P["People assign scope and authority"] --> A["Research actor: durable bounded responsibility"]
 A --> E["Agent: actual context and delegated effects"]
 E --> R["Evidence and recommendation"]
 R --> H["Assigned human decision"]
```

Arrows show assignment and return. Research actor α can keep the same assigned remit when the interaction surface changes. Recovering a qualified finding requires an explicit continuity handoff with its evidence and limits. Without that handoff, the successor needs the source or an equivalent verified transfer. A new chat alone supplies neither evidence nor new powers or execution sessions.
