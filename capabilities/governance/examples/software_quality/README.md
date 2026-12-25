# Check one quantity at a time

Choose either exercise in this directory. Each uses only its own data and standard library. Predict the rows before opening the source or reading the answers. The programs show expected and actual results side by side. An expected rejection is a successful check. A mismatch or unexpected error gives a failing exit status. Preserve the output and identify the differing input, quantity and unit before correcting anything.

## Python

Use Python 3.9 syntax and a UTF-8 terminal. For each list in u, count all observations, including repeats. Predict the mean of squared deviations from the mean of the complete list. What happens when the list has only one value?

```sh
python3 -B population_variance.py
```

| Input in u | Predicted population variance for this exercise |
| --- | --- |
| 1, 7 | 9 u² |
| 2, 10 | 16 u² |
| 1, 1, 7 | 8 u² |
| 4 alone or 4, 4 | 0 u² in each case |
| Empty | Reject the empty population |
| 1 with NaN or 1 with positive infinity | Reject a nonfinite observation in each case |

For (1, 1, 7) in u, both predictions give 8 u². See [why the two calculations agree and why each repeat matters](../../../../docs/how_to/develop_and_review_research_software.md#check-the-received-edition). A missing population cannot establish zero spread. Check the input source before supplying valid observations. Keep the negative cases as tests. See the [function](population_variance.py), [Python conventions](../../../../docs/reference/python_conventions.md) and [divisor diagnosis](../../../../docs/how_to/develop_and_review_research_software.md#diagnose-the-divisor).

## C++ reporter

Use a C++17 compiler with UTF-8, ordinary double arithmetic, infinity and quiet NaN. Start with a free output name in a writable directory here. Predict the nonnegative square root for standard deviation in u and the unchanged variance in u². Run the new binary only after a successful build.

```sh
c++ -std=c++17 -Wall -Wextra -pedantic report_variance.cpp -o report_variance
./report_variance
```

| Embedded variance | Predicted local standard deviation | Predicted local variance |
| --- | --- | --- |
| 9 u² | 3 u | 9 u² |
| 16 u² | 4 u | 16 u² |
| 0 u² | 0 u | 0 u² |
| 1 u² | 1 u | 1 u² |
| −1 u² | Reject negative variance | Reject negative variance |
| NaN or positive infinity | Reject each nonfinite variance | Reject each nonfinite variance |

Zero and one conceal a wrong conversion numerically. Nine reveals it. For invalid data, recover the original variance and its unit before trying a corrected input. Never silently take an absolute value. See the [reporter](report_variance.cpp), [C++ conventions](../../../../docs/reference/cpp_conventions.md) and [review steps](../../../../docs/how_to/develop_and_review_research_software.md#check-the-received-edition).

## Identify an observation

**A local observation** requires a run. Retain this source edition, actual command, interpreter or compiler version, output and status together. For a compiled run, identify the binary built from that source. The tables give exact small integer references. The programs retain enough significant digits to expose differences on binary64 systems. No general numerical stability claim follows. Compare the actual rows, including rejection reasons, against the table for that language. A different toolchain needs its own check for compatibility. Neither exercise tests data transfer. Return to the [criteria](../../software_quality.md).

### Local observations for the sources in this edition

| Source and tool | Observed on the embedded inputs only |
| --- | --- |
| `population_variance.py` with Python 3.9.23 | Population variances were 9 u² for (1, 7), 16 u² for (2, 10), 8 u² for (1, 1, 7) and 0 u² for both constant cases. The program rejected the empty list, NaN and infinity as predicted. |
| `report_variance.cpp` built with GCC 11.5.0 in C++17 mode and run separately | For 9 and 16 u² the display gave standard deviations of 3 and 4 u respectively and preserved both variances on request. Zero and one kept their numbers with the requested units. Both uses rejected negative, NaN and infinite inputs. |

Each run exited successfully. The original run records identify the exact commands and outputs. These observations apply to the source files accompanying this entry. If either changes, check the affected claims again.
