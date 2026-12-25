# P01 v0.2 · Technical feasibility of itemized meal costs

**Recommendation for review** — keep the local Python CLI and use integer paise scaled by usable yield. [Requirements](requirements.md) · [Existing calculator](simulator.py). This study uses synthetic examples. The itemized feature is still unimplemented.

```mermaid
flowchart TD
 A[Choose flat or itemized inputs] --> B{Valid amounts and usable yield?}
 B -->|No| C[Identify conflicting or missing field]
 B -->|Yes| D[Total batch, per-meal and monthly costs separately]
 D --> E[Scale contribution and required amount by yield]
 E --> F[Compute minimum whole sales]
 F --> G[Round display only and explain discrepancies]
```

## Decision test

At ₹40 per meal, a ₹100 batch yields three meals. With zero overhead the batch earns ₹20. A ₹20.01 target requires four sales under proportional costing. Rounding each meal to ₹33.33 before calculating makes three sales appear sufficient.

| Approach | Result | Trade-off |
|---|---|---|
| Round unit cost to paise first | 3 sales | Simple but violates R6 |
| Keep a Fraction for each allocation | 4 sales | Exact, readable reference. Passing fractions directly into the current integer-only scenario function fails validation |
| Multiply both sides by usable yield | 4 sales | Exact for a shared yield and reuses units_needed. Keep the units explicit to prevent mixing scaled and unscaled amounts |

## Calculation and feasibility

Let B be the batch total, Y the positive integer usable yield after waste, E the per-meal extras, P the price, F the monthly overhead and T the profit target. Monetary inputs are integer paise. Batch labour belongs in B, per-meal labour in E and salaries in F. Count each expense once.

```text
scaled contribution = (P − E) × Y − B
scaled requirement  = (F + T) × Y
if requirement is zero, return zero
if scaled contribution is nonpositive, report unreachable
otherwise round the ratio of requirement to contribution upward
profit at Q sales = (Q × scaled contribution − F × Y) / Y
```

For break-even set T to zero. A flat cost uses Y = 1, B = 0 and E = flat cost. At ₹1,300 per batch, 10 usable portions and ₹20 packaging, cost is ₹150. With ₹100,000 overhead, a ₹260 price and ₹20,000 target, the result is 1,091 meals.

## Integration risks and controls

- **R1–R3.** Use lists of named cost entries grouped by basis. Validate signs, positive integer yield, names and duplicates before aggregation. Sum each group once. A dictionary keyed only by name could silently replace a duplicate.
- **R4, B1–B2.** Keep CLI arguments and use an explicit absence marker for flat variable and fixed costs. Apply old defaults only in flat mode. Reject conflicting explicit inputs. Preserve the existing flat output and test it separately.
- **R5–R6.** Reuse the integer threshold helper. The current money formatter expects whole paise. Convert rational results only for display. Proposed tie rule is nearest paise, ties to even. Flag reconciliation differences. If batches have independent yields, reconsider Fraction instead of a single common yield.
- **N1–N3.** Retain baseline tests. Add end-to-end checks for itemized mode and invalid CLI combinations during implementation. Use local standard-library processing and no storage. Command-line values may appear in shell history. Keep real confidential inputs out of demos.

For n entries and p prices, summing once and streaming comparisons takes O(n + p) arithmetic operations and O(n + p) input storage for ordinary bounded amounts. No third-party dependency, hosting or AI service is needed. The principal effort is validation and display reconciliation. Whole-batch procurement, unsold stock and different yields per ingredient are outside this model.

## Reproducible evidence

Python 3.12.16 passed all eight existing unit tests and the isolated comparison below. The 1,440 combinations check threshold arithmetic against Fraction, including zero and negative contribution. They do not test a completed itemized CLI, field errors, display tie rules or real customer workflows.

From this directory run `python3 -m unittest -v`, then run this snippet with Python 3.

```python
from fractions import Fraction
from math import ceil
from itertools import product
from simulator import units_needed, scenario

# Amounts in paise. Compare the scaled calculation with an independent ratio.
cases = 0
for batch, yield_count, extra, price, fixed, target in product(
    [0, 1, 10000, 130000], [1, 2, 3, 7, 10], [0, 2000],
    [0, 3333, 4000, 15000, 25000, 26000], [0, 10000000], [0, 2001, 2000000]
):
    margin = price - extra - Fraction(batch, yield_count)
    scaled = (price - extra) * yield_count - batch
    required = fixed + target
    expected = 0 if not required else (ceil(required / margin) if margin > 0 else None)
    actual = units_needed(scaled, required * yield_count)
    assert actual == expected
    if actual:
        assert (actual - 1) * margin < required <= actual * margin
    cases += 1
print(cases, "threshold comparisons passed")
assert scenario(25000, 15000, 10000000, 1200) == (10000, 1000, 2000000)
assert units_needed((26000 - 2000) * 10 - 130000, 12000000 * 10) == 1091
assert units_needed(4000 - 3333, 2001) == 3
assert units_needed(4000 * 3 - 10000, 2001 * 3) == 4
print("Café and early-rounding checks passed")
```

If the scaled implementation fails reconciliation, retain the flat calculator and evaluate Fraction as the fallback before release.
