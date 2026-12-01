# Five measurements and a shared calibration

Can the group already summarize the measurements? Can it also decide whether to collect more data or improve the calibration?

Five synthetic measurements on the same dimensionless scale are available with independent, centered Gaussian statistical errors. Each quoted uncertainty is a standard deviation.

| Measurement | Value | Statistical standard uncertainty |
| --- | ---: | ---: |
| m1 | 10.1 | 0.2 |
| m2 | 9.9 | 0.2 |
| m3 | 10.3 | 0.2 |
| m4 | 9.8 | 0.2 |
| m5 | 10.2 | 0.2 |

## When the note answers the question

All five measurements have equal inverse-variance weights. Their mean is 10.060 and the statistical variance of that estimate is 0.008, so its standard uncertainty is about 0.08944. The residual chi-square is 4.30 for four degrees of freedom. The group can record these results and stop for the question about the statistical combination of these five observations.

A residual calibration error shared additively across all five measurements shifts the estimated mean by the same amount. It leaves the residuals unchanged. If the shared error is independent of the statistical errors and has standard uncertainty $c$, the model gives total variance $0.008 + c^2$. The table gives no estimate of $c$.

## When a decision needs more evidence

For $k>1$ times as much independent statistical information at the same calibration, the reduction in variance is $0.008(1-1/k)$. Reducing calibration uncertainty from $c$ to $c'$ at fixed statistical information gives a reduction of $c^2 - c'^2$. To choose between these improvements, the group needs achievable $k$, defensible values of $c$ and $c'$, and confirmation that the assumptions apply.

The following filled records illustrate an assignment and its return. The assignment and review are teaching examples.

**Assignment.** The researcher authorizes preparation of the comparison only. The research actor prepares the request, referencing this note and its table. The agent must return the assumptions, missing inputs, and proposed calculation. It stops if a numerical calibration value would have to be assumed. It is authorized to prepare the input list and calculation plan.

**Agent return.** The inputs and the two expressions above have been identified. The calibration custodian would have to provide the shared uncertainty and the achievable improvement, and the research driver would have to justify the achievable increase in statistical information. The note provides neither a completed scenario comparison nor a choice between the two interventions.

**Review.** The return answers the preparation assignment. The unchanged residuals explain why the table alone cannot qualify the calibration. A defensible calibration source and feasible alternatives would allow review of a numerical comparison. The researcher may accept preparation and decide whether to obtain those inputs as a separate assignment.

See the [assignment and review guide](../../docs/how_to/prepare_and_review_research_work.md) for the responsibilities at each handoff.
