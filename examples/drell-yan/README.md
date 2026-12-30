# Does a low dimuon mass establish a reconstruction error?

New to [L1](../../docs/tutorials/l1.md)? Record your first answer before reading this note. Return to [the tutorial index](../../docs/tutorials/index.md) or resume D with the [script](l1.py) or [notebook](l1.ipynb). The local exercise reads a separately supplied Coffea sample. The [notice below](#provenance-and-license) applies to that reuse.

A low mass can suggest an error, but a distribution alone does not identify a pair's parents. This documentary note uses saved Coffea simulation outputs to distinguish the defined observable and saved summation comparison from its interpretation. It demonstrates [developing an argument](../../docs/how_to/develop_and_document_a_research_argument.md), not a new analysis run. No ROOT file was opened or reprocessed for this note.

```mermaid
flowchart TD
 Q["What does a low reconstructed mass alone establish?"] --> M["Define observable and selection"]
 M --> S["Read saved outputs"]
 S --> P["Trace generated matches and parents"]
 P --> C["Bound interpretation to the traced pair"]
```

Arrows show evidence needed for the conclusion, rather than a command sequence.

## Source, selection and one table

Source: scikit-hep Coffea v2026.11.0, commit `916a378e727d54b878da3a3696e2b89d0b54d0fd`. The [NanoEvents notebook](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/binder/nanoevents.ipynb) uses `nano_dy.root`, tree `Events` in cell 1. Cell numbering is zero-based. The [Develop guide](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/docs/source/getting_started/develop.md#L7) describes 40 simulated Drell–Yan events. Its [pair construction](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/docs/source/getting_started/develop.md#L149-L151) forms all opposite-charge pairs. That is a different selection from notebook cell 29, which selects exactly two reconstructed muons without an explicit charge cut. Do not infer that the six results below describe the Develop selection.

| Position in saved vector | Reconstructed dimuon invariant mass [GeV] | Evidence |
| --- | ---: | --- |
| 1 | 94.6 | Cells 29 and 30 |
| 2 | 87.6 | Cells 29 and 30 |
| 3 | 88 | Cells 29 and 30 |
| 4 | 90.4 | Cells 29 and 30 |
| 5 | 89.1 | Cells 29 and 30 |
| <a id="pair-6"></a>6 | 31.6 | Cells 29 and 30, associations in 32 and 34 |

Positions are source-order locators, not native event IDs or identifiers derived from rounded masses. Six selected events supply six pairs, one per event. The table preserves published display precision. Each pair has equal illustrative weight. Any relative bin frequency has six as denominator. This is no luminosity-normalized spectrum or estimate of selection efficiency, purity, detector error or the population fraction with tau parents.

```mermaid
flowchart TD
 S["40-event simulated sample description"] --> N["Notebook: exactly two reconstructed muons"]
 N --> V["Saved vector: six pairs, one per selected event"]
 S --> D["Develop: all opposite-charge pairs"]
```

The two branches denote different contracts. Their common sample description supplies no equality of selected outputs.

## The observable and its derivation

Use natural units with $c=1$ and the Minkowski metric with positive time component. Each muon four-momentum is $p_i=(E_i,\mathbf p_i)$, energy and momentum in GeV, with rest mass $m_i$ in GeV. Its invariant obeys $p_i^2=E_i^2-|\mathbf p_i|^2=m_i^2$. Therefore

$$
m_{\mu\mu}^2=(p_1+p_2)^2
=m_1^2+m_2^2+2(E_1E_2-\mathbf p_1\cdot\mathbf p_2).
$$

For readers without mathematical rendering, the same relation is `m_pair^2 = m_1^2 + m_2^2 + 2*(E_1*E_2 - dot(p_1,p_2))`, where `p_i` in the dot product is the spatial momentum vector.

The squared mass is in GeV squared and its nonnegative square root is the mass in GeV. Let $p_T$ be transverse momentum, $\eta=-\ln\tan(\theta/2)$ dimensionless pseudorapidity defined by the polar angle to the beam, and $\phi$ azimuth in radians. The muon rest mass $m$ enters the energy. Geometry gives

$$
p_x=p_T\cos\phi,\qquad p_y=p_T\sin\phi,\qquad
p_z=p_T\sinh\eta,\qquad E=\sqrt{m^2+p_T^2\cosh^2\eta}.
$$

In plain text the components are `p_x = p_T*cos(phi)`, `p_y = p_T*sin(phi)`, `p_z = p_T*sinh(eta)` and `E = sqrt(m^2 + p_T^2*cosh(eta)^2)`. These are equivalents of the equations, without a second numerical dataset.

Substituting these components into the exact four-vector expression keeps the muon mass. No negligible-mass approximation is needed here. Individual components are not published in this selection of saved outputs, so this derivation explains the observable rather than independently recalculating the six masses. Cells 29 and 30 sum the same four-momenta by indexing and along the muon axis respectively, agreeing at displayed precision. Both expressions can exclude the same particles.

```mermaid
flowchart TD
 K["Muon mass and momentum coordinates"] --> F["Exact four-momenta"]
 F --> S["Sum the two muon four-momenta"]
 S --> M["Invariant squared mass, then nonnegative square root"]
```

The arrows express the derivation. Agreement of summation forms checks a relationship, without establishing parentage.

## Read the distribution and trace the unusual pair

For this simulated sample, the chart groups the single table into half-open 10 GeV bins, with the lower edge included and upper edge excluded. The horizontal labels are bin intervals in GeV. The vertical axis counts reconstructed pairs, with one equal illustrative weight per pair and no statistical uncertainty model or fit.

```mermaid
xychart-beta
 x-axis "Reconstructed dimuon mass bin [GeV]" ["30–40", "40–50", "50–60", "60–70", "70–80", "80–90", "90–100"]
 y-axis "Simulated reconstructed pair count" 0 --> 3
 bar [1, 0, 0, 0, 0, 3, 2]
```

The low bin contains the pair at [source position 6](#pair-6). The other occupied bins contain positions 2, 3 and 5, and positions 1 and 4 respectively. This textual reading preserves the graphic if rendering is unavailable. Ascending mass order is source positions [6, 2, 3, 5, 4, 1]. The notebook expression `mmevents[-1]` still selects source position 6, displayed first in that ordering. It does not make it a different pair. A bin alone is not an identity. This distribution supplies no parent attribution without the same-pair associations below. Follow the table row for the interpretation rather than choosing a pair by display order.

For source position 6, cell 32 follows `matched_gen` for both reconstructed muons and prints generated Particle Data Group (PDG) particle identifiers `[-13, 13]` with prompt flags `[False, False]`. Cell 34 follows each matched generated muon's parent and prints `[-15, 15]`, the tau parents in this simulation. Cell 35 gives the authors' explanation that muons come from tau decays with neutrinos carrying away four-momentum. Cell 35 alone would support attribution to the authors. Cells 32 and 34 support the association for this pair. No other pair's parentage is inspected here.

Cell 36 reports the generated muon-pair invariant mass `31.265434` GeV and generated parent-pair invariant mass `91.683304` GeV. These are different objects from the reconstructed dimuon mass in the table. Neutrinos carry four-momentum excluded from the two-muon sum. The difference of two invariant masses is not the neutrino energy, which would depend on a specified frame and the relevant four-momenta.

```mermaid
flowchart TD
 R["Reconstructed muons at source position 6"] -->|"Cell 32 matching"| G["Two generated muons"]
 G -->|"Cell 34 parent links"| T["Two tau parents"]
 T -->|"Decay products include"| N["Neutrinos outside the dimuon sum"]
 G --> M["Generated muon-pair invariant"]
 T --> P["Generated parent-pair invariant"]
```

The labeled arrows distinguish matching, parentage and decay. The association supports a physical explanation for this pair, while the mass distribution alone cannot establish it. Without the parent information retain the distribution and summation agreement, attribute cell 35's explanation to the authors and leave direct verification of origin open. Do not repair reconstruction solely because a pair has low mass. This conclusion neither rules out every reconstruction issue nor estimates a population frequency.

## Discussion without an assignment

This is an illustrative dialogue, not an observed conversation or acceptance decision. Its audience is a researcher and an actor reviewing the sentence “The low mass establishes a reconstruction error.” The source edition, original notebook selection and source-order pair identity are defined in [Source and selection](#source-selection-and-one-table). The applicable choices are to advise only and to keep the current note unchanged until an edit is authorized. Access lets participants inspect an association; what the same-pair association shows determines whether it supports the explanation.

**Researcher:** Does the low mass establish an error?

**Actor:** The saved summation forms agree, but they share inputs. The distribution does not identify the parents. What association would support excluded decay products as an explanation without claiming to exclude every error?

**Researcher:** Can we read the matching and parents for the same pair?

**Actor:** Cells 32 and 34 connect source position 6 to tau parents. That supports excluded neutrinos as the explanation for this pair. It opposes the claim that low mass by itself proves a reconstruction error. It does not characterize all pairs or all possible errors.

**Researcher:** Then the sentence is unsupported. Is more work required?

**Actor:** Advice can end here with that adverse conclusion. If only the mass list had been inspected, the precise open question would be whether the same pair has tau parents, to resolve through the notebook or its custodian. A favorable conclusion about the bounded parentage explanation still would not edit the draft. An authorized author must change the identified sentence and dependent summary if an edit is requested.

```mermaid
flowchart TD
 Q["Does low mass prove an error?"] --> P{"What do the matched parents of this same pair show?"}
 P -->|"Tau parents"| C["Support bounded decay explanation, reject unsupported error inference"]
 P -->|"Credible contrary association"| R["Reopen interpretation with scientific authority, keep known mass"]
 P -->|"No verified association"| O["Leave origin open, seek same-pair association, keep known mass"]
 C --> D["Discussion can conclude without a task"]
 O --> D
 R --> D
```

The branches distinguish supporting parentage, credible contrary parentage and a missing verified association. Hypothetically, with access unchanged, credible contrary evidence for this same pair would reopen the decay interpretation and dependent claims with the scientific authority. It would preserve the unchanged masses and would not automatically diagnose a reconstruction error. A mass list without a prior verified association leaves direct attribution open. Losing access after a valid review instead preserves the prior qualified simulation finding; ask the notebook custodian for access when direct reinspection is needed. A discussion need not create an assignment. A low reconstructed mass alone cannot establish a reconstruction error. For the pair at source position 6, the saved matches and parent links in cells 32 and 34 support an explanation involving tau decays and missing neutrinos. That reasoning can answer a request for advice even if the researcher also has permission to edit. Did the researcher make a requested and authorized correction? To check, compare the entrusted draft before and after the work against the requested change. A correct answer alone cannot show what changed in that copy. Use the [writing standard](../../docs/explanation/research_oriented_writing.md#distinguish-an-observation-from-a-decision) to compare the evidence for these two conclusions.

## A technical variant: events or pairs?

A downstream analyst needs to know what one output row represents. For the notebook's exactly-two-muon selection, one pair per selected event makes event and pair counts agree. Develop instead constructs all opposite-charge pairs. In an illustrative event with charges $+,+,-$, two opposite-charge pairs belong to one event. No six-row output is transplanted to that variant.

| Contract choice | Identity, output and multiplicity | Consumer consequence |
| --- | --- | --- |
| One row per pair | Native event identity plus a pair's member identities, one mass per pair, possibly several pairs per event | A pair spectrum counts pairs. Correlated pairs share an event. |
| One row per event | Native event identity, and either a collection of pairs or a single mass under an explicit selection rule | An event analysis must define whether it consumes a collection or one selected pair. |

Input is an event's reconstructed muon collection and the chosen charge selection. These identity fields are a proposed contract, not fields recovered from the six saved values. A developer and downstream analyst compare the input, output and intended consumer. Choosing a single mass per event needs a scientific selection rule, such as a justified choice among pairs. The responsible scientific authority decides that rule. No rule is selected here. A discriminating contract check would use the three-muon event and inspect row identity, multiplicity and consumer counting. It is described, not run.

```mermaid
flowchart TD
 E["One illustrative event: charges +,+,-"] --> P["Two opposite-charge pairs"]
 P --> C["Pair contract: two mass rows"]
 P --> V["Event contract: one event row with pair collection"]
 P --> S["Single mass per event needs a selection decision"]
```

Arrows show possible outputs from the same input. Equality of counts in a two-muon example cannot decide which contract the downstream analysis needs.

## Provenance and license

The upstream notebook, Develop guide and [license](https://github.com/scikit-hep/coffea/blob/916a378e727d54b878da3a3696e2b89d0b54d0fd/LICENSE) remain maintained by the Coffea project. This note uses original explanations of its saved outputs. The documentary source identities are notebook blob `37047a3832e7a5737d2e704b8bef38751f4cc34a`, Develop blob `f448a923c6d1ee67a25d5c14abff232195e2ca7b` and license blob `b701e97593b34089ab9473e2434295bc486dbf2a` at the commit above.

```mermaid
flowchart TD
 C["Pinned Coffea originals"] --> D["Documentary values and associations"]
 D --> N["This bounded note"]
 N --> L["No new execution or general frequency claim"]
```

Arrows identify provenance and the claim ceiling. The following notice accompanies reused upstream material.

BSD 3-Clause License

Copyright (c) 2018, Fermilab
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
