# Akademeia: Vision and Architecture

*Scientific work with people, research actors, and AI agents*

November 25, 2026

## 1. Vision

Scientific work depends on more than completing tasks. A result becomes useful when its question, assumptions, sources, method, uncertainty, and limitations remain understandable to the people who must judge it. As projects grow across repositories, collaborators, and artificial intelligence (AI) sessions, that understanding can become fragmented even when the individual tools work correctly.

**Akademeia is a framework for preserving scientific understanding and responsibility while making AI a practical part of research.** It brings together methods of discussion, delegation, documentation, coordination, and software development with modular tools that support them. Its purpose is to help researchers ask better questions, organize the work those questions require, and continue from evidence they can inspect and understand.

A **Lykeion**, plural **Lykeia**, is the concrete environment of a research project adopting Akademeia. Akademeia expresses the general method and supplies reusable capabilities. Each Lykeion realizes them through its own scientific questions, people, responsibilities, sources, repositories, and chosen tools. Local choices remain part of the project, including when the common framework evolves.

The framework is informed by the experience of TOP26006_fw, which provided a practical foundation for integrating AI into scientific work. This document develops the general vision and architecture that follow from that experience.

### A Greek intellectual inheritance

The names express the cultural foundation of the project. **Akademeia** recalls [Plato's Academy](https://iep.utm.edu/plato-academy/), and **Lykeion** recalls [Aristotle's Lyceum](https://plato.stanford.edu/entries/aristotle/). Both brought discussion, teaching, and inquiry into a shared intellectual setting. For this project, that inheritance gives research a communal meaning: people develop questions, examine one another's reasons, and transmit understanding as well as results.

The relationship between Akademeia and a Lykeion deliberately evokes the Platonic distinction between an **intelligible model** and its **particular realization**, developed in the *Timaeus* (27d–29b). Akademeia articulates a general method. A Lykeion gives it concrete form through a particular community, scientific purpose, and working environment. This is a contemporary architectural analogy. The historical Academy and Lyceum were both actual communities of inquiry. They were not respectively an abstract specification and its implementation. Nor is Akademeia an immutable ideal: the experience and criticism of the Lykeia can improve the common framework. The analogy preserves the relationship between general principles and situated practice while allowing both to develop.

**Demiurge** makes that relationship active. In [Plato's *Timaeus*](https://classics.mit.edu/Plato/timaeus.html), the craftsman shapes an ordered world with reference to an intelligible model. The project uses this image for the work of bringing a general design into a concrete setting. Its adoption bridge must understand the materials and circumstances of a research project, preserve its legitimate choices, and make the common method usable there. The name therefore emphasizes skilled adaptation and care for coherence. It does not place the actor above the people whose project is being organized.

**Hestia**, the Greek goddess of the hearth, provides the image of a shared home. The [Homeric hymns to Hestia](https://pressbooks.bccampus.ca/greekromanmyth/chapter/the-household/) connect her with the dwelling and the gathering of its inhabitants. In the architecture, her name identifies the place where Akademeia maintains its own governance and knowledge: the common project must also care for its continuity.

The shared home has meaning through the people who sustain it. Human communities are central to both Akademeia and the Lykeia: they define the scientific purpose, care for the project, and carry responsibility for its direction and knowledge. The human role names express this central place of people. Historical figures from Greek intellectual life inspire, through their identities and contributions, the modern responsibilities of direction, inquiry, criticism, mathematical reasoning, technical work, teaching, and communication. The eight-role catalog for a Lykeion deliberately includes four women and four men from different periods. Within Akademeia itself, **Plato** inspires the Project Leader role and **Sosipatra** the Knowledge Oracle role.

This inheritance reaches across the Mediterranean. **Magna Graecia**, the ancient Greek communities of southern Italy, belongs to the same intellectual geography. [Parmenides of Elea](https://plato.stanford.edu/entries/parmenides/) is one of its enduring philosophical voices. That connection matters to the project's cultural vision. The names connect a contemporary research framework with a tradition in which reasoning, practical craft, education, and shared intellectual life can be considered together. They express the kind of research community the architecture is intended to support.

### Purpose and audience

This document is for researchers considering adoption, collaborators who need to understand how responsibility is organized, and maintainers developing the framework or its capabilities. It explains the architectural commitments and their consequences. Installation instructions, tool-specific procedures, and release-specific support belong in the corresponding maintained documentation.

The architecture describes the intended product. Availability and demonstrated behavior must be stated by each release and capability. This document alone does not establish that an implementation is operational.

The intended outcome is a research environment in which a person or group can:

- begin with a useful, comprehensible foundation and add capabilities as needed.
- integrate existing repositories and procedures without surrendering local scientific choices.
- delegate bounded work while retaining clear responsibility and decision authority.
- continue a question across tasks, collaborators, and AI sessions.
- maintain an adoption independently, with deliberate updates and opportunities to contribute improvements.

## 2. The research environment and its boundaries

A Lykeion encompasses the organization of a scientific project, not merely an AI application or a repository. It may include experimental or observational data, simulations, mathematical models, analysis software, scientific notes, operational procedures, and several independent repositories.

Akademeia supplies common material and tools. A Lykeion decides what to adopt and how to apply it. Native scientific repositories and services retain their own maintainers, histories, access rules, and scientific responsibilities.

```mermaid
flowchart TB
  COMMON["Akademeia: method and capabilities"] -->|"Selected versions"| MATERIAL["Locally adopted materials"]
  PEOPLE["Researchers and project authorities"] -->|"Local decisions"| GOVERN["Lykeion governance"]
  MATERIAL --> WORK["Scientific work in the Lykeion"]
  GOVERN -->|"Responsibilities and permissions"| WORK
  NATIVE["Scientific sources and repositories"] -->|"Inputs and procedures"| WORK
  WORK -->|"Results and evidence"| NATIVE
  SERVICES["Selected AI and technical services"] -->|"Declared capabilities"| WORK
  WORK -.->|"Proposed reusable improvements"| COMMON
```

*Figure 1. Context and responsibility boundaries. Solid arrows identify the material or relationship needed for the stated purpose. The dashed arrow represents a proposed contribution, not automatic propagation. The diagram does not confer permission to read, modify, or publish a source.*

The common framework is not a central authority over scientific decisions in the Lykeia. A project can continue using and developing its adoption without requiring a response from Akademeia. Structural changes can flow in either direction: a Lykeion may adopt a common improvement, and its members may propose a local improvement for general use.

Sharing a repository, host, model, or installation does not merge the authority of separate projects. A shared component retains its native responsibilities. Each project retains control of its effective adoption. Updating a shared installation must not silently change another Lykeion's selected materials or behavior. Required contents and versions remain accessible to each project.

## 3. Principles that determine the architecture

### Scientific questions organize the work

A question may require discussion, source reading, modeling, computation, or no immediate execution at all. Tasks are bounded contributions to that inquiry. Completing them does not establish that the question has been answered.

The [research method](foundations/research_method.md) and [decision method](../capabilities/governance/decision_method.md) explain how to choose and challenge an adequate check. The architecture therefore preserves questions, reasons, alternatives, and unresolved premises outside the lifecycle of individual tasks. This allows a useful discussion to continue without creating artificial work merely to keep a task tracker active.

### People determine authority and responsibility

The [roles explanation](explanation/roles_and_authority.md) distinguishes people, actors and agents. People assign scientific and technical responsibilities and decide which effects may be delegated. AI assistance can operate autonomously within a sufficiently defined delegation. New substantive choices and effects beyond that delegation return to the competent authority.

Authority is not inferred from a role name, model, account, task status, or diagram. Clear delegation enables useful autonomy because the agent can distinguish the work it should complete from a decision it must expose.

### Local autonomy is a product property

A Lykeion retains the framework material necessary for its adopted capabilities and controls when common updates enter its environment. Local availability includes instructions, explanations, relevant skills, tutorials, and required example inputs.

This autonomy concerns the relationship with Akademeia. An adopted capability may still depend on an AI provider, a code-hosting service, or a scientific service. Those dependencies must be declared so that an outage has an understandable, limited consequence.

### Complexity follows the scientific project

A small project can begin with an essential path and aggregated responsibilities. Larger groups, concurrent work, more repositories, and stronger interdependencies may justify additional structure.

Only adopted capabilities and their necessary dependencies need operational configuration. Machine-readable data is required where a tool actually consumes it. An otherwise adequate description need not be converted into a universal configuration format.

### Each effective rule has an identifiable home

Common guidance, a template intended for adaptation, the project's effective governance, and the framework's own governance serve different purposes. Keeping those purposes explicit prevents conflicting instructions and duplicated maintenance.

An original may be retained to support comparison without being treated as a second effective rule. A maintained source may have distributed copies, provided their origin, version, and intended use remain clear.

### Evidence supports a particular conclusion

File identity, successful execution, technical compatibility, scientific validity, review, and acceptance answer different questions. The evidence for one does not automatically establish another.

Checks are selected for the claim or effect that depends on them. Accepted evidence is reused while its relevant conditions remain valid. A changed premise reopens the affected conclusion rather than the entire history of a project.

## 4. People, research actors, and AI agents

People hold scientific and organizational authority. Research actors provide AI assistance within a durable scope, including coordination of work with AI agents. Agents carry out the roles and assignments delegated to them.

| Concept | Meaning | What identifies its scope |
|---|---|---|
| Person or researcher | A human participant who formulates, performs, interprets, reviews, or authorizes work | The responsibilities and authority assigned by the project |
| Research actor | A durable bounded AI research responsibility that can continue across conversations and interaction surfaces | Its Greek-letter identity, question or domain, responsibilities, interfaces, exclusions, and conditions of closure |
| AI agent | Software that interprets a role or performs a bounded assignment | Its actual context, instructions, tools, delegated effects, and execution identity |

Research actors normally use **Greek letters** as their identities, such as **α (Alpha)** and **β (Beta)**, accompanied by a definition of their scope. **Demiurge**, the actor responsible for the adoption bridge described in Section 9, is the named exception. Each actor helps people discuss questions, interpret evidence, organize assignments, and assess returned work within that scope. An interaction surface, such as a conversation, is how a person engages the actor. Through explicit continuity, the actor can retain its Greek-letter identity, bounded scope, questions, interfaces, exclusions, and qualified knowledge when that surface changes. A new chat alone changes neither remit nor authority. One question can involve several actors, and one actor can contribute to several questions within its scope.

People define the actor's scope. Reassigning it to a different scope requires the previous scope to have been explicitly closed, declared obsolete, or determined to have no viable continuation. This preserves the meaning of its responsibility and retained evidence.

Agents carrying out executable assignments for one actor keep identities, sessions, and contexts exclusive to that actor. Models, command-line installations, and hosts may be shared. Evidence can be transferred with its qualifications. Execution context and authority do not silently transfer with it.

The map below summarizes the relationships established here.

```mermaid
flowchart TD
 P["People assign authority"] --> A["Actor retains bounded scope across surfaces"]
 A --> G["Agent uses its actual execution context"]
 G --> R["Evidence returned for competent judgment"]
```

Assignment and evidence return preserve separate roles and powers.

### A default catalog of human responsibilities

Akademeia provides a default catalog of eight human role types for a Lykeion. The names carry the Greek intellectual inheritance described in the vision into recognizable modern responsibilities. Actual assignments and decision powers are defined locally.

| Figure | Role | Responsibility and boundary |
|---|---|---|
| Aristotle | Project Leader | Project direction, priorities, and integration within assigned powers. The title does not automatically grant scientific acceptance or technical access |
| Arete of Cyrene | Research coordinator | Coordination of work and returns. Acceptance of task completion or evidence only when assigned |
| Hypatia | Scientific Leader | Scientific method, interpretation, and scientific acceptance within the relevant responsibility |
| Archimedes | Research Driver | Responsibility for the concrete research work. Completion of that work does not automatically authorize acceptance of its own conclusions |
| Leontion | Research Auditor | Critical examination of claims and evidence, with reasoned recommendations. Approval of a remedy remains a separate decision |
| Euclid | Technical Leader | Repositories, technical procedures, and tools within the assigned scope |
| Aspasia | Knowledge Oracle | Making questions, methods, reasons, results, and limits understandable, including teaching their use |
| Eudoxus of Cnidus | Modeling Leader | Mathematical and theoretical formulations, derivations, alternatives, and limits. Formal consistency alone does not establish empirical validity |

The catalog describes responsibilities, not a minimum staffing level. One person can hold several roles. Two labels held by the same person do not create independent review, and the catalog does not impose eight approval stages.

The default configurations allow responsibility to be separated as the work grows:

| Two broad groupings | Four groupings | Eight distinct functions |
|---|---|---|
| Aristotle | Aristotle | Project Leader and Research Auditor |
| Aristotle | Arete | Research coordinator and Knowledge Oracle |
| Hypatia | Hypatia | Scientific Leader and Technical Leader |
| Hypatia | Archimedes | Research Driver and Modeling Leader |

After grouping functions, the group assigns who may recommend, accept task completion, decide scientific interpretation or authorize technical effects. A grouping alone assigns none of those powers. These aggregations support redistribution of work. They do not define a hierarchy of decision authority. Placing research review in Aristotle's grouping does not subordinate critical judgment to the Project Leader's priorities.

The map below summarizes the relationships established here.

```mermaid
flowchart TD
 C["Eight human responsibility types"] --> G["Two or four local groupings"]
 G -->|"Group explicitly assigns powers"| A["Who may recommend, accept, interpret or authorize effects"]
 A --> I["Independent review still requires distinct authorship"]
```

Grouping redistributes responsibilities without creating a hierarchy or independence.

### Human responsibilities within Akademeia

Akademeia's own development and continuity have two named human roles, maintained within Hestia:

| Figure | Role | Responsibility and boundary |
|---|---|---|
| Plato | Project Leader | Direction, priorities, and coordination of Akademeia's development within assigned powers. This responsibility does not confer authority over scientific decisions in the Lykeia |
| Sosipatra | Knowledge Oracle | Making Akademeia's vision, methods, architecture, and maintained knowledge understandable, including teaching their use. Local scientific knowledge remains with the responsible Lykeion |

These roles concern the common framework. Each Lykeion defines its own human assignments and decision powers. **Demiurge**, defined in Section 9, is the specifically named AI research actor for Akademeia's adoption bridge.

```mermaid
flowchart TD
 P["People: assigned authority"] --> A["Actor: durable bounded scope"]
 A --> G["Agent: actual execution context"]
 G --> R["Evidence returned for competent judgment"]
```

Arrows show assignment and evidence return. A change of interaction surface transfers no powers.

## 5. Architectural structure and maintained homes

Akademeia's general repository is distinct from the repositories of adopting scientific projects. Initially, common modules share one general repository. Splitting a module into a separate repository is justified when responsibility, access, or an independent development lifecycle requires it, rather than by modularity alone.

| General area | Purpose | Maintenance boundary |
|---|---|---|
| `docs/` | Vision, architecture, concepts, scientific communication standards, reference material, guides, and tutorials | Common explanations and learning routes remain consistent with the capabilities they describe |
| `capabilities/<name>/` | Capability-specific interfaces, procedures, templates, skills, software, examples, and relevant checks | The structure follows the capability. Not every module requires code or the same subdirectories |
| `hestia/` | Governance and knowledge for developing Akademeia itself | Its assignments and permissions do not become an adopter's governance |
| `examples/` | Complete examples that combine capabilities | Examples apply maintained sources and state their assumptions. They are not competing policy sources |

**Hestia** names the framework's own governance and development home. It can include governance, notes, workbook, and playbook material. It is a document and responsibility boundary, not an actor, human role, or software kernel.

A common source is maintained once and reached from the capabilities that use it. Files required at a particular location by a consumer remain at that location. A **consumer** is the person, agent, or program that reads or uses a capability. A technically elegant directory layout is not useful if that consumer cannot reach the required content.

The map below summarizes the relationships established here.

```mermaid
flowchart TD
 D["Common docs and capabilities"] --> L["Selected material in a Lykeion"]
 H["Hestia internal knowledge"] --> A["Akademeia development"]
 N["Native scientific homes"] --> L
```

Common material and native sources support a local adoption without merging ownership.

### An adaptable Lykeion structure

An adequate existing repository or documentation home is preferred for project coordination. A dedicated repository is acceptable when it provides a clearer responsibility boundary. Scientific repositories do not need to be merged into it.

| Suggested local home | Content |
|---|---|
| `README.md` | Project identity, scientific purpose, sources, and first useful route |
| `governance/` | Effective local responsibilities, actor scopes, repository membership, and rules |
| An existing scientific note, or `workbook/notes/scientific_note.md` | The scientific argument and its supporting evidence |
| `workbook/README.md`, or an existing knowledge collection | Reusable knowledge, references, conditions, and qualifications |
| `playbook/README.md`, or an existing procedural entry point | Routes to the maintained procedures actually used |
| `docs/tutorials/` | Entry to adopted general lessons and project-specific learning |
| `akademeia/`, or an equivalent maintained location | Selected common material and its relationship to the local adoption |

This is a useful starting structure, not a requirement to create empty files for unused capabilities. Existing competent locations are reused.

The selected common material can include general documentation, tutorials, capability modules, and example inputs. The Lykeion need not mirror the entire Akademeia repository. Its own governance, data, credentials, scientific notes, and results remain in their competent homes.

Native repositories may be connected through stable identities and declared locations. An advanced option includes them as **Git submodules**: the coordinating repository records selected revisions while the included repositories retain their histories and policies. Selecting a revision establishes which content is intended. It does not establish compatibility or scientific validity. Non-Git sources remain connected through appropriate native mechanisms.

```mermaid
flowchart TD
 D["Selected common material and version"] --> L["Group's chosen competent local home"]
 N["Native inputs and scientific notes"] --> L
 G["Group chooses effective instructions and rights"] --> L
 H["Hestia internal knowledge"] --> A["Common Akademeia development"]
```

Arrows show use. Internal development knowledge and native scientific ownership remain distinct.

## 6. Governance as a capability and a local decision

Akademeia provides a capability for constructing and maintaining governance. It contains explanations, examples, adaptable templates, and supporting tools. A Lykeion uses that material to define governance suitable for its scientific project.

Three objects remain distinct:

| Object | Purpose |
|---|---|
| General governance material | Teaches and supports construction of local governance |
| Effective Lykeion governance | States the responsibilities, decisions, repository membership, and applicable rules of that project |
| Hestia governance | Governs development of Akademeia itself |

A template intended for adaptation becomes effective through a local decision in the competent home. Its retained origin supports future comparison. It is not loaded as a second competing set of local instructions.

```mermaid
flowchart TB
  TEMPLATE["Common governance material"] --> ADAPT["Local adaptation"]
  CHOICES["Project choices and native policies"] --> ADAPT
  ADAPT --> EFFECTIVE["Effective local governance"]
  TEMPLATE --> ORIGIN["Retained origin"]
  ORIGIN --> COMPARE["Update comparison"]
  EFFECTIVE --> COMPARE
  EFFECTIVE --> CONSUMER["Instructions used by the consumer"]
```

*Figure 2. One effective local governance, with its origin preserved for comparison. A template may be adapted into several native documents. The diagram does not require one-to-one file correspondence.*

Local governance identifies the participating repositories and scientific sources, their responsibilities, the actors' scopes, how work is delegated, and who can review, accept, integrate, or publish the relevant results. The level of detail follows the project's complexity.

An instruction file being present is not evidence that a consumer used it. The adoption must provide a meaningful route from the effective rule to the person or agent expected to follow it. Preserving origin and selecting effective instructions are complementary requirements.

## 7. Capabilities as usable units

A **capability** is a supported way of accomplishing a research or technical purpose. It may be a method, guide, template, skill, program, or combination of these.

Every capability proposed, offered, or supplied has a **capability interface**: the information its intended users need to decide whether and how to adopt it. This is broader than a software application programming interface (API).

| The interface explains | Why the information is needed |
|---|---|
| Purpose and intended user | To connect the capability to a real research or maintenance need |
| Preconditions, inputs, and access | To distinguish an applicable use from an attractive but unsupported one |
| Outputs, effects, and authority boundaries | To understand what is prepared, changed, or merely proposed |
| Dependencies and relevant versions | To assess the actual combination being adopted |
| Use, tutorials, and examples | To make the capability learnable and usable |
| Local customization and update behavior | To preserve project choices as common material evolves |
| Maintainers, support, and limits | To identify who maintains the content and what its evidence establishes |
| Failure and recovery behavior | To preserve valid work and identify the operation that cannot safely continue |

These explanations can live in an existing README, guide, or maintained procedure. A separate form for every file is unnecessary. A proposed capability describes what remains to be decided or demonstrated. A distributed capability describes the support justified for its stated version and use.

The map below summarizes the relationships established here.

```mermaid
flowchart TD
 I["Purpose, inputs and access"] --> U["Use with declared dependencies and authority"]
 U --> O["Outputs, effects and limits"]
 O --> R["Maintenance and recovery"]
```

A capability interface makes its actual use and support conditions inspectable.

### Learning is part of the interface

Tutorials are part of the capability, including their necessary inputs and expected observations. Documentation that points to an inaccessible exercise does not provide a complete learning route.

A Lykeion can reuse a locally available general tutorial, add a project-specific exercise, or maintain a local variant when its method differs. A change of input paths alone rarely justifies duplicating the entire general lesson. A substantive methodological change does require a clearly maintained local explanation.

The distinction between tutorials, practical guides, reference material, and conceptual explanation follows the reader's need. Learning a method, solving an operational problem, looking up a contract, and understanding a design should lead to the appropriate form of documentation.

```mermaid
flowchart TD
 C["Selected learning route and required inputs"] --> D{"Does the local method differ?"}
 D -->|"Only file location differs"| G["Use available common lesson with local paths"]
 D -->|"Substantive method variant"| L["Maintain local explanation and suitable exercise"]
 G --> V["Check usable route and declared support"]
 L --> V
```

The arrows summarize the capability interface. A catalog entry alone establishes no operational support.

## 8. Scientific knowledge and continuity

The project needs several forms of documentation because they answer different questions. Their boundaries prevent a task board, an archive, or a conversation from becoming the sole memory of the research.

| Document or surface | Question it answers | Maintained content |
|---|---|---|
| Scientific note | What are we trying to understand, and what follows from the evidence? | Question, definitions, assumptions, sources, method, results, alternatives, reasons, and limits |
| Workbook | What knowledge can be reused, under which conditions? | Useful results and references, their status, applicable conditions, limitations, and supersessions |
| Playbook | Where is the maintained procedure for this operation? | Routes to the competent procedure without duplicating it |
| Task report | What happened in this particular attempt? | Inputs and versions consumed, operations, observations, results, checks, and unresolved issues |
| Governance | Who is responsible and authorized to decide or act? | Assignments, scopes, rules, and relevant decision authority |
| GitHub Projects, when adopted | How do people, questions, work, dependencies, and project evolution connect? | Coordination and access to maintained decisions, reasons, evidence, and outcomes |

A **canonical home** is the competent place to maintain a particular content and its version. It need not be the same repository for every document. GitHub Projects may hold appropriate coordination information and point to scientific or technical sources. It does not replace their authority.

The person or actor producing or reviewing reusable knowledge maintains the relevant workbook content within its responsibility. A playbook entry changes when the route to a maintained procedure changes. This work belongs with the activity that creates the knowledge, rather than passing through a universal documentation coordinator.

The map below summarizes the relationships established here.

```mermaid
flowchart TD
 N["Complete scientific note"] --> W["Workbook: qualified result and version"]
 W -->|"When a procedure route is useful"| P["Playbook: route to maintained procedure"]
 R["Attempt report and bounded decision"] --> W
```

Knowledge, navigation, actual work and decisions preserve different parts of continuity.

### A question can outlive its tasks

```mermaid
flowchart TB
  QUESTION["Scientific question"] --> STUDY["Discussion and source reading"]
  STUDY --> NEED{"Bounded work needed?"}
  NEED -->|No| NOTE["Scientific understanding"]
  NEED -->|Yes| TASK["Authorized assignment"]
  TASK --> RESULT["Result and evidence"]
  RESULT --> REVIEW["Review of the result"]
  REVIEW --> DECISION["Decision within assigned authority"]
  DECISION --> NOTE
  NOTE --> OPEN{"Question resolved?"}
  OPEN -->|No| QUESTION
  OPEN -->|Within stated limits| RECORD["Record the conclusion and limits"]
```

*Figure 3. Scientific inquiry and bounded execution. The routes describe possible work, not an obligation to create a task or seek a new approval for every discussion. A reported result reaches a scientific conclusion through the relevant judgment, not through completion status alone.*

When a conversation or collaborator changes, the recipient acquires the current question, effective responsibilities, relevant sources, accepted results, unresolved premises, and any uncertain effects. This continuity should be selective but substantive: an index helps locate evidence. It does not replace reading the material needed for the decision.

Transfer of context, transfer of responsibility, and authorization of new work are distinct. A new session preserves effective decisions without duplicating their effects.

### An illustrative scientific consequence

Consider repeated measurements of a common quantity. Let each measurement have an independent, mean-zero statistical error with variance $\sigma^2$. Let all measurements share one mean-zero calibration offset, independent of those statistical errors, with variance $c^2$. With $n$ equally precise measurements, the variance of their mean is

$$
\operatorname{Var}(\overline{x})=\frac{\sigma^2}{n}+c^2.
$$

Here $n$ is the number of measurements, and $\sigma$ and $c$ are standard uncertainties in the same units as the measured quantity. Variances have those units squared. The relation assumes the stated independence and a common calibration contribution. It is an illustrative model, not an empirical result for a particular experiment.

More measurements reduce the statistical term but do not reduce a calibration contribution held fixed. Deciding between more data and better calibration therefore requires more than a successful averaging task. The relevant calibration source, assumptions, achievable improvements, and resource costs must be available to the people making that decision.

If the source cannot be accessed, the next step concerns access. If it is accessible but leaves a necessary correlation undetermined, the gap is scientific. If new data also constrain the calibration, the fixed-calibration premise changes. In each case, the already valid calculation remains useful within its scope. This is the kind of reasoning that the documentation and responsibility structure must preserve. The [research method](foundations/research_method.md), [argument guide](how_to/develop_and_document_a_research_argument.md) and [maintenance guide](how_to/maintain_workbook_and_playbook.md) supply the documentary route without making this calibration model a required exercise.

The map below summarizes the relationships established here.

```mermaid
flowchart TD
 N["More independent measurements"] --> S["Statistical variance decreases"]
 C["Common calibration held fixed"] --> T["Shared contribution remains"]
 S --> D["Compare feasible reductions and costs"]
 T --> D
```

The fixed shared contribution explains why a successful mean does not select an intervention.

## 9. Adoption, adaptation, and the Demiurge

Adoption is the work of relating common capabilities to a real project: its repositories, procedures, scientific sources, responsibilities, and chosen tools. It includes continued maintenance, not just initial setup.

[Set up or update a Lykeion](../capabilities/adoption/README.md) from a shared note or project page. Choose a coordination home separately from the way each source version is recorded.

The adoption bridge combines three forms of support:

| Support | Contribution |
|---|---|
| Guide, examples, and standard prompts | A comprehensible manual path and reusable ways to request the relevant work |
| Integration skill | Assistance with reconnaissance, interpretation, adaptation, and identification of missing decisions |
| Bounded generation and comparison tools | Defined transformations of selected material, configuration, references, and version differences |

A **skill** packages a reusable method for an AI environment, potentially with instructions, references, and tools. Its presence in a repository does not establish that an agent loaded or followed it. The integration skill uses the maintained adoption method rather than introducing a parallel method.

The bridge can begin with an incompletely organized project. It discovers what exists and exposes missing choices instead of requiring a complete configuration before reconnaissance. Its outputs distinguish applied changes, proposed adaptations, and unresolved questions.

**Demiurge** is the Akademeia research actor responsible for this bridge and its associated toolset. The name evokes the articulation of a general design in a particular realization. Within the framework it denotes this bounded responsibility. Demiurge works with capability maintainers and project maintainers. It does not govern the Lykeia, maintain every local service, or become necessary to their normal operation.

Adapting a governance template to a project's responsibilities is ordinary use. Directly rewriting adopted common instructions is also supported as an advanced path, with additional responsibility for understanding and maintaining the variant.

The manual route remains usable. Automation is valuable where it reduces repeated, well-defined work or prevents a concrete omission while preserving the project's choices. Its benefit is not established by the number of generated files. A useful comparison considers the same adoption and subsequent update, including human work, errors, conflicts, and maintenance.

## 10. Prompt Desk, skills, and delegated work

The **Prompt Desk** supports interaction between people and research actors. It helps a person select and adapt a request appropriate to the purpose: discussion, source acquisition, planning, execution, explanation, review, continuity, or maintenance.

The prompt's natural-language content remains the responsibility of its author. Modular topic blocks provide useful structure, and a **workgraph** shows the dependencies, alternatives, and possible outcomes of the described work. A workgraph is a diagram of the assignment. It does not confer authority or make two operations independent merely because an arrow is absent.

Method skills make maintained practices usable in supported AI environments. A consumer may need the complete relevant instructions rather than a link it cannot open. Changes in packaging or delivery must preserve the method, authority boundaries, and limits.

A bounded assignment identifies its purpose, scope, inputs, permitted effects, expected result, evidence, and stopping conditions. Delegation can include the whole technical cycle through execution, evidence retrieval, and review. Operations already covered by that delegation do not require repeated human launch decisions merely because they occur in separate steps.

Review evaluates a claim against its evidence and applicable criteria. **Acceptance** is the decision by the competent authority that a result is accepted for a stated purpose and scope. Technical completion, review, scientific acceptance, repository integration, and publication remain distinguishable. Naming the same person or agent differently does not create independent review.

## 11. Versioning, compatibility, and recovery

The distribution model uses general releases identifying the content offered by Akademeia's modules. A Lykeion selects the capabilities it needs and may update modules selectively, together with their necessary dependencies.

The effective adoption must remain understandable through the common version, local configuration or personalization, consumed module versions, and actual consumer. This relationship can be recorded in the project's existing maintained description. It does not require a new universal registry.

### Compatibility has an evidence basis

| Evidence situation | Meaning |
|---|---|
| Compatibility observed for a stated combination | Behavior has been checked within identified inputs, conditions, versions, and consumer |
| Compatibility declared by a maintainer | The maintainer supports the claim with a stated basis and limitations. It is distinct from a test performed in the local project |
| Known incompatibility | A concrete conflict prevents the dependent use until addressed |
| Combination not verified | No observation of compatibility is claimed. Only the evidence material to the intended use needs to be resolved |

These descriptions are not a universal certification scale. An unverified combination is not automatically incompatible. A successful text merge or a set of individually reviewed modules does not establish the behavior of the local combination.

Updates compare the previous common content, the current local content, and the proposed common content. The comparison must preserve scientific and organizational choices that do not appear in the common version.

```mermaid
flowchart TB
  OLD["Previous common content"] --> COMPARE["Compare content and intent"]
  LOCAL["Current local content"] --> COMPARE
  NEW["Proposed common content"] --> COMPARE
  COMPARE --> DEP["Affected dependencies and consumer"]
  DEP --> CONFLICT{"Conflict or material evidence gap?"}
  CONFLICT -->|Yes| KEEP["Preserve valid use and expose the issue"]
  CONFLICT -->|No| PREPARE["Prepare the selected update"]
  KEEP --> RESOLVE["Competent decision or targeted evidence"]
  RESOLVE --> DEP
  PREPARE --> APPLY["Apply within the authorized scope"]
  APPLY --> OFFER["Updated material available"]
  OFFER -->|"Check actual selection and use"| CHECK{"Did the recipient use this edition?"}
  CHECK -->|"Verified"| USED["Observed use under checked conditions"]
  CHECK -->|"Unknown"| OPEN["Use remains open"]
  CHECK -->|"Different edition"| OTHER["Trace the active route"]
```

*Figure 4. Selective update with local choices preserved. Availability alone leaves adoption open. Follow the arrows to the recipient and identify the edition actually used. The comparison concerns relevant content, behavior, dependencies, and authority. It is not a promise of automatic semantic merging or a global transaction across repositories.*

An origin must remain available as useful content, in retained history or another identified local form. A URL or digest alone does not preserve the material needed for comparison.

### Uncertain effects require a different kind of recovery

Restoring a file version cannot establish whether a remote update, deposit, or submission occurred. When a response is uncertain, retain the identity of the same object or attempt and inspect its native state or receipt before repeating.

```mermaid
flowchart TB
  UNCERTAIN["Uncertain operation outcome"] --> ID["Retain the same object or attempt identity"]
  ID --> READ["Read native state or receipt"]
  READ --> STATE{"What is established?"}
  STATE -->|Effect occurred| RECORD["Record the observed effect"]
  STATE -->|Confirmed absent| AUTH["Check the remaining authorization"]
  STATE -->|Still uncertain| HOLD["Hold the dependent repetition"]
  RECORD --> JUDGE["Review or reuse within scope"]
  AUTH --> RESUME["Resume authorized work"]
  HOLD --> INDEPENDENT["Continue independent work"]
```

*Figure 5. Recovery of knowledge about an effect. Occurrence is distinct from correctness and acceptance. A missing response or receipt alone does not establish absence.*

Valid partial results remain available. Uncertainty limits the repetition that depends on it. It need not stop independent work. Each capability uses its maintained recovery mechanism. The architecture does not require a central transaction log or promise a global rollback.

## 12. Development and coordination across repositories

Research software can involve a small team with many tightly coupled repositories, or a large team with relatively independent components. Group size alone does not determine the appropriate workflow. Concurrent contributions, repository ownership, interface dependencies, and scientific consequences also matter.

Akademeia includes a [guide to developing and integrating contributions](how_to/develop_and_integrate_contributions.md), a [pull request template](../.github/pull_request_template.md) and [single and coupled repository cases](../capabilities/governance/examples/contribution_lifecycle/README.md). A **pull request** is a proposed change submitted for review and integration in a code-hosting workflow.

The author uses the template to explain the problem, scientific or technical reason, resulting behavior, relevant evidence, and limitations. Use review notes when dependencies, scientific assumptions, operational effects or maintenance affect the decision. The framework does not impose a branch or pull request for every task or agent.

| Situation | Design concern |
|---|---|
| Small project with limited concurrency | Keep the integration route and responsible decision clear without unnecessary branch structure |
| Several contributors changing related components | Identify ownership, review responsibility, dependency order, and the combination being prepared |
| Strong dependencies across repositories | Preserve usable intermediate versions or distinguish the candidate combination from the one currently in use |
| Repository shared by different projects | Respect native policy and make each project's selected version and local consequences explicit |

A producer may be integrated before its consumer when backward compatibility allows it. A consumer may precede a producer when it supports both interfaces. If no intermediate combination is usable, the candidate remains separate until the relevant joint adoption. Merged changes do not prove which combination is actually running.

GitHub Projects provides an optional coordination capability for people, actors, and agents. It supports both work coordination and access to the documentary evolution of the scientific project and its repositories: questions, alternatives, reasons, decisions, evidence, versions, limitations, and supersessions.

Authorized agents can read and make bounded updates within their assigned scope. Updates must be identifiable and observable. Uncertain responses are reconciled against the same object, and concurrent changes are not silently overwritten. A project-board status can refer to an acceptance decision but does not create it.

The coordination environment for developing Akademeia and that of an adopting Lykeion are separate instances with separate responsibilities.

## 13. Product provision and support boundaries

The product is designed to offer a broad modular provision while allowing a Lykeion to adopt only what it uses. A capability's optional status for an adopter does not erase a release commitment to supply that capability.

### Essential provision

The foundation comprises a usable manual route, guidance for local governance and repository integration, and a complete scientific-note example. It also includes bounded assignment, return, review, and acceptance, together with continuity, workbook/playbook practices, method skills, and the Prompt Desk, including an offline form. Tutorials and required inputs accompany the corresponding capabilities.

The [development materials](../capabilities/adoption/README.md) support direct reading and practice. Automatic skill discovery and adoption by a group require separate observations. The initial adoption bridge includes guidance and examples, standard prompts, an integration skill, and bounded generation/comparison tools. The bridge must also let a group identify its own repositories, connect them to its procedures, and maintain those connections as the project changes.

### Provider examples

The architecture supports different AI providers without assuming identical products, interfaces, or behavior. **Open-weight models** make trained model parameters available. The runtime that executes them, tools, access, and conditions of use remain distinct choices.

| Provider family | Initial support commitment | Limit |
|---|---|---|
| OpenAI | A complete reference path covering discussion, continuity, relevant instructions or skills, bounded execution where offered, returned evidence, and review | Support belongs to the identified combination of surfaces, versions, and tools |
| Anthropic | A complete conversational example and a bounded practical demonstration of context acquisition, applicable instructions, discussion, and review | Technical execution is claimed only where demonstrated |
| Google | The same minimum conversational scope, with an identified example and practical demonstration | No assumed equivalence of APIs, persistence, tools, or access |
| Open-weight models | General guidance on model, runtime, context, tools, access, and delivery of instructions | A practical demonstration, when included, qualifies only the selected installation |

These are product commitments, not claims that every path is currently operational. An unavailable surface limits the support that can be demonstrated. It does not invalidate an independent base. Release descriptions must make any change in promised support explicit.

### Advanced technical capabilities

**Model Context Protocol (MCP)** provides a possible interface through which AI environments access external tools and resources, as described in its [architecture overview](https://modelcontextprotocol.io/docs/learn/architecture). In this architecture, reading evidence, depositing material, and executing work are separate capabilities with their own dependencies and authorizations.

The initial advanced provision includes a reusable MCP setup and an operational reference for a complete delegated cycle through review, alongside a path with human-controlled launch. Reader availability, a successful deposit, an actual transfer, and an executed task are different observations.

Additional technical support includes mechanical prompt checks and review of transferred evidence packages against an independently specified description of their expected contents and identity. Mechanical checks establish their stated technical properties. They do not certify scientific adequacy or authorize an effect.

Utilities for copying execution material or supporting production handoffs are included where the selected installation or offered use needs them. A network tunnel is an installation option when required for connectivity, not a prerequisite for the whole framework. These details belong to the capability's maintained interface and setup guide.

## 14. Quality, tradeoffs, and limits

The architecture aims to improve comprehension, continuity, local autonomy, and effective delegation. These benefits depend on how people and tools use the material. The existence of a catalog or successful example does not measure their general impact.

| Quality concern | Architectural consequence | Tradeoff or failure to avoid |
|---|---|---|
| Scientific intelligibility | Notes connect questions, sources, assumptions, method, evidence, and limits | A collection of identifiers or statuses can obscure the argument |
| Local autonomy | Adopted materials remain available and updates are deliberate | Local variants require maintenance. A hidden mutable dependency can defeat autonomy |
| Clear responsibility | People define scope, authority, and the boundaries of delegation | Names and organizational structure can give a false impression of independent review |
| Composability | Capabilities state dependencies, support, and the effective consumer | Individual correctness does not guarantee a correct combination |
| Proportionate validation | A check protects a concrete conclusion or operation and is reused where valid | Repeated broad validation can consume effort without improving the decision |
| Recoverability | Preserve prior content, native operation identities, and valid partial results | Repeating an uncertain operation can duplicate effects |
| Learnability | Tutorials, examples, and essential defaults accompany capabilities | A technically complete package can remain unusable without the author's help |
| Maintainability | Knowledge stays with its competent maintainer and route | Duplicate procedures or competing rules create avoidable drift |

Scientific communication is itself a quality requirement. A report defines the object and scope of its claims, relevant quantities and units, uncertainty assumptions, populations and denominators, and the distinction between observation and inference. It explains what the result changes and what remains unsupported.

Validation is applied at the point where it protects the decision. Exact-content checks are appropriate for an identity or transfer claim. They do not replace scientific reasoning. A small documentation repair need not reopen accepted arithmetic. If an input, scientific assumption, or consumed contract changes, the dependent conclusion is reassessed.

The product evolves by adding or improving modular capabilities with usable interfaces. A local improvement becomes a candidate common contribution when its value, assumptions, dependencies, and maintenance can be explained beyond the originating project. Adoption remains a decision of each Lykeion.

## 15. Documentation approach and references

This document combines a durable project vision with architectural context, responsibility boundaries, structural choices, important interactions, and their consequences. Operational manuals and release-specific reference material complement it.

### Architectural documentation

The following sources inform its presentation, rather than imposing additional requirements on an adopting project:

- [arc42: Template Overview](https://arc42.org/overview/) — a useful framework for relating goals, context, structure, interactions, decisions, quality, and risks.
- [HtmlSanityCheck: architecture documentation](https://examples.arc42.org/systems/htmlsc/) — a worked example of making user purpose, component responsibilities, and implementation limits explicit.
- [C4 model: System Context Diagram](https://c4model.com/diagrams/system-context) — guidance for showing people, the system in scope, and neighboring systems before low-level detail. The figures here are conceptual Mermaid views, not a claim of formal C4 conformance.
- [rust-analyzer: Architecture](https://rust-analyzer.github.io/book/contributing/architecture.html) — an example of connecting an overall model with boundaries and properties that must remain true.
- [Diátaxis](https://diataxis.fr/) — a basis for distinguishing tutorials, practical guides, reference, and explanation by the reader's need.

The design choices and diagrams presented here are specific to Akademeia. The external examples supply documentation techniques, not evidence that Akademeia's future implementations or scientific uses are already validated.

### Cultural references

- [Plato, *Timaeus*](https://classics.mit.edu/Plato/timaeus.html), especially 27d–29b. English translation by Benjamin Jowett, Internet Classics Archive — the intelligible model, the crafted world, and the figure of the Demiurge.
- [“Plato: The Academy,” Internet Encyclopedia of Philosophy](https://iep.utm.edu/plato-academy/), especially “The Academy in Plato's Time” — the community, its activities, and the limits of reconstructing its organization.
- [“Aristotle,” Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/aristotle/), “Aristotle's Life” — the Lyceum and the range of its inquiries.
- [Homeric Hymns 24 and 29, “To Hestia,” in *Mythoi Koinoi*](https://pressbooks.bccampus.ca/greekromanmyth/chapter/the-household/), translation by H. G. Evelyn-White, adapted by L. Zhang and P. Rogak — the hearth and the shared dwelling.
- [“Parmenides,” Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/parmenides/), “Life and Writings” — Elea and the intellectual setting of Magna Graecia.
