# Workbook entry — optional annotated template

Use these prompts to check an existing adequate record or draft a needed one. Adapt its form to the reader, and remove commentary after filling it. Five templates do not require five records per discussion. The [filled counterpart](../../../hestia/workbook/references/documentation_contributions.md) shows the elements in context.

## Result and authoritative location

Locate the useful result or external original at its competent home and version. A reference need not copy it. Compare the historical and current reference in the counterpart with the [documentation rationale](../../../hestia/workbook/notes/documentation_design.md).

```mermaid
flowchart TD
 R["Useful result"] --> H["Authoritative home and exact version"]
 H --> C["Custodian retains original"]
```

The reference locates a result without replacing its competent source.

## Source, status and conditions

Record actual evidence, received/proposed/accepted/superseded state, applicable decisions and reuse conditions. Compare historical text acceptance, later candidate status and their distinct evidence locations.

```mermaid
flowchart TD
 E["Actual evidence and decisions"] --> S["Received, proposed, accepted or superseded"]
 S --> C["Conditions for valid reuse"]
```

Status derives from evidence and competent decisions, without automatic promotion by recency.

## Limits and supersession

Name the precise claim replaced, what survives and its owner. For a lesson add the justified indication and a counterexample. Compare the qualified design indication and counterexample in the rationale. State explicitly when no prior conclusion is superseded.

```mermaid
flowchart TD
 N["New qualified result"] --> P{"Earlier claim superseded for a specified use?"}
 P -->|"No"| F["No supersession; a first record has no predecessor"]
 P -->|"Yes"| O["Name exact earlier claim replaced and specified use"]
 O --> K["Keep surviving evidence and its conditions available"]
 F --> K
 K --> L["Limits, owner and lesson counterexample"]
```

A first qualified record has no predecessor to supersede. A new record can also retain an earlier claim without superseding it. If a result replaces an earlier claim, name that claim and the specified use. Keep surviving evidence available with its conditions.
