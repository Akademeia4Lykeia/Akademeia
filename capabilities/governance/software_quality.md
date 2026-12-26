# What makes a research software change credible?

A result supports a claim only as far as you can trace the requested quantity through the code that actually ran to the place where someone used it. Start with the [decision method](decision_method.md). For each proposed check, ask which competing explanation it could rule out.

## Decide what belongs in the change

| Question | Why it matters | What would defeat the claim? |
| --- | --- | --- |
| Which observations count, with what weights, units and precision? | A reference calculated independently for the agreed population can distinguish formulas. | Two formulas agree on identical observations but differ on a spread. |
| Who can choose the interpretation, edit the copy and accept the result? | The [effective rule](contracts/authority_and_scope.md) assigns those powers separately. | A reviewer with write access has only an advisory assignment. |
| Where does the invariant live? | Keep computation separate from acquisition and writes so a caller can repeat a calculation safely. Protect a constraint across updates when callers rely on it. | A value checked once can later be replaced by invalid data. |
| What must existing callers still receive? | Compare meaning, units, errors and side effects at the point of use. | A real number still fits the interface after a change from variance to standard deviation. |
| What should a reader be able to predict? | Document inputs, result, failure, state and limits where a caller looks. Compare the description with the body and observed use. | An accurate type declaration accompanies a stale promise about the divisor. |
| Which check changes a decision? | Compare total cost for equally adequate evidence, including reading, human review, maintenance and recovery. | A faster local test skips the only consumer affected. |

A local test can establish behavior on its own inputs. To attribute a result to a combination, the integrator also needs evidence of what the receiver actually read and produced. Apply the [review contract](contracts/review_and_evidence.md) separately to scientific support, completion, conduct and the assignment.

## Decide how much evidence to collect

| Decision | Sufficient within these conditions | When to do more |
| --- | --- | --- |
| Coverage | Exercise both sides of a changed selection to show the difference. | A claim about every selected record requires coverage of that population. |
| Identity | Use the native record key within its population. | Include the population if another contains the same key. Add a digest only for a distinct need such as detecting altered bytes against a trusted original. |
| Consultation | With valid evidence, read just what the question needs. Include startup reads in the accounting. | Inspect a loader that silently scans the data again. |
| Sharing | Share one verification of the same property on the same object under the same conditions and occasion. | Keep an independent receiver check when required. |
| Revalidation | A new reader can reuse the same qualified result. | Check the affected part for uncovered copies, changes, contradictions or explicit integrity duties. |
| Provenance | Identify the code and configuration actually loaded. An unrelated page can change harmlessly. | Local edits can change execution at the same commit. Honor any clean checkout requirement for the action. |
| Compatibility | Version the distinction the recipient needs to make, including meaning. | Exact reproduction may also require the compiler, flags, libraries and input edition. |
| Proportion | Pause only the inference missing a premise. Treat every service call as costly and consider local evidence first. | Discuss a material increase in resources first. A new fundamental alternative invokes the [whole-assignment stop](contracts/autonomy_and_blocker_classification.md). |

For **n** callers reading **B** bytes each, sharing one full check avoids **(n − 1)B** logical bytes under those conditions. One caller saves zero. This predicts neither elapsed time nor total effort. A historical receipt can establish a completed write while leaving today's writer status open. Request a current authorized observation only when that distinction matters.

Apply these criteria in the [development guide](../../docs/how_to/develop_and_review_research_software.md) or return to [local adoption](README.md#select-research-software-material).
