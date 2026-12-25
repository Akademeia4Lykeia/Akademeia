# Research-oriented writing

A reader must be able to challenge a conclusion. State the object, question, original source version, assumptions, method, supporting and contrary evidence, interpretation and limit. Keep the first missing premise beside the conclusion it controls. A caption must retain the decisive qualification even when read alone. Read a title and its next paragraph together. Does the observation warrant the causal claim the title promises? A difference permits proposing a cause, but attribution needs evidence distinguishing it from feasible alternatives. If those alternatives remain compatible, retain only their common conclusion and identify the deciding observation. A correct table cannot rescue an unsupported causal headline.

A heading that names a cause invites readers to take the explanation for granted. Even two adjacent sentences can suggest that the first event caused the second. Ask what links them. Keep independent observations parallel. If a reviewer found a correction in the reply and the original wording in the draft, each finding required its own inspection. An arrow between them could suggest that one proved the other.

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

For a description, stop once the value is clear. The [simulation table](../../examples/drell-yan/README.md#pair-6) gives a reconstructed dimuon mass of 31.6 GeV at source position 6 among events with exactly two reconstructed muons. Reading that value requires no scale variation.

For attribution, specify the comparison. Suppose the expected event count in one bin equals the sum of weights times a final scale factor. With the selection unchanged, the sum rises from 100 to 110 and the factor from 1.00 to 1.20. The prediction rises from 100 to 132 events. Of that increase of 32 expected events, changing the factor alone adds 20 at the original sum or 22 at the new sum. A caption needs to say which sum stayed fixed.

A discrepancy may explain **why** the team changed the factor. Bringing the prediction closer to a reference may be their **goal**. To show **what happened**, compare the absolute deviations from the same reference before and after the change with the other inputs fixed. If the uncertainty on that comparison leaves the direction open, report that limit.

```mermaid
flowchart TD
 Q["Quantity"] --> D["Definition, population and selection"]
 D --> U["Units, normalization and denominator as applicable"]
 U --> A{"What do you need to know?"}
 A -->|"Describe a value"| V["Read it for the stated selection"]
 A -->|"Isolate a scale effect"| C["Choose a reference and hold other inputs fixed"]
 C --> I["Compare predictions as only the scale changes"]
```

A value without these relationships can answer a different question. The [simulation note](../../examples/drell-yan/README.md) distinguishes mass, squared mass, reconstructed and generated objects, and event versus pair counts.

## Distinguish an observation from a decision

A scientific claim needs evidence that distinguishes its explanation from an alternative. A claim of completed work needs the actual request, authority to act and evidence of what happened to the specified object. When an AI assistant offers both judgments, check each against its own source.

The [simulation discussion](../../examples/drell-yan/README.md#discussion-without-an-assignment) now separates two questions that an earlier edition left under the phrase “this sentence.” What would count as evidence for each claim?

* **“The low mass establishes a reconstruction error.”** Return to the [selection and table](../../examples/drell-yan/README.md#source-selection-and-one-table). Two sums of the same inputs can agree while both omit neutrinos. For that same pair at position 6, the note reports [matches and parents](../../examples/drell-yan/README.md#read-the-distribution-and-trace-the-unusual-pair) in saved cells 32 and 34. Tau decays can account for the low mass. The mass alone neither proves an error nor rules out every error.
* **A correct opinion leaves a requested, authorized edit incomplete while the designated draft remains unchanged.** Return to the [request and the evidence of the edit](../how_to/develop_and_document_a_research_argument.md#challenge-the-conclusion-and-complete-the-requested-work). Compare the entrusted copy before and after. If the request was only for advice, the opinion and its reasons can suffice.

Describe technical status through the object, action actually checked, missing check, consequence and remaining usable result. A documentary reading cannot establish runtime behavior. A saved output is an observation about its source. An explanation connects observations through assumptions. A command ending successfully does not show that the requested behavior occurred. Independent review challenges the connection. Assigned people decide scientific interpretation, task acceptance and later integration within their remits. Use an adequate native note rather than copying it into a form.

```mermaid
flowchart TD
 O["Observed source or behavior"] --> I["Interpretation under assumptions"]
 I --> V["Review against alternatives"]
 V --> D["Competent bounded decision"]
```

The arrows trace questions for review. They grant no authority. Likewise, “may” gives an option, “must” imposes a requirement and “prefer” recommends one permitted route. Check the applicable instruction before changing one verb to another.

## Check what the reader receives

Choose a tree to show containment, a diagram to connect objects, a flowchart to show choices or a table to match exact values. Explain which way to follow the arrows and whether they show sequence, support or permission. One explanation can cover a whole chain. Label individual branches where the conditions differ.

Read the title, abstract, slide, figure, caption and table headings separately. Would a reader seeing only one of them know the limit? “The note documents ancestry for one of six selected pairs. The frequency of tau ancestry remains unknown.” Compare each view with the evidence, then read them together.

Compare the delivered version with the source at narrow and desktop widths. Follow the reading order. Check formulas, signs, units, axes, values and labels for clipping, overlap and contrast. Trace a value back to its row and column headings. Follow each link from the reader's question to the needed premise and back. Say which views you could inspect. A claim of better learning or saved time needs comparable use observations beyond a worked argument.
