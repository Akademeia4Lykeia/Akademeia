# C++ conventions for reporting quantities

A caller needs the quantity, units, lifetime and failure behavior at the point of declaration. Put one Doxygen contract there, or at the definition for an internal function. Include private methods, constructors and operators you define. Check the [common criteria](../../capabilities/governance/software_quality.md) against actual use.

## Trace a function

| Read [report_variance.cpp](../../capabilities/governance/examples/software_quality/report_variance.cpp) | Consequence |
| --- | --- |
| `report(double variance, Use use)` copies both inputs | The choice controls conversion. Both uses require finite nonnegative variance in u². |
| Local stream and returned string | The caller owns the text after the stream dies. Returning a reference to local text would dangle. |
| `main` compares and prints | Inspect both the requested quantity and the presented unit in the [exercise](../../capabilities/governance/examples/software_quality/README.md#c-reporter). |

C++ Core Guidelines R.1 favors resource handles with automatic cleanup (RAII). R.11 advises avoiding explicit new and delete. The local stream releases its storage on scope exit, including exception unwinding. Destruction alone cannot prove that a write succeeded. Use standard library owners and pass a reference only when its referent outlives the borrow.

## Trace an object

Illustrative C++17 fragment for repeated use of a checked population variance. It requires `<cmath>` and `<stdexcept>`. The constructor owns the check. The method borrows the live object.

```cpp
class Spread {
    double variance_;
public:
    /** @brief Store one population variance by value.
     *  @param value Finite nonnegative variance in u².
     *  @throws std::domain_error If negative or nonfinite.
     */
    explicit Spread(double value) : variance_(value) {
        if (!std::isfinite(value) || value < 0) {
            throw std::domain_error("invalid variance");
        }
    }

    /** @brief Read the checked state without mutation or I/O.
     *  @return Nonnegative standard deviation in u by value.
     */
    double deviation() const { return std::sqrt(variance_); }
};
```

**Trace** — `Spread{9}.deviation()` returns 3 u by inspection. The result survives the temporary. A lambda `[&spread] { return spread.deviation(); }` borrows an existing object for an immediate call. If the callback may outlive that object, capture a suitable copy by value. Keep nontrivial behavior in the named method so the contract stays visible.

| Choice | Use in review |
| --- | --- |
| `const` | Mark a read-only operation or borrow. This does not extend the owner's lifetime. |
| `auto` (ES.11) | Avoid repeating an obvious type. Keep the explicit type when conversion or units could be missed. |
| `constexpr` | Identify fixed inputs available at compile time. Runtime outputs still need observation. |
| Range loop | Borrow each record with `const auto&` and copy small choices by value. |

Return to [choosing a representation](../how_to/develop_and_review_research_software.md#choose-where-the-behavior-belongs).
