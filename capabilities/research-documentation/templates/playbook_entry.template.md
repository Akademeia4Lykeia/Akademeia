# Playbook entry — optional annotated template

Use these prompts to check an existing adequate record or draft a needed one. Adapt its form to the reader, and remove commentary after filling it. Five templates do not require five records per discussion. The [filled counterpart](../../../hestia/playbook/README.md) shows the elements in context.

## Need and recipient

Describe the goal and who needs this route. Compare Hestia’s author/reviewer argument route with its maintainer knowledge route.

```mermaid
flowchart TD
 N["Need a recipient must satisfy"] --> G["Goal for this route"]
 G --> P["Choose maintained procedure"]
```

The route serves a recipient and a goal.

## Inputs and access

Identify necessary versions, access, authority and local conditions. Compare each row’s originals, versions, access and permitted effects before following its guide.

```mermaid
flowchart TD
 I["Required originals and versions"] --> A{"Access and authority sufficient?"}
 A -->|"Yes"| P["Use procedure within scope"]
 A -->|"Missing source"| R["Ask source custodian or provenance holder"]
 A -->|"Missing permission"| D["Ask competent effect authorizer"]
```

Access and authority are separate prerequisites for action. The source custodian resolves unavailable originals, the evidence holder supplies missing observations, and the competent decision maker resolves permission. Stop only the dependent operation.

## Maintained procedure and result

Link the one maintained procedure, describe the expected result and its limits. Do not copy its command list or confer effects. Follow the argument row to a reasoned answer or open question and the maintenance row to a checked reference, retaining their different limits.

```mermaid
flowchart TD
 L["Link to one maintained procedure"] --> R["Recognizable result"]
 R --> C["Check limits before reuse"]
```

The route describes a result while instructions stay with their maintained owner.
