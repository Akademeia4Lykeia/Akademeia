# Python conventions for research calculations

Read the signature to identify inputs and the result. Then check the body against the [scientific contract](../../capabilities/governance/software_quality.md). A `float` alone cannot distinguish a variance in u² from a standard deviation in u.

## Read a function

| Trace in [population_variance.py](../../capabilities/governance/examples/software_quality/population_variance.py) | Question for review |
| --- | --- |
| `values: list[float]` | Does the caller supply a complete population in u, with repetitions? |
| Empty and finite checks | Does the function reject invalid observations before division? |
| `-> float` and Returns | Does the divisor give population variance in u²? |

PEP 484 describes type hints. They do not enforce the input at runtime. PEP 585 allows built-in generics such as `list[float]` in Python 3.9. For a possibly absent result use `Optional[float]` from typing on 3.9. Native `float | None` arrives with PEP 604 in 3.10. Check the interpreter and tools that actually evaluate annotations.

Annotate parameters and results even on private helpers and nested functions. You may leave `self` and `cls` unannotated when their types are implicit. Use NumPy-style docstrings on each definition, including initializers. Identify state, units, limits, errors and effects where they arise. The [exercise](../../capabilities/governance/examples/software_quality/README.md#python) contains the runnable function and its checks.

## Follow state through a method

This illustrative fragment assumes ordinary finite-scale floats and cooperative callers. The initializer checks once. A method can reuse that check only while the stored value remains valid.

```python
from math import isfinite, sqrt


class Spread:
    """Keep one validated variance for repeated readings.

    Attributes
    ----------
    _variance : float
        Population variance in u². Callers must leave it unchanged.
    """

    _variance: float

    def __init__(self, variance: float) -> None:
        """Store a checked value without external effects.

        Parameters
        ----------
        variance : float
            Finite nonnegative population variance in u².

        Raises
        ------
        ValueError
            If the variance is negative or nonfinite.
        """
        if not isfinite(variance) or variance < 0:
            raise ValueError("invalid variance")
        self._variance = variance

    def deviation(self) -> float:
        """Read the stored variance without changing it.

        Returns
        -------
        float
            Nonnegative standard deviation in u for valid stored state.
        """
        return sqrt(self._variance)
```

**Trace** — `Spread(9.0).deviation()` yields 3 u by inspection. The underscore signals private state. Direct reassignment can break the assumption. For stronger protection restrict updates and validate every supported change.

For an immediate sort of (key, value) pairs, `key=lambda pair: pair[0]` reads the key and captures nothing. A delayed callback can see a changed outer binding. If conversion needs validation, name the operation and document it as above. For example, replace an opaque conversion callback with the bound method `spread.deviation` on a checked instance when the caller expects a zero-argument operation. Return to [choosing a representation](../how_to/develop_and_review_research_software.md#choose-where-the-behavior-belongs).
