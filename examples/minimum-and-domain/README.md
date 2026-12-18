# The same note after a domain changes

**Question:** For the dimensionless function $f(x)=x$, does a smallest value exist? This analytic example follows one note at two moments: A uses domain $[0,1]$ and B uses $(0,1]$. Both keep the same function law. Zero belongs to A's domain and is excluded from B's. It needs no dataset or run. An infimum is the greatest lower bound of the function values. The domain is part of the assertion, so changing only that premise can change existence while preserving the lower bound.

```mermaid
flowchart TD
 F["Same function law: f(x)=x"] --> A["Moment A: f(x)=x on [0,1]"]
 F --> B["Moment B: f(x)=x on (0,1]"]
 A --> M["Infimum is zero and is attained"]
 B --> N["Infimum is zero and is not attained"]
```

The branches compare the same question under two domains, without implying that a newer note is accepted automatically.

## Moment A of note Q_min: the closed domain

Illustrative revision A has domain $[0,1]$. All values are nonnegative and $f(0)=0$. Zero is a lower bound and an attained value, so it is both infimum and minimum, attained at $x=0$. The summary of revision A is “On $[0,1]$, minimum and infimum are zero, attained at zero.” This is the earlier-domain conclusion, retained as historical evidence.

```mermaid
flowchart TD
 D["Domain [0,1]"] --> P["All values at least zero and f(0)=0"]
 P --> C["Zero is the attained minimum and infimum"]
```

Both nonnegativity and admissibility of zero are needed to prove the statement.

## Moment B of the same note Q_min: exclude zero

The illustrative author changes only the domain to $(0,1]$ in revision B. For every admissible $x$, the point $x/2$ is also admissible and $f(x/2)<f(x)$. No admissible point is a minimizer. Values stay positive and can approach zero arbitrarily closely, so zero remains the greatest lower bound, or infimum. It is not attained.

**Current-domain summary of proposed revision B:** On $(0,1]$, the infimum is zero, no minimum exists and no point attains the infimum. The function law and lower bound survive. The earlier existence and attaining-point assertions are withdrawn for this domain wherever the current note, caption or index summarizes it. The old proof remains valid for revision A's domain.

```mermaid
flowchart TD
 D["Domain (0,1]"] --> P["Every x has a smaller admissible competitor x/2"]
 P --> N["No minimum and no attaining point"]
 D --> L["Positive values arbitrarily close to zero"]
 L --> I["Infimum remains zero"]
```

The two conclusions use different parts of the proof. The strongest objection, that approaching zero should suffice for a minimum, fails because a minimum must be attained in the domain.

## Reopen both routes after an interruption

These revisions and statuses are illustrative, not actual owner acceptance. Suppose the earlier revision A was accepted for $[0,1]$ and revision B is proposed for $(0,1]$. The author edits the note and is interrupted before updating the workbook. An activity route can now show revision B while the old workbook still correctly locates accepted revision A. Both links work, but their versions, domains and status differ.

The recipient reads the complete note and the prior decision, keeps the old accepted scope, and identifies revision B as proposed. An authorized maintainer can update the reference to expose both qualified states. Only the competent authority can accept revision B for the new domain. Receiving a draft or choosing the newest timestamp cannot supply that decision. Compare the [continuity explanation](../../docs/explanation/continuity_and_reusable_knowledge.md#interrupted-updates-and-changed-premises) with the [maintenance guide](../../docs/how_to/maintain_workbook_and_playbook.md#resume-after-the-note-changed-first) to recover the same question through both routes.

```mermaid
flowchart TD
 A["Workbook: revision A, [0,1], earlier accepted scope"] --> C["Compare question, version, domain and status"]
 B["Note: revision B, (0,1], proposed"] --> C
 C --> R["Expose both states and complete only authorized maintenance"]
 R --> H["Competent decision on the new-domain result"]
```

Arrows show reconciliation inputs and the remaining decision. The scientific note and worked-example templates map to these two moments without creating a second note or invented execution.
