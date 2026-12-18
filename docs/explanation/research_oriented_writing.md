# Research-oriented writing

A reader must be able to challenge a conclusion. State the object, question, original source version, assumptions, method, supporting and contrary evidence, interpretation and limit. Keep the first missing premise beside the conclusion it controls. A caption must retain the decisive qualification even when read alone. Read a title and its next paragraph together: does the observation warrant the causal claim the title promises? A difference permits proposing a cause, but attribution needs evidence distinguishing it from feasible alternatives. If those alternatives remain compatible, retain only their common conclusion and identify the deciding observation. A correct table cannot rescue an unsupported causal headline.

```mermaid
flowchart TD
 O["Object and question"] --> M["Source, assumptions and method"]
 M --> E["Evidence and strongest objection"]
 E --> C["Conclusion with its limit"]
 C --> R["What would change this conclusion?"]
```

The arrows represent the argument a colleague reconstructs, including an adverse or unresolved outcome. Use the [practical guide](../how_to/develop_and_document_a_research_argument.md) to apply it and the [documentation approach](documentation_approach.md) to choose the form.

## Define quantities before interpreting them

Define the population, selection, quantity, symbol, unit, sign, reference, ordering and precision where first material. A count needs the object counted. A fraction needs its denominator. A variance has squared units. A difference needs its direction. An uncertainty needs the quantity, model and correlations it describes. A ratio with a zero denominator needs a specified treatment. Preserve saved precision without adding physical significance. Selection defines which objects enter, while counts and weighted sums describe different contributions. Normalization and correlations can change the interpretation. If both weights and a scale change, their total difference does not isolate the scale contribution. Hold the other inputs fixed to assess its direct effect, and distinguish it from responses of other parameters.

```mermaid
flowchart TD
 Q["Quantity"] --> D["Definition, population and selection"]
 D --> U["Units, normalization and denominator"]
 U --> C["Compare scale changes with other inputs fixed"]
 C --> I["Interpret direct effect under these conditions"]
```

A value without these relationships can answer a different question. The [simulation note](../../examples/drell-yan/README.md) distinguishes mass, squared mass, reconstructed and generated objects, and event versus pair counts.

## Distinguish an observation from a decision

Describe technical status through the object, action actually checked, missing check, consequence and remaining usable result. A documentary reading cannot establish runtime behavior. A saved output is an observation about its source. An explanation connects observations through assumptions. A command ending successfully does not show that the requested behavior occurred. Independent review challenges the connection. Assigned people decide scientific interpretation, task acceptance and later integration within their remits. Use an adequate native note rather than copying it into a form.

```mermaid
flowchart TD
 O["Observed source or behavior"] --> I["Interpretation under assumptions"]
 I --> V["Review against alternatives"]
 V --> D["Competent bounded decision"]
```

The steps supply different evidence and powers. Compare text with delivered tables, formulas and diagrams. Inspect narrow and desktop views when possible, and state uninspected views. Correct syntax alone does not establish readability. A claim of better learning or saved time needs comparable use observations, beyond a worked argument.
