# Develop and review research software

**Starting with a wrong answer?** Go to [Diagnose the divisor](#diagnose-the-divisor). **Reviewing a return?** Start at [Check the received edition](#check-the-received-edition). For a new calculation, first write the question that its caller needs answered.

## Specify the use before the interface

Suppose the Scientific Leader wants a description of a complete finite population. Each observation has unit **u** and equal weight. Count repeats. For positive count **N**, average the observations, square each difference from that mean and average those squares over **N**. This population variance has unit **u²**. Its nonnegative square root is the standard deviation in **u**. Neither result estimates the uncertainty of the mean here.

| Caller wants | Given a variance in u² | Evidence to request |
| --- | --- | --- |
| Dispersion in original units | Take the square root once | Standard deviation and u at display |
| Mean squared deviation | Keep the variance | Variance and u² at display |

Find the maintained calculation, its callers, tests and actual configuration before adding a path. Trace one observation through selection and display. A setting selects a real alternative only if the running caller reads it and the output responds. A second option in an ignored file creates a misleading choice. Preserve the population key through sorting. Row position alone can silently attach a correct value to another population.

Agree on the [local rule](../../capabilities/governance/contracts/authority_and_scope.md), input edition, permitted changes, resources, failure behavior and evidence with the responsible person. A useful bounded request is “On this entrusted copy correct the population divisor, retain the error behavior, run the small cases and return the change and outputs. Leave the reporting application untouched.” Give an AI agent the same accessible sources and limits. With read-only authority, return a diagnosis and proposed change. An answer in chat leaves the entrusted copy untouched.

## Choose where the behavior belongs

| Need | Smallest useful representation | What to challenge |
| --- | --- | --- |
| One calculation on supplied observations | A function without persistent state | Would cached state leak a previous population? |
| Pass a quantity, unit and population together | A record that travels as one value | Can sorting split related fields? |
| Reuse a validated quantity over time | An object that validates construction and controls every update | Can a caller bypass validation? |

A hierarchy earns its cost only if implementations can replace each other with the same guarantees, including failure and units. A reporter returning a different quantity fails that test. See the [Python reference](../reference/python_conventions.md) or [C++ reference](../reference/cpp_conventions.md) for how to expose those guarantees.

## Diagnose the divisor

For **1 and 7 u**, predict the answer before opening the [Python exercise](../../capabilities/governance/examples/software_quality/README.md#python) or its [source](../../capabilities/governance/examples/software_quality/population_variance.py). For a supplied **9 u²**, predict both uses before opening the independent [C++ exercise](../../capabilities/governance/examples/software_quality/README.md#c-reporter) or its [source](../../capabilities/governance/examples/software_quality/report_variance.cpp). Either route stands alone.

| Same population | Derivation | Consequence |
| --- | --- | --- |
| Wrong divisor reconstructed on paper | Mean 4, squared deviations 9 and 9, sum 18 divided by N − 1 gives 18 u² | This answers a different question about sample estimation under additional assumptions. |
| Corrected population calculation | Divide the same 18 by N = 2 to obtain 9 u² | A caller requesting standard deviation should display 3 u. |

Change the divisor where the sum is normalized. Replacing an output of 18 with 9 would still fail on a singleton, whose population variance is zero. Preserve zero for two identical observations and check a second spread to defeat a constant answer. Inspect callers for compensating factors, sample estimates that require a separate contract and cached results that need revision. Leave changes outside the assignment for their owners.

## Check the received edition

Open the issued request and original return together. Compare the complete entrusted change with its starting copy, then the loaded version with that change. Read the signatures, comments, bodies, errors, callers and actual printed rows. A description promising sample variance still fits a floating return type. Reject it even if the population arithmetic passes.

| Evidence | Supported use | Open question |
| --- | --- | --- |
| Calculation and its original output on small inputs | Compare against the mean of squares minus the squared mean | What happens at large scales? |
| Compiled reporter | Build with those flags | What did the executable print? |
| Reporter output on embedded inputs | Check both labels and units. One hides a missing square root numerically, nine exposes it. | Which input did an integrated caller supply? |

Why does the alternative prediction check the same variance? Let μ be the mean of the same complete finite population of N > 0 equally weighted observations. A bar denotes the average over all N entries, counting repeats. Expand the square before averaging.

$$
\overline{(x-\mu)^2}=\overline{x^2}-2\mu\,\overline{x}+\mu^2
=\overline{x^2}-\mu^2.
$$

The cross term averages to −2μ² because the mean of x is μ. The constant term averages to μ². Together they subtract one squared mean from the mean of the squares.

For (1, 1, 7) in u, μ = 3 u. The squared deviations give (4 + 4 + 16)/3 = 8 u². The alternative gives (17 − 9) u² = 8 u². Dropping one occurrence of 1 leaves (1, 7) and changes the variance to 9 u². The identity holds in exact arithmetic. Subtracting nearly equal values can lose precision, so use these small integers to check the meaning of the calculation. They establish no general numerical stability guarantee or reason to change the algorithm.

Hand the integrator the source revision and local differences, actual tool versions and commands, input identities, expected and observed rows, failures and limits. Ask for evidence at the receiving boundary on the selected copy before claiming combined behavior. These exercises exchange no data. The [common criteria](../../capabilities/governance/software_quality.md) apply even when no numeric example is available. To judge a proposed integration, [trace what the selected reader receives](develop_and_integrate_contributions.md#trace-dependencies) and compare what it displays with the quantity requested.

Have an independent colleague challenge the strongest rival explanation on that edition. Renaming a session cannot give its author independence. The Research Auditor recommends, the assigned Research coordinator may accept completion and the Scientific Leader decides interpretation within scope. A [Research actor](../explanation/roles_and_authority.md) can preserve the question, reasons, versions and unresolved evidence across an explicit handoff. The agent's access ends with its assignment as specified locally.

## Reuse a check without hiding work

Suppose the native record for population P, edition 2, covers all rows and their units. One colleague looks up P/A and another reads P/A to check a caption. Each needs the row. Neither needs another full scan to confirm the recorded units. Check whether each constructor secretly rehashes the file. Share one necessary verification when its conditions match. A second population Q also has A, so retain P with the row.

| Change | Decision under the [evidence criteria](../../capabilities/governance/software_quality.md#decide-how-much-evidence-to-collect) |
| --- | --- |
| Uncovered copy of P | Compare its relevant contents with the qualified original. A required full digest comparison still applies. Matching bytes alone grant no rights. |
| New selection in locally loaded code | Check distinguishing rows on both branches and cover all rows for a population claim. A matching Git revision cannot exclude a local edit. |
| Same real type, changed units | Identify the interface edition and test the affected display. For exact replay also identify the environment. |
| Only the caption changed | Check wording and dependent views. Preserve the arithmetic evidence. |

Use an existing authorized receipt for a historical question. Before asking a service for current state, identify the unsafe action a live writer would change and why local evidence cannot resolve it. Avoid speculative retries and new services. Include maintenance and recovery in any cost comparison.

## Resume after an interruption

Consider a separate, hypothetical export. The analyst computes the value. The authorized writer opens the destination, writes, obtains confirmation and releases the resource. Suppose confirmation is lost after writing. Automatic release on scope exit can close the handle even when the record persists.

| Last evidence | Next authorized step |
| --- | --- |
| Source inaccessible | Use a permitted verified equivalent immediately. After useful proportionate alternatives run out, pause only dependent work and ask the custodian for that edition. |
| Write possibly reached | Reopen the same target, attempt log, receipt and current writer state. Preserve uncertainty if these cannot distinguish an intervening reversal. Never replay on silence. |
| Completion proven | Reuse the result. An independent review can inspect it without another write. |
| Absence proven or write never reached | Distinguish a reconciled attempt from an unstarted step. Only the authorized writer may proceed after confirming safety and permission for that action. |
| New proposal to move validation from producer to every caller | Preserve work and halt the entire assignment, including unrelated writing, even if the original plan works. Explain costs and changed responsibility to the decision maker and wait. |

At every pause retain the version, attempt, last verified step, usable results, gap, responsible person and evidence needed to resume, even with a complete note. Discuss material increases in time, compute or AI use before incurring them. An equivalent private refactor within agreed cost, design, effects and responsibilities can proceed after checking scope. A settled decision stays settled. Use the [autonomy contract](../../capabilities/governance/contracts/autonomy_and_blocker_classification.md) and [continuation guide](prepare_a_continuation.md) to identify the remaining work.
