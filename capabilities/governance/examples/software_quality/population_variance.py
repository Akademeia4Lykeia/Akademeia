"""Check population variances for small, equally weighted observations."""

from math import inf, isfinite, nan


def population_variance(values: list[float]) -> float:
    """Compute descriptive variance over a complete population.

    Parameters
    ----------
    values : list[float]
        Finite observations in u. Count every occurrence once.

    Returns
    -------
    float
        Mean squared deviation in u², with divisor N.

    Raises
    ------
    ValueError
        If the population is empty or any observation is nonfinite.

    Notes
    -----
    Leaves the input unchanged. Assumes small values and representable
    intermediate results. Does not estimate uncertainty in the mean.
    """
    if not values:
        raise ValueError("empty population")
    if not all(map(isfinite, values)):
        raise ValueError("nonfinite observation")
    mean = sum(values) / len(values)
    return sum((value - mean) ** 2 for value in values) / len(values)


if __name__ == "__main__":
    # Independent predictions use the mean of squares minus the squared mean.
    cases = [
        ([1.0, 7.0], "9 u²"),
        ([2.0, 10.0], "16 u²"),
        ([1.0, 1.0, 7.0], "8 u²"),
        ([4.0], "0 u²"),
        ([4.0, 4.0], "0 u²"),
        ([], "rejected (empty population)"),
        ([1.0, nan], "rejected (nonfinite observation)"),
        ([1.0, inf], "rejected (nonfinite observation)"),
    ]
    for observations, prediction in cases:
        try:
            variance = population_variance(observations)
        except ValueError as error:
            actual = f"rejected ({error})"
        else:
            actual = f"{variance:.17g} u²"
        print(f"{observations} u | population variance | expected {prediction} | actual {actual}")
        if actual != prediction:
            raise SystemExit("Population variance mismatch")
